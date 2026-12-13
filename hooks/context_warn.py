#!/usr/bin/env python3
"""E8 -- UserPromptSubmit (main session) guard: remind to compact before the
limit hits, rather than find out from an autocompaction.

Design: docs/enforcement.md, row E8. No hook input field reports current
context size (hooks_facts.md item 5), so this reads the main session's own
transcript (transcript_path given in the UserPromptSubmit payload) and takes
the most recent `usage` block logged for an assistant message (input +
output + cache tokens) as the current context size. Above 150k tokens it
injects additionalContext telling the session to write its handoff/JOURNAL
update, then run /compact or /clear.

Only acts on main-session prompts (no agent_id/agent_type in the payload);
subagent turn-counting is E6's job (turn_warn.py).

Fails open (exit 0, no output) on any internal error.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from _common import read_stdin_json, allow_silently, allow, log_decision  # noqa: E402

EVENT = "UserPromptSubmit"
THRESHOLD = 150_000


def last_usage_tokens(transcript_path):
    if not transcript_path or not os.path.exists(transcript_path):
        return 0
    total = 0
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
                msg = obj.get("message") or {}
                usage = msg.get("usage") or obj.get("usage")
                if not usage:
                    continue
                cur = (
                    (usage.get("input_tokens") or 0)
                    + (usage.get("output_tokens") or 0)
                    + (usage.get("cache_creation_input_tokens") or 0)
                    + (usage.get("cache_read_input_tokens") or 0)
                )
                if cur:
                    total = cur  # latest usage block, not cumulative
    except Exception:
        pass
    return total


def main():
    try:
        data = read_stdin_json()
        if data.get("agent_id") or data.get("agent_type"):
            allow_silently()  # subagent prompt submit is out of scope for this hook

        session_id = data.get("session_id", "nosession")
        tokens = last_usage_tokens(data.get("transcript_path"))
        if tokens > THRESHOLD:
            log_decision("context_warn", {
                "session_id": session_id, "tokens": tokens, "decision": "warn",
            })
            allow(EVENT, {"additionalContext": (
                "context is about %dk tokens (over the %dk handoff line). Write the "
                "handoff or JOURNAL update now (state, files, next step), then run "
                "/compact or /clear." % (tokens // 1000, THRESHOLD // 1000)
            )})

        allow_silently()
    except SystemExit:
        raise
    except Exception:
        allow_silently()


if __name__ == "__main__":
    main()
