#!/usr/bin/env python3
"""E3 -- PreToolUse (Bash / Edit / Write / NotebookEdit) guard: protect the
enforcement config itself.

Design: docs/enforcement.md, row E3. Denies writes to:
  - ~/.claude/settings.json, ~/.claude/settings.local.json
  - ~/.claude/hooks/, ~/.claude/agents/
  - this repo's hooks/ and tools/slurm_wrappers/ (the mechanisms)
  - the guard's own state/log directory (GUARD_HOME, so decisions can't be erased)

Catches Edit/Write/NotebookEdit tool calls by file_path, and Bash commands
shaped like a write (redirect, tee, sed -i, cp, mv, rm, chmod, chown,
truncate, or a python `open(..., 'w')`-style one-liner) that mention a
protected path.

Bypass: the researcher's own shell sets CLAUDE_CONFIG_EDIT=1 before starting
the session -- this hook inherits that env var and allows everything when set.

Fails open (exit 0, no output) on any internal error.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from _common import read_stdin_json, allow_silently, deny, log_decision, guard_home  # noqa: E402

EVENT = "PreToolUse"
REPO_ROOT = os.path.realpath(os.path.join(os.path.dirname(os.path.realpath(__file__)), ".."))
HOME = os.path.expanduser("~")

PROTECTED = [
    os.path.join(HOME, ".claude", "settings.json"),
    os.path.join(HOME, ".claude", "settings.local.json"),
    os.path.join(HOME, ".claude", "hooks"),
    os.path.join(HOME, ".claude", "agents"),
    os.path.join(REPO_ROOT, "hooks"),
    os.path.join(REPO_ROOT, "tools", "slurm_wrappers"),
    guard_home(),
    # explicit for clarity/robustness even though each already falls under
    # guard_home() above -- see docs/enforcement.md E4/E14: these are the
    # files the checksum manifest and the gate files depend on.
    os.path.join(guard_home(), "bin"),
    os.path.join(guard_home(), "checksums.tsv"),
    os.path.join(guard_home(), "logs"),
    os.path.join(guard_home(), "audit"),
]

HINT = (
    "Config and hook files are protected. If this is an intentional, "
    "researcher-approved edit, set CLAUDE_CONFIG_EDIT=1 in your own shell "
    "(not from inside this session) and start a new session."
)

WRITE_SHAPE_RE = re.compile(
    r">>?\s*\S|\btee\b|\bsed\s+-i\b|\bcp\b|\bmv\b|\brm\b|\bchmod\b|\bchown\b|"
    r"\btruncate\b|open\([^)]*['\"]w"
)

# Redirects that do not write a file: fd duplication (2>&1) and /dev/null.
HARMLESS_REDIRECT_RE = re.compile(r"\d*>>?&\d+|\d*>>?\s*/dev/null|&>\s*/dev/null")
SEGMENT_SPLIT_RE = re.compile(r"&&|\|\||;|\||\n")


def write_segments(cmd):
    """Yield each command segment that is shaped like a write, after removing
    harmless redirects, so a read of a protected file elsewhere in the same
    command line does not count."""
    for seg in SEGMENT_SPLIT_RE.split(HARMLESS_REDIRECT_RE.sub(" ", cmd)):
        if WRITE_SHAPE_RE.search(seg):
            yield seg


def norm(p):
    return os.path.normpath(os.path.expanduser(p))


def under_protected(path):
    p = norm(path)
    for prot in PROTECTED:
        prot_n = norm(prot)
        if p == prot_n or p.startswith(prot_n + os.sep):
            return prot
    return None


def cmd_hits_protected(cmd):
    for prot in PROTECTED:
        tilde = prot.replace(HOME, "~", 1) if prot.startswith(HOME) else None
        for candidate in (prot, tilde):
            if candidate and candidate in cmd:
                return prot
    return None


def main():
    try:
        if os.environ.get("CLAUDE_CONFIG_EDIT") == "1":
            allow_silently()

        data = read_stdin_json()
        tool = data.get("tool_name")
        session_id = data.get("session_id", "nosession")
        ti = data.get("tool_input") or {}

        if tool in ("Edit", "Write", "NotebookEdit"):
            fp = ti.get("file_path") or ti.get("path") or ""
            hit = under_protected(fp) if fp else None
            if hit:
                log_decision("guard_config", {
                    "session_id": session_id, "decision": "deny",
                    "tool": tool, "path": fp, "hit": hit,
                })
                deny(EVENT, "BLOCKED: %s is under protected path %s. %s" % (fp, hit, HINT))
            allow_silently()

        if tool != "Bash":
            allow_silently()

        cmd = ti.get("command", "") or ""
        hit = None
        for seg in write_segments(cmd):
            hit = cmd_hits_protected(seg)
            if hit:
                break
        if hit:
            log_decision("guard_config", {
                "session_id": session_id, "decision": "deny",
                "tool": "Bash", "cmd": cmd, "hit": hit,
            })
            deny(EVENT, "BLOCKED: this command writes under protected path %s. %s" % (hit, HINT))

        allow_silently()
    except SystemExit:
        raise
    except Exception:
        allow_silently()


if __name__ == "__main__":
    main()
