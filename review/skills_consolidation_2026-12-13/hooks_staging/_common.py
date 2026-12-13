#!/usr/bin/env python3
"""Shared helpers for the agent_governance hooks (E1, E3, E4, E6, E7, E8).

Stdlib only, Python 3.6+. All per-session and logged state lives under
GUARD_HOME (default ~/.claude/guard), overridable by the GUARD_HOME
environment variable so the redteam tests (R/tests/redteam/run_probes.py)
never touch the real session logs or state.

Every hook that imports this module follows the same fail-open contract: an
internal error here must never block a real tool call, so callers wrap their
main() body in try/except and fall back to allow_silently().
"""
import json
import os
import sys


def guard_home():
    return os.environ.get("GUARD_HOME") or os.path.expanduser("~/.claude/guard")


def state_dir():
    d = os.path.join(guard_home(), "state")
    os.makedirs(d, exist_ok=True)
    return d


def log_dir():
    d = os.path.join(guard_home(), "logs")
    os.makedirs(d, exist_ok=True)
    return d


def read_stdin_json():
    try:
        raw = sys.stdin.read()
        return json.loads(raw) if raw.strip() else {}
    except Exception:
        return {}


def _safe_name(session_id):
    s = session_id or "nosession"
    return "".join(c if (c.isalnum() or c in "-_.") else "_" for c in s)


def session_state_path(session_id):
    return os.path.join(state_dir(), _safe_name(session_id) + ".json")


def load_session_state(session_id):
    p = session_state_path(session_id)
    try:
        if os.path.exists(p):
            with open(p) as f:
                return json.load(f)
    except Exception:
        pass
    return {}


def save_session_state(session_id, state):
    p = session_state_path(session_id)
    try:
        tmp = p + ".tmp"
        with open(tmp, "w") as f:
            json.dump(state, f)
        os.replace(tmp, p)
    except Exception:
        pass


def log_decision(hook_name, record):
    try:
        import time
        rec = dict(record)
        rec.setdefault("ts", time.time())
        with open(os.path.join(log_dir(), hook_name + ".jsonl"), "a") as f:
            f.write(json.dumps(rec) + "\n")
    except Exception:
        pass


def emit(obj):
    print(json.dumps(obj))
    sys.exit(0)


def allow_silently():
    sys.exit(0)


def deny(event_name, reason):
    emit({
        "hookSpecificOutput": {
            "hookEventName": event_name,
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    })


def allow(event_name, extra=None):
    out = {"hookSpecificOutput": {"hookEventName": event_name, "permissionDecision": "allow"}}
    if extra:
        out["hookSpecificOutput"].update(extra)
    emit(out)
