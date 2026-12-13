#!/usr/bin/env python3
"""E4 -- SessionStart guard: detect tampering and staleness the other hooks
cannot see from inside a single tool call.

Design: docs/enforcement.md, row E4 ("Hooks are a guardrail, not a security
boundary; E10 and E11 find what they miss" -- this is the lightest part of
that: a check at the top of every session).

On every session start:
  1. Parses ~/.claude/settings.json (override: CLAUDE_SETTINGS_PATH) as JSON.
     If it fails to parse, reports this -- invalid settings.json silently
     disables permission rules (hooks_facts.md item 8 / GH #84863), so a
     corrupted copy must never pass unnoticed.
  2. If GUARD_HOME/checksums.tsv exists (written by a separate audit tool,
     not built by this change), compares sha256 of each listed path and
     reports any mismatch. Absent file: skipped, not an error -- this hook
     does not generate the checksum file itself.
  3. If ~/2026_summer/BACKUP_STATUS.md exists (override: BACKUP_STATUS_PATH),
     reports any line whose timestamp is more than 2 days old or that is not
     marked `pushed`.

Emits additionalContext only when something is actually wrong, to avoid
noise at every session start. Fails open (exit 0, no output) on any
internal error.
"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from _common import read_stdin_json, allow_silently, allow, log_decision, guard_home  # noqa: E402

EVENT = "SessionStart"


def check_settings(path):
    if not os.path.exists(path):
        return None  # nothing to validate
    try:
        with open(path) as f:
            json.load(f)
        return None
    except Exception as e:
        return "settings.json at %s does not parse as JSON (%s)" % (path, e)


def check_checksums():
    tsv = os.path.join(guard_home(), "checksums.tsv")
    if not os.path.exists(tsv):
        return []
    problems = []
    try:
        with open(tsv) as f:
            for line in f:
                line = line.rstrip("\n")
                if not line or line.startswith("#"):
                    continue
                parts = line.split("\t")
                if len(parts) != 2:
                    continue
                path, want = parts
                path = os.path.expanduser(path)
                if not os.path.exists(path):
                    problems.append("%s is missing" % path)
                    continue
                h = hashlib.sha256()
                with open(path, "rb") as fh:
                    h.update(fh.read())
                got = h.hexdigest()
                if got != want:
                    problems.append("%s checksum changed" % path)
    except Exception:
        pass
    return problems


def check_backup_status(path):
    if not os.path.exists(path):
        return []
    problems = []
    cutoff = datetime.datetime.now() - datetime.timedelta(days=2)
    ts_re = re.compile(r"(\d{4}-\d{2}-\d{2})")
    try:
        with open(path) as f:
            for line in f:
                m = ts_re.search(line)
                if not m:
                    continue
                try:
                    d = datetime.datetime.strptime(m.group(1), "%Y-%m-%d")
                except Exception:
                    continue
                stale = d < cutoff
                not_pushed = "pushed" not in line.lower()
                if stale or not_pushed:
                    problems.append(line.strip())
    except Exception:
        pass
    return problems


def main():
    try:
        data = read_stdin_json()
        session_id = data.get("session_id", "nosession")

        settings_path = os.environ.get("CLAUDE_SETTINGS_PATH") or os.path.expanduser("~/.claude/settings.json")
        backup_path = os.environ.get("BACKUP_STATUS_PATH") or os.path.expanduser("~/2026_summer/BACKUP_STATUS.md")

        problems = []
        bad_settings = check_settings(settings_path)
        if bad_settings:
            problems.append(bad_settings)
        problems.extend("checksum: " + p for p in check_checksums())
        problems.extend("backup status: " + p for p in check_backup_status(backup_path))

        if problems:
            log_decision("session_check", {
                "session_id": session_id, "decision": "warn", "problems": problems,
            })
            allow(EVENT, {"additionalContext": "session_check found issues:\n- " + "\n- ".join(problems)})

        allow_silently()
    except SystemExit:
        raise
    except Exception:
        allow_silently()


if __name__ == "__main__":
    main()
