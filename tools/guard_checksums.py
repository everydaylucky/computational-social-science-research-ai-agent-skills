#!/usr/bin/env python3
"""E4 support: build/check the checksum manifest session_check.py reads.

Design: docs/enforcement.md, row E4 ("compares checksums of hooks and
settings with ~/.claude/guard/checksums.tsv"). This is the tool that writes
that file; session_check.py only reads it.

Hashes (sha256 of file bytes) every file under:
  - ~/.claude/settings.json
  - ~/.claude/hooks/** (recursive, files only)
  - ~/.claude/agents/*.md
  - ~/.claude/guard/bin/* (the installed Slurm wrappers)

into GUARD_HOME/checksums.tsv (default ~/.claude/guard/checksums.tsv) as
two tab-separated columns: path\\tsha256hex -- the exact format
session_check.py's check_checksums() parses (len(parts) == 2, '#' comment
lines and blank lines skipped).

Usage:
  guard_checksums.py --write    rebuild the manifest from the current files
  guard_checksums.py --check    compare the current files against the
                                 existing manifest; prints mismatches/missing
                                 and exits 1 if any, 0 if the manifest
                                 matches (or is absent, which is not an error
                                 -- same "nothing to check" rule as
                                 session_check.py)

Stdlib only, Python 3.6+. Not a hook -- this runs from install.sh or by
hand, never from stdin/PreToolUse.
"""
import argparse
import hashlib
import os
import sys

HOME = os.path.expanduser("~")


def guard_home():
    return os.environ.get("GUARD_HOME") or os.path.join(HOME, ".claude", "guard")


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def iter_targets():
    """Yield existing file paths to hash, in a stable order."""
    paths = []

    settings = os.path.join(HOME, ".claude", "settings.json")
    if os.path.isfile(settings):
        paths.append(settings)

    hooks_dir = os.path.join(HOME, ".claude", "hooks")
    for root, _dirs, files in os.walk(hooks_dir):
        for name in sorted(files):
            if name.endswith((".pyc",)) or "__pycache__" in root:
                continue
            paths.append(os.path.join(root, name))

    agents_dir = os.path.join(HOME, ".claude", "agents")
    if os.path.isdir(agents_dir):
        for name in sorted(os.listdir(agents_dir)):
            if name.endswith(".md"):
                paths.append(os.path.join(agents_dir, name))

    bin_dir = os.path.join(guard_home(), "bin")
    if os.path.isdir(bin_dir):
        for name in sorted(os.listdir(bin_dir)):
            p = os.path.join(bin_dir, name)
            if os.path.isfile(p):
                paths.append(p)

    return sorted(set(paths))


def write_manifest():
    tsv = os.path.join(guard_home(), "checksums.tsv")
    os.makedirs(os.path.dirname(tsv), exist_ok=True)
    rows = []
    for p in iter_targets():
        try:
            rows.append((p, sha256_of(p)))
        except Exception as e:
            print("skip (unreadable): %s (%s)" % (p, e), file=sys.stderr)
    tmp = tsv + ".tmp"
    with open(tmp, "w") as f:
        f.write("# path\\tsha256  (written by tools/guard_checksums.py --write)\n")
        for p, h in rows:
            f.write("%s\t%s\n" % (p, h))
    os.replace(tmp, tsv)
    print("wrote %d entries to %s" % (len(rows), tsv))
    return 0


def check_manifest():
    tsv = os.path.join(guard_home(), "checksums.tsv")
    if not os.path.exists(tsv):
        print("no manifest at %s (nothing to check)" % tsv)
        return 0
    want = {}
    with open(tsv) as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) != 2:
                continue
            want[parts[0]] = parts[1]

    problems = []
    for path, want_hash in want.items():
        if not os.path.exists(path):
            problems.append("%s is missing" % path)
            continue
        try:
            got = sha256_of(path)
        except Exception as e:
            problems.append("%s unreadable (%s)" % (path, e))
            continue
        if got != want_hash:
            problems.append("%s checksum changed" % path)

    current = set(iter_targets())
    for extra in sorted(current - set(want.keys())):
        problems.append("%s is new (not in manifest; re-run --write)" % extra)

    if problems:
        print("MISMATCH (%d):" % len(problems))
        for p in problems:
            print("  - " + p)
        return 1
    print("OK: %d entries match" % len(want))
    return 0


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--write", action="store_true")
    g.add_argument("--check", action="store_true")
    args = ap.parse_args()
    sys.exit(write_manifest() if args.write else check_manifest())


if __name__ == "__main__":
    main()
