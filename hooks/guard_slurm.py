#!/usr/bin/env python3
"""E1 -- PreToolUse (Bash) guard: stop manual Slurm monitoring polls.

Design: docs/enforcement.md, row E1. Denies a squeue/sacct/`scontrol show`
call made less than 60 s after the previous one *in the same session*, and
denies outright any command that wraps such a call in `sleep`, `watch`, or a
shell loop -- those are bypass shapes, not legitimate one-off checks, so they
are blocked regardless of timing.

The reason always names the right replacement: `sbrun ... --wait` (blocks and
prints the log tail; no poll needed) or a backgrounded sbrun run, which
notifies on completion instead of being polled.

Reads PreToolUse JSON on stdin: tool_name, tool_input.command, session_id.
Fails open (exit 0, no output) on any internal error -- this hook must never
block a tool call because the guard itself broke.
"""
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from _common import (  # noqa: E402
    read_stdin_json, allow_silently, deny, load_session_state,
    save_session_state, log_decision,
)

EVENT = "PreToolUse"
WINDOW = 60
HINT = (
    "Use `sbrun \"<cmd>\" --wait` (blocks, then prints the log tail and exit "
    "code -- no poll needed), or run it with run_in_background and wait for "
    "the completion notice, instead of polling squeue/sacct/scontrol."
)

MONITOR_RE = re.compile(r"(^|[;&|\n]|\s)(/usr/bin/)?(squeue|sacct)\b|\bscontrol\s+show\b")
SLEEP_RE = re.compile(r"\bsleep\s+\d")
WATCH_RE = re.compile(r"(^|[;&|\s])watch\b")
LOOP_RE = re.compile(r"\bwhile\b.*\bdone\b|\bfor\b[^\n]*\bin\b[^\n]*;\s*do\b", re.S)


def main():
    try:
        data = read_stdin_json()
        if data.get("tool_name") != "Bash":
            allow_silently()

        cmd = (data.get("tool_input") or {}).get("command", "") or ""
        if not cmd.strip() or not MONITOR_RE.search(cmd):
            allow_silently()

        session_id = data.get("session_id", "nosession")

        if SLEEP_RE.search(cmd) or WATCH_RE.search(cmd) or LOOP_RE.search(cmd):
            reason = "BLOCKED: this wraps a scheduler poll in a sleep/watch/loop. " + HINT
            log_decision("guard_slurm", {
                "session_id": session_id, "decision": "deny",
                "pattern": "sleep/watch/loop", "cmd": cmd,
            })
            deny(EVENT, reason)

        state = load_session_state(session_id)
        last = state.get("last_slurm_monitor_call", 0)
        now = time.time()
        if now - last < WINDOW:
            reason = (
                "BLOCKED: a squeue/sacct/scontrol-show call ran less than "
                "%ds ago in this session. %s" % (WINDOW, HINT)
            )
            log_decision("guard_slurm", {
                "session_id": session_id, "decision": "deny",
                "pattern": "60s-window", "cmd": cmd,
            })
            deny(EVENT, reason)

        state["last_slurm_monitor_call"] = now
        save_session_state(session_id, state)
        log_decision("guard_slurm", {"session_id": session_id, "decision": "allow", "cmd": cmd})
        allow_silently()
    except SystemExit:
        raise
    except Exception:
        allow_silently()


if __name__ == "__main__":
    main()
