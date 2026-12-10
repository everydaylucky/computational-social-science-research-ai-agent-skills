#!/usr/bin/env python3
"""Track changes to the text files of a project (tex, bib, md, py, R, sh, yaml), so Claude
sees what the researcher changed since Claude last looked, without rereading files.

A hidden git repository in ~/.cache/track/ (one per tracked folder) holds snapshots. The project folder
itself is not touched, and data files are never copied (text files under 2 MB only).

  track add DIR [--name N] [--include paper,.,code/pipeline]
                               start tracking a folder or only the listed parts ('.' = top-level files)
  track snap DIR [-m MSG]      take a snapshot (Claude runs this after its own edits)
  track diff DIR [--stat]      changes since the last snapshot, i.e. edits made by someone else
  track log DIR                past snapshots
  track pending                one line per tracked folder with changed files (used by the prompt hook)

Snapshots made by Claude are labelled "claude: ..."; "track diff" after a snapshot shows only
what changed later. Same idea as the shadow git repositories that Cline and Claude Code
checkpoints use.
"""
import argparse, hashlib, json, os, subprocess, sys

HOME = os.path.expanduser("~/.cache/track")
REG = os.path.join(HOME, "registry.json")
EXT = (".tex", ".bib", ".md", ".py", ".r", ".R", ".sh", ".yaml", ".yml", ".sbatch")
SKIP_DIRS = {".git", "__pycache__", "archive", "backups", "paper_backups", "node_modules", ".ipynb_checkpoints"}


def reg():
    return json.load(open(REG)) if os.path.exists(REG) else {}


def gitdir(d):
    return os.path.join(HOME, hashlib.md5(os.path.realpath(d).encode()).hexdigest()[:12])


def git(d, *args, capture=True):
    cmd = ["git", f"--git-dir={gitdir(d)}", f"--work-tree={os.path.realpath(d)}", *args]
    return subprocess.run(cmd, capture_output=capture, text=True)


def files(d, maxdepth=6):
    root = os.path.realpath(d)
    inc = reg().get(root, {}).get("include") or ["."]
    out = []
    for sub in inc:
        top = os.path.normpath(os.path.join(root, sub))
        if os.path.isfile(top):
            out.append(os.path.relpath(top, root)); continue
        out += walk(root, top, 1 if sub == "." else maxdepth)
    return sorted(set(out))


def walk(root, top, maxdepth):
    out = []
    for cur, dirs, fs in os.walk(top):
        if cur[len(top):].count(os.sep) >= maxdepth - 1:
            dirs[:] = []
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not x.startswith(".") and not os.path.islink(os.path.join(cur, x))]
        for f in fs:
            p = os.path.join(cur, f)
            if f.endswith(EXT) and not os.path.islink(p) and os.path.getsize(p) < 2_000_000:
                out.append(os.path.relpath(p, root))
    return out


def stage(d):
    git(d, "add", "-A", "--ignore-errors", "--", *files(d))
    # drop files that were deleted
    git(d, "add", "-u")


def snap(d, msg):
    stage(d)
    r = git(d, "commit", "-q", "-m", msg, "--allow-empty")
    return r.returncode == 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("add"); s.add_argument("dir"); s.add_argument("--name")
    s.add_argument("--include", help="comma list of subfolders or files to track; '.' means top-level files only (default: everything)")
    s = sp.add_parser("snap"); s.add_argument("dir"); s.add_argument("-m", default="claude: snapshot")
    s = sp.add_parser("diff"); s.add_argument("dir"); s.add_argument("--stat", action="store_true"); s.add_argument("path", nargs="*")
    s = sp.add_parser("log"); s.add_argument("dir")
    sp.add_parser("pending")
    a = ap.parse_args()
    os.makedirs(HOME, exist_ok=True)
    if a.cmd == "add":
        g = gitdir(a.dir)
        if not os.path.exists(g):
            subprocess.run(["git", "init", "-q", "--bare", g], check=True)
            git(a.dir, "config", "user.name", "track"); git(a.dir, "config", "user.email", "track@localhost")
            git(a.dir, "config", "core.bare", "false")
        r = reg(); r[os.path.realpath(a.dir)] = {"name": a.name or os.path.basename(os.path.realpath(a.dir)),
                                                 "include": a.include.split(",") if a.include else None}
        json.dump(r, open(REG, "w"), indent=1)
        snap(a.dir, "start tracking")
        print(f"tracking {a.dir}: {len(files(a.dir))} text files")
    elif a.cmd == "snap":
        snap(a.dir, a.m); print("snapshot taken")
    elif a.cmd == "diff":
        stage(a.dir)
        args = ["diff", "--cached", "--stat"] if a.stat else ["diff", "--cached", "-U2", "--word-diff=plain"]
        out = git(a.dir, *args, "--", *a.path).stdout
        print(out if out.strip() else "no changes since the last snapshot")
    elif a.cmd == "log":
        print(git(a.dir, "log", "--format=%ad  %s", "--date=format:%m-%d %H:%M", "-30", "--stat=100,60").stdout)
    elif a.cmd == "pending":
        for d, info in reg().items():
            name = info["name"]
            if not os.path.isdir(d):
                continue
            stage(d)
            ch = git(d, "diff", "--cached", "--name-only").stdout.split()
            if ch:
                print(f"{name}: {len(ch)} files changed since Claude's last snapshot ({', '.join(ch[:6])}{' ...' if len(ch) > 6 else ''}). Run `track diff {d}` before editing them, then `track snap {d}` after.")


if __name__ == "__main__":
    main()
