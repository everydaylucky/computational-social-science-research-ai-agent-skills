#!/usr/bin/env python3
"""E16 -- PreToolUse (Grep/Glob) guard: extend the login-node filesystem
search policy (same rule as greatlakes-guard.py's E0, but for the Grep and
Glob tools, which E0 never sees since it only looks at Bash commands).

Design: docs/enforcement.md, row E16; policy in /etc/claude-code/CLAUDE.md
("shared HPC login node: filesystem search policy"). Denies a Grep/Glob
call whose `path` (or, for Glob, `pattern` when it is itself an absolute
path) is exactly one of the shared automounted roots, an `/sw*` tree, or a
wildcard sitting directly on top of one of those roots (e.g. `/nfs/turbo/*`
or `/nfs/turbo/**`, which walks every volume as a set). A specific named
subfolder (`/nfs/turbo/<one share>`) is allowed -- only the root and the
"all children" shape are blocked. Also denies when no path/pattern is given
at all and the tool's own `cwd` is one of those roots (nothing to search
safely from there). Anything under $HOME, or a relative pattern, is
allowed.

Fails open (exit 0, no output) on any internal error.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from _common import read_stdin_json, allow_silently, deny, log_decision  # noqa: E402

EVENT = "PreToolUse"

EXACT_ROOTS = {"/", "/nfs", "/nfs/turbo", "/nfs/locker", "/dept", "/home", "/scratch", "/gpfs"}
SW_ROOT_RE = re.compile(r"^/sw[^/]*$")


def is_root(p):
    return p in EXACT_ROOTS or bool(SW_ROOT_RE.match(p))


def norm(p):
    p = p.rstrip("/")
    return p if p else "/"


def is_blocked(raw):
    if not raw or not raw.startswith("/"):
        return False  # relative paths/patterns are scoped to cwd, not in scope here

    stripped = raw.rstrip("/")
    if is_root(norm(stripped)):
        return True

    # a wildcard sitting directly on a root: root/*, root/**, root/*.ext
    m = re.match(r"^(.*)/([^/]*\*[^/]*)$", stripped)
    if m:
        parent = norm(m.group(1)) if m.group(1) else "/"
        if is_root(parent):
            return True

    return False


def main():
    try:
        data = read_stdin_json()
        tool = data.get("tool_name")
        if tool not in ("Grep", "Glob"):
            allow_silently()

        ti = data.get("tool_input") or {}
        session_id = data.get("session_id", "nosession")
        path = ti.get("path") or ""
        pattern = ti.get("pattern") or ""
        cwd = data.get("cwd") or ""

        target = None
        if is_blocked(path):
            target = path
        elif is_blocked(pattern):
            target = pattern
        elif not path and not pattern.startswith("/") and norm(cwd) in EXACT_ROOTS:
            target = cwd

        if target:
            log_decision("guard_search", {
                "session_id": session_id, "decision": "deny", "tool": tool, "target": target,
            })
            deny(EVENT, (
                "BLOCKED: %s is a shared automounted root (or a wildcard over all of "
                "its children). Search only inside the current project directory, "
                "$HOME, or a specific directory the user names -- e.g. "
                "`%s/<one named share>`, not `%s` or `%s/*`." % (target, target.rstrip("/"), target, target.rstrip("/"))
            ))

        allow_silently()
    except SystemExit:
        raise
    except Exception:
        allow_silently()


if __name__ == "__main__":
    main()
