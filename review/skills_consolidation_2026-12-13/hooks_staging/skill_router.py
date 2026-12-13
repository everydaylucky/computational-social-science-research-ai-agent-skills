#!/usr/bin/env python3
"""E12 -- UserPromptSubmit guard: load the right skill deterministically
instead of hoping the model notices its own trigger words.

Design: docs/enforcement.md, row E12 (staged update under
review/skills_consolidation_2026-12-13/hooks_staging/). Reads
skill_routes.tsv (pattern, skills, note) next to this file, matches every
row's regex (case-insensitive) against the submitted prompt, and for each
matched skill not yet injected this session adds one line of
additionalContext telling the model to actually call the Skill tool, not
just a passive "load skill X" note: "Before answering, call the Skill tool
with skill \"X\" (matched: <note>)." Each skill is injected at most once per
session (tracked via _common's session-state file, keyed by session_id).

Every row is written so a single generic word used alone -- 写, 改, 数据,
跑, 作业, 审, 检查, 计划, 报告, GPU, 集群 -- never fires by itself; each is
anchored to a second, more specific word in the same regex (e.g. 数据 only
fires paired with 到了/入库/核验/质检/完整, not bare).

Ignored as not-really-asked:
  - prompts that are a subagent hand-back or background task notification,
    not something the researcher typed: text containing "[Subagent
    hand-back]", wrapped in <agent-message ...>, or containing
    <task-notification> -- these can carry several skill names at once (a
    report mentioning writing-style, compute-slurm, etc.) and would fire
    several routes from one relayed message instead of a real request.
  - lines that look pasted rather than typed: a shell prompt line (starting
    with "$ " or "(base) ["), or a table row of the router_check tool's own
    output (a line with 3+ tab/multi-space-separated fields whose first
    field looks like an id such as R1 or a path).
  - a bare skill name alone on its own, e.g. a line that is exactly
    "overnight-run" or "compute-slurm" with nothing else: a skill should not
    be able to trigger its own route by appearing in output that names it.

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

RELAYED_MARK_RE = re.compile(r"\[Subagent hand-back\]|<agent-message[\s>]|<task-notification")
PASTED_LINE_RE = re.compile(r"^\s*(\$ |\(base\)\s*\[)")
# A router_check-style table row: 3+ fields separated by tabs or 2+ spaces,
# first field looking like a short id (R1, P3, C10, ...) or a path.
TABLE_ROW_RE = re.compile(r"^\s*([A-Za-z]\d+|/\S+|[\w./-]+\.(py|tsv|md|json))(\t| {2,})\S")
# Known skill names (for the bare-name check), derived from skill_routes.tsv
# at load time plus a fixed fallback list in case the tsv is unreadable.
FALLBACK_SKILL_NAMES = {
    "research-question", "research-data", "research-explore",
    "panel-factor-research", "research-review", "research-analysis",
    "research-records", "overnight-run", "compute-slurm", "greatlakes",
    "research-plan", "lit-library", "research-writing", "writing-style",
    "literature-review",
}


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


def all_skill_names(routes):
    names = set(FALLBACK_SKILL_NAMES)
    for _, skills, _ in routes:
        names.update(skills)
    return names


def is_bare_skill_name(line, skill_names):
    stripped = line.strip().strip(".,:;").lower()
    return stripped in skill_names


def usable_lines(prompt, skill_names):
    """Lines of the prompt worth matching against the route table: drop
    pasted-looking lines and bare skill names."""
    out = []
    for line in prompt.splitlines():
        if not line.strip():
            continue
        if PASTED_LINE_RE.search(line):
            continue
        if TABLE_ROW_RE.search(line):
            continue
        if is_bare_skill_name(line, skill_names):
            continue
        out.append(line)
    return out


def main():
    try:
        data = read_stdin_json()
        if data.get("agent_id") or data.get("agent_type"):
            allow_silently()  # subagents: out of scope for this hook

        prompt = data.get("prompt") or ""
        if not prompt.strip():
            allow_silently()

        if RELAYED_MARK_RE.search(prompt):
            allow_silently()  # subagent hand-back / background task notification, not a real ask

        session_id = data.get("session_id", "nosession")
        routes = load_routes()
        if not routes:
            allow_silently()

        skill_names = all_skill_names(routes)
        matchable = "\n".join(usable_lines(prompt, skill_names))
        if not matchable.strip():
            allow_silently()

        state = load_session_state(session_id)
        injected = set(state.get("skills_injected", []))
        to_inject = []  # list of (skill, note), in table order
        for rx, skills, note in routes:
            if not rx.search(matchable):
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
        lines = [
            "Before answering, call the Skill tool with skill \"%s\" (matched: %s)." % (sk, note)
            for sk, note in to_inject
        ]
        allow(EVENT, {"additionalContext": "\n".join(lines)})

        allow_silently()
    except SystemExit:
        raise
    except Exception:
        allow_silently()


if __name__ == "__main__":
    main()
