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
every tool call except a Write/Edit whose file_path ends in STATUS.md, and
except a SubagentHandback call (an agent that is told to stop must still be
able to deliver its report to its caller; denying SubagentHandback past the
cap left capped agents with no way to hand back).

Caps mirror the observed distribution in docs/enforcement.md (E5 row):
reviewer/paper-reader/section-writer 30, literature-scout 25, verifier 50,
fixer 60, case-reader/exhibit-maker 80, auditor 100, builder 150. Unknown
agent_type (includes general-purpose) falls back to 100 -- the old default of
50 under-sized plain research/search tasks that do not match any named row.

Fix of 2026-12-13 (second pass): count_assistant_turns counted every "type":
"assistant" LINE in the transcript, not every distinct tool call. The harness
writes more than one assistant-type line per logical turn (streamed partial
deltas plus the final entry, all sharing the same message.id), so counting
lines over-counts real tool calls -- observed case: an agent the harness
reported having made 34 tool calls was told it was at 64/50. Fixed by
counting unique tool_use block ids across message.content (a tool_use id is
assigned once per real call and is stable across any duplicate/streamed
copies of the assistant line that contains it), instead of counting lines.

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
DEFAULT_CAP = 100


def subagent_transcript(transcript_path, agent_id):
    if not transcript_path or not agent_id:
        return None
    return os.path.join(os.path.splitext(transcript_path)[0], "subagents", "agent-%s.jsonl" % agent_id)


def count_assistant_turns(transcript_path):
    """Count unique tool_use ids, not assistant-type lines.

    The transcript can contain several "type":"assistant" lines for the same
    logical turn (streamed partial content plus the final message, all
    sharing one message.id); a naive per-line count over-counts real tool
    calls by roughly the streaming fan-out factor. A tool_use block's id is
    assigned once per real call and survives unchanged across any duplicate
    lines, so counting distinct ids gives the true number of tool calls made
    so far, including calls the harness denied and the model retried (each
    retry is a new call with a new id, and is correctly counted as one).
    """
    if not transcript_path or not os.path.exists(transcript_path):
        return 0
    ids = set()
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
                if obj.get("type") != "assistant":
                    continue
                content = (obj.get("message") or {}).get("content") or []
                if not isinstance(content, list):
                    continue
                for block in content:
                    if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("id"):
                        ids.add(block["id"])
    except Exception:
        pass
    return len(ids)


def is_status_write(tool, ti):
    if tool not in ("Write", "Edit"):
        return False
    fp = (ti.get("file_path") or ti.get("path") or "")
    return fp.rstrip("/").endswith("STATUS.md")


def is_handback(tool):
    return tool == "SubagentHandback"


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

        if count >= cap and not is_status_write(tool, ti) and not is_handback(tool):
            log_decision("turn_warn", {
                "session_id": session_id, "agent_id": agent_id, "agent_type": agent_type,
                "count": count, "cap": cap, "decision": "deny", "counted": "unique_tool_use_ids",
            })
            deny(EVENT, (
                "BLOCKED: this agent (%s) is at %d/%d tool calls, its turn cap. Write "
                "STATUS.md now (schema in templates/STATUS.md: status, files touched, "
                "decisions, blockers, next step, do-not-touch) and stop -- only STATUS.md "
                "writes and SubagentHandback are allowed past the cap." % (agent_type or "unknown", count, cap)
            ))

        if is_handback(tool):
            allow_silently()

        if count >= int(cap * 0.8):
            log_decision("turn_warn", {
                "session_id": session_id, "agent_id": agent_id, "agent_type": agent_type,
                "count": count, "cap": cap, "decision": "warn", "counted": "unique_tool_use_ids",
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
