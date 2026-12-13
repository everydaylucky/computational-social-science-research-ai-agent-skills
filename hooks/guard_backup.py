#!/usr/bin/env python3
"""E15 -- PreToolUse (Edit/Write) guard: no edit to a paper's .tex without a
fresh backup.

Design: docs/enforcement.md, row E15. Applies only to a `.tex` file whose
path contains `/paper/`, `/overleaf`, or `nightly_reports`. Denies the edit
unless a file named `<stem>_backup_*` or `<stem>.tex_backup_*` (the naming
`research-records/scripts/backup.py` uses) was modified in the last 60
minutes, in any of:
  - the file's own directory
  - that directory's `backups/` subfolder
  - a `nightly_reports_backups` directory found by walking up from the
    file (the hub-level backup folder for nightly reports)

Fails open (exit 0, no output) on any internal error.
"""
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from _common import read_stdin_json, allow_silently, deny, log_decision  # noqa: E402

EVENT = "PreToolUse"
MAX_AGE_SECONDS = 60 * 60


def is_target(path):
    if not path.endswith(".tex"):
        return False
    norm = path.replace(os.sep, "/")
    return "/paper/" in norm or "/overleaf" in norm or "nightly_reports" in norm


def backup_dirs_for(path):
    d = os.path.dirname(path)
    dirs = [d, os.path.join(d, "backups")]
    cur = d
    seen = set()
    while cur and cur not in seen and cur != os.path.dirname(cur):
        seen.add(cur)
        cand = os.path.join(cur, "nightly_reports_backups")
        if os.path.isdir(cand):
            dirs.append(cand)
        cur = os.path.dirname(cur)
    return dirs


def has_fresh_backup(path):
    stem = os.path.splitext(os.path.basename(path))[0]
    base = os.path.basename(path)
    prefixes = (stem + "_backup_", base + "_backup_")
    now = time.time()
    for d in backup_dirs_for(path):
        if not os.path.isdir(d):
            continue
        try:
            names = os.listdir(d)
        except Exception:
            continue
        for name in names:
            if not name.startswith(prefixes):
                continue
            try:
                age = now - os.path.getmtime(os.path.join(d, name))
            except Exception:
                continue
            if age <= MAX_AGE_SECONDS:
                return True
    return False


def main():
    try:
        data = read_stdin_json()
        if data.get("tool_name") not in ("Edit", "Write"):
            allow_silently()

        ti = data.get("tool_input") or {}
        session_id = data.get("session_id", "nosession")
        fp = ti.get("file_path") or ti.get("path") or ""
        if not fp or not is_target(fp):
            allow_silently()
        if not os.path.exists(fp):
            allow_silently()  # a new file has nothing to back up

        if has_fresh_backup(fp):
            allow_silently()

        stem = os.path.splitext(os.path.basename(fp))[0]
        default_into = os.path.join(os.path.dirname(fp), "backups")
        log_decision("guard_backup", {
            "session_id": session_id, "decision": "deny", "file": fp,
        })
        deny(EVENT, (
            "BLOCKED: no backup of %s from the last 60 minutes. Run "
            "`python3 ~/.claude/skills/research-records/scripts/backup.py %s "
            "\"<what this edit changes>\" --into %s` first, then retry." % (fp, fp, default_into)
        ))

        allow_silently()
    except SystemExit:
        raise
    except Exception:
        allow_silently()


if __name__ == "__main__":
    main()
