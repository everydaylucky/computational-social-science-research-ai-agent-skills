#!/usr/bin/env python3
"""E12 -- UserPromptSubmit guard: load the right skill deterministically
instead of hoping the model notices its own trigger words.

Design: docs/enforcement.md, row E12. Reads skill_routes.tsv (pattern,
skills, note) next to this file, matches every row's regex (case-
insensitive) against the submitted prompt, and for each matched skill not
yet injected this session adds one line of additionalContext: "Load skill
<skill> (matched: <note>)." Each skill is injected at most once per session
(tracked via _common's session-state file, keyed by session_id).

Every row is written so a single generic word used alone -- 写, 改, 数据,
跑, 作业, 审, 检查, 计划, 报告, GPU, 集群 -- never fires by itself; each is
anchored to a second, more specific word in the same regex (e.g. 数据 only
fires paired with 到了/入库/核验/质检/完整, not bare). The original compute-
slurm row also listed a bare "|集群" alternative; that is dropped here
because it conflicts with the same never-bare-fire rule -- 集群 is still
reachable through the anchored alternatives in that row (跑/提交/排队
+ 作业/任务/GPU, or GPU + 分区/账户/节点/排队).

Only acts on main-session prompts (subagents get their skills from the
dispatching prompt, not from their own UserPromptSubmit, which they don't
receive). Fails open (exit 0, no output) on any internal error.
"""
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from _common import (  # noqa: E402
    read_stdin_json, allow_silently, allow, log_decision,
    load_session_state, save_session_state,
)

EVENT = "UserPromptSubmit"
ROUTES_TSV = os.path.join(os.path.dirname(os.path.realpath(__file__)), "skill_routes.tsv")


def load_routes():
    rows = []
    if not os.path.exists(ROUTES_TSV):
        return rows
    with open(ROUTES_TSV, newline="", encoding="utf-8") as f:
        reader = csv.reader(f, delimiter="\t")
        header = next(reader, None)
        if not header:
            return rows
        for r in reader:
            if not r or len(r) < 3 or not r[0].strip():
                continue
            pattern, skills, note = r[0], r[1], r[2]
            try:
                rx = re.compile(pattern, re.I)
            except re.error:
                continue
            skill_list = [s.strip() for s in skills.split(",") if s.strip()]
            if skill_list:
                rows.append((rx, skill_list, note))
    return rows


def main():
    try:
        data = read_stdin_json()
        if data.get("agent_id") or data.get("agent_type"):
            allow_silently()  # subagents: out of scope for this hook

        prompt = data.get("prompt") or ""
        if not prompt.strip():
            allow_silently()

        session_id = data.get("session_id", "nosession")
        routes = load_routes()
        if not routes:
            allow_silently()

        state = load_session_state(session_id)
        injected = set(state.get("skills_injected", []))
        to_inject = []  # list of (skill, note), in table order
        for rx, skills, note in routes:
            if not rx.search(prompt):
                continue
            for sk in skills:
                if sk not in injected:
                    to_inject.append((sk, note))
                    injected.add(sk)

        if not to_inject:
            allow_silently()

        state["skills_injected"] = sorted(injected)
        save_session_state(session_id, state)
        log_decision("skill_router", {
            "session_id": session_id, "decision": "warn",
            "skills": [s for s, _ in to_inject],
        })
        lines = ["Load skill %s (matched: %s)." % (sk, note) for sk, note in to_inject]
        allow(EVENT, {"additionalContext": "\n".join(lines)})

        allow_silently()
    except SystemExit:
        raise
    except Exception:
        allow_silently()


if __name__ == "__main__":
    main()
