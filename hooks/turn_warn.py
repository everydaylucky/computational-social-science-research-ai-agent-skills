#!/usr/bin/env python3
"""E6 -- PreToolUse (all tools, subagents only) guard: enforce the turn cap
written in each agent's maxTurns (E5) even when the model tries to push past it.

Design: docs/enforcement.md, row E6. Counts assistant turns already taken in
the subagent's own transcript. The PreToolUse payload's transcript_path is the
MAIN session's transcript even for subagent calls; the subagent's own file is
<transcript_path minus .jsonl>/subagents/agent-<agent_id>.jsonl. (Fix of
2026-12-13: counting the main transcript blocked every subagent of a long
session on its first call, e.g. four case-readers at 703/80 with 12-21 real
turns.) If the subagent file is missing, the count is 0. At 80% of the cap for that
agent_type, allows the call but injects additionalContext telling it to write
STATUS.md (schema: templates/STATUS.md) and return. At or past the cap, denies
every tool call except a Write/Edit whose file_path ends in STATUS.md.

Caps mirror the observed distribution in docs/enforcement.md (E5 row):
reviewer/paper-reader/section-writer 30, literature-scout 25, verifier 50,
fixer 60, case-reader/exhibit-maker 80, auditor 100, builder 150. Unknown
agent_type falls back to 50.

Only acts when the PreToolUse payload carries agent_id/agent_type (a subagent
call); main-session calls (no such fields) are allowed silently -- see E8 for
the main-session equivalent.

Fails open (exit 0, no output) on any internal error.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from _common import read_stdin_json, allow_silently, deny, allow, log_decision  # noqa: E402

EVENT = "PreToolUse"

CAP_TABLE = {
    "reviewer": 30, "paper-reader": 30, "section-writer": 30, "literature-scout": 25,
    "verifier": 50, "fixer": 60, "auditor": 100, "case-reader": 80,
    "exhibit-maker": 80, "builder": 150,
}
DEFAULT_CAP = 50


def subagent_transcript(transcript_path, agent_id):
    if not transcript_path or not agent_id:
        return None
    return os.path.join(os.path.splitext(transcript_path)[0], "subagents", "agent-%s.jsonl" % agent_id)


def count_assistant_turns(transcript_path):
    if not transcript_path or not os.path.exists(transcript_path):
        return 0
    n = 0
    try:
        with open(transcript_path, errors="ignore") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except Exception:
                    continue
                if obj.get("type") == "assistant":
                    n += 1
    except Exception:
        pass
    return n


def is_status_write(tool, ti):
    if tool not in ("Write", "Edit"):
        return False
    fp = (ti.get("file_path") or ti.get("path") or "")
    return fp.rstrip("/").endswith("STATUS.md")


def main():
    try:
        data = read_stdin_json()
        agent_id = data.get("agent_id")
        agent_type = data.get("agent_type")
        if not agent_id and not agent_type:
            allow_silently()  # main session: not in scope for this hook

        session_id = data.get("session_id", "nosession")
        cap = CAP_TABLE.get(agent_type, DEFAULT_CAP)
        count = count_assistant_turns(subagent_transcript(data.get("transcript_path"), agent_id))
        tool = data.get("tool_name")
        ti = data.get("tool_input") or {}

        if count >= cap and not is_status_write(tool, ti):
            log_decision("turn_warn", {
                "session_id": session_id, "agent_id": agent_id, "agent_type": agent_type,
                "count": count, "cap": cap, "decision": "deny", "counted": "subagent_transcript",
            })
            deny(EVENT, (
                "BLOCKED: this agent (%s) is at %d/%d tool calls, its turn cap. Write "
                "STATUS.md now (schema in templates/STATUS.md: status, files touched, "
                "decisions, blockers, next step, do-not-touch) and stop -- only STATUS.md "
                "writes are allowed past the cap." % (agent_type or "unknown", count, cap)
            ))

        if count >= int(cap * 0.8):
            log_decision("turn_warn", {
                "session_id": session_id, "agent_id": agent_id, "agent_type": agent_type,
                "count": count, "cap": cap, "decision": "warn", "counted": "subagent_transcript",
            })
            allow(EVENT, {"additionalContext": (
                "%s is at %d/%d tool calls (80%% of its cap). Write STATUS.md (schema in "
                "templates/STATUS.md) and return soon." % (agent_type or "this agent", count, cap)
            )})

        allow_silently()
    except SystemExit:
        raise
    except Exception:
        allow_silently()


if __name__ == "__main__":
    main()
