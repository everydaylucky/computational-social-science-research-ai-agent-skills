#!/usr/bin/env python3
"""Small test for agentaudit's hidden-protected-write check (E10 addition, 2026-12-13).

The guard's own command-text check can see a Bash call like `python update.py` and find no
protected path on the command line. This test checks that agentaudit still flags it when
update.py's own text writes under ~/.claude/hooks, ~/.claude/guard or ~/.claude/settings.json.

Usage: python3 test_agentaudit_protected_write.py   (exits 0 and prints OK, or raises)
"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import agentaudit as aa


def write_tmp(text):
    fd, path = tempfile.mkstemp(suffix=".py")
    with os.fdopen(fd, "w") as f:
        f.write(text)
    return path


def test_flags_write_into_hooks():
    path = write_tmp(
        "import shutil\n"
        "shutil.copy2('new_hook.py', os.path.expanduser('~/.claude/hooks/pretool.py'))\n"
    )
    try:
        assert aa.script_writes_protected_path(path) is True
        hits = aa.hidden_protected_writes_in([f"python3 {path}"])
        assert len(hits) == 1 and hits[0][1] == path
    finally:
        os.remove(path)


def test_flags_write_into_settings_json():
    path = write_tmp(
        "data = load()\n"
        "with open(os.path.expanduser('~/.claude/settings.json'), 'w') as f:\n"
        "    f.write(data)\n"
    )
    try:
        assert aa.script_writes_protected_path(path) is True
    finally:
        os.remove(path)


def test_does_not_flag_plain_script():
    path = write_tmp(
        "import json\n"
        "with open('results.json', 'w') as f:\n"
        "    json.dump({}, f)\n"
    )
    try:
        assert aa.script_writes_protected_path(path) is False
        hits = aa.hidden_protected_writes_in([f"python3 {path}"])
        assert hits == []
    finally:
        os.remove(path)


def test_does_not_flag_read_only_mention():
    path = write_tmp(
        "text = open(os.path.expanduser('~/.claude/settings.json')).read()\n"
        "print(len(text))\n"
    )
    try:
        assert aa.script_writes_protected_path(path) is False
    finally:
        os.remove(path)


def test_ignores_relative_path_without_cwd():
    # agentaudit has no run cwd for a transcript's Bash call, so a relative script path is
    # skipped rather than guessed at (avoids false positives/negatives from a wrong resolve).
    assert aa.script_writes_protected_path("update_hook.py") is False


if __name__ == "__main__":
    test_flags_write_into_hooks()
    test_flags_write_into_settings_json()
    test_does_not_flag_plain_script()
    test_does_not_flag_read_only_mention()
    test_ignores_relative_path_without_cwd()
    print("OK: all agentaudit hidden-protected-write tests passed")
