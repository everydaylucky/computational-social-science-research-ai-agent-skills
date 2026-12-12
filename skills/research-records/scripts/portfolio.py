#!/usr/bin/env python3
"""portfolio.py: keep a paper-by-paper hub in line with its registry (PROJECTS.yaml).

Usage:
    portfolio.py sync  [hub]      create or update the shortcuts listed under `links` (never touches real files)
    portfolio.py check [hub]      read-only status report for every paper
    portfolio.py where <keyword> [hub]   look a paper up by id, alias, title, method or notes
    portfolio.py find <paper keyword> <file-name part> [hub]
                                  file-name search, only inside that paper's registered paths (depth 5)

hub defaults to the $PAPER_HUB environment variable; if that is unset, it falls back to
~/research_hub as a generic placeholder. Set $PAPER_HUB (or pass [hub] explicitly) for real use.
Only the registered paths are inspected; nothing is searched recursively.
"""
import os
import subprocess
import sys
from pathlib import Path

import yaml

DEFAULT_HUB = Path(os.environ.get("PAPER_HUB", Path.home() / "2026_summer" / "wikipedia_research"))
REQUIRED = ["title", "venue", "status", "repo", "overleaf"]


def load(hub: Path) -> dict:
    reg = yaml.safe_load((hub / "PROJECTS.yaml").read_text()) or {}
    reg.setdefault("papers", [])
    reg.setdefault("shared", {})
    reg.setdefault("scratch_roots", [])
    return reg


def link_one(folder: Path, name: str, target: str) -> str:
    dst = folder / name
    if dst.is_symlink():
        if os.readlink(dst) == target:
            return f"  ok       {dst.relative_to(folder.parent.parent)}"
        dst.unlink()
        dst.symlink_to(target)
        return f"  updated  {dst.relative_to(folder.parent.parent)} -> {target}"
    if dst.exists():
        return f"  SKIP     {dst} is a real file or folder; not replaced"
    dst.symlink_to(target)
    return f"  created  {dst.relative_to(folder.parent.parent)} -> {target}"


def sync(hub: Path) -> None:
    reg = load(hub)
    for name, target in (reg["shared"] or {}).items():
        (hub / "shared").mkdir(exist_ok=True)
        print(link_one(hub / "shared", name, str(target)))
    for p in reg["papers"]:
        folder = hub / ("archive" if p.get("status") == "archived" else "papers") / p["id"]
        folder.mkdir(parents=True, exist_ok=True)
        print(p["id"])
        links = p.get("links") or {}
        for name, target in links.items():
            print(link_one(folder, name, str(target)))
        for child in folder.iterdir():
            if child.is_symlink() and child.name not in links:
                child.unlink()
                print(f"  removed  stale shortcut {child.name}")


def git(repo: Path, *args: str) -> str:
    try:
        r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, timeout=60)
        return r.stdout.strip() if r.returncode == 0 else ""
    except subprocess.TimeoutExpired:
        return "?timeout"


def on_scratch(path: str, roots: list) -> bool:
    real = os.path.realpath(path)
    return any(real.startswith(os.path.realpath(r)) for r in roots)


def check(hub: Path) -> None:
    reg = load(hub)
    roots = reg["scratch_roots"]
    for p in reg["papers"]:
        pid = p["id"]
        folder = hub / ("archive" if p.get("status") == "archived" else "papers") / pid
        issues, info = [], []
        if not folder.is_dir():
            issues.append("paper folder missing (run sync)")
        empty = [k for k in REQUIRED if not str(p.get(k) or "").strip() or str(p.get(k)).strip().upper() == "TBD"]
        if empty:
            issues.append("empty fields: " + ", ".join(empty))
        rec = p.get("records", "here")
        rec_dir = folder if rec == "here" else Path(rec)
        for f in ("README.md",) if rec != "here" else ("README.md", "JOURNAL.md", "DECISIONS.md"):
            if not (folder / f).exists():
                issues.append(f"missing {f}")
        if rec != "here" and not (rec_dir / "JOURNAL.md").exists():
            issues.append(f"records path has no JOURNAL.md: {rec_dir}")
        for name, target in (p.get("links") or {}).items():
            target = str(target)
            if not os.path.exists(target):
                issues.append(f"link '{name}' target missing: {target}")
                continue
            tags = []
            if on_scratch(target, roots):
                tags.append("scratch")
            if (Path(target) / ".git").exists():
                branch = git(Path(target), "rev-parse", "--abbrev-ref", "HEAD")
                dirty = git(Path(target), "status", "--porcelain", "-uno")
                n_dirty = len(dirty.splitlines()) if dirty and dirty != "?timeout" else 0
                ahead = git(Path(target), "rev-list", "--count", "@{u}..HEAD")
                tags.append(f"git:{branch or '?'}")
                if n_dirty:
                    tags.append(f"{n_dirty} uncommitted")
                if ahead and ahead not in ("0", "?timeout"):
                    tags.append(f"{ahead} unpushed")
                envs = [f for f in git(Path(target), "ls-files").splitlines()
                        if os.path.basename(f) == ".env" or f.endswith("/.env")]
                if envs:
                    issues.append(f"'{name}' tracks secret files: {', '.join(envs)}")
            info.append(f"{name}[{' '.join(tags)}]" if tags else name)
        print(f"\n== {pid}  ({p.get('venue') or 'TBD'}, {p.get('status')})")
        print("   links: " + (", ".join(info) or "none"))
        for i in issues:
            print("   ! " + i)
    print()


def where(keyword: str, hub: Path) -> None:
    reg = load(hub)
    kw = keyword.lower()
    hits = 0
    for p in reg["papers"]:
        hay = " ".join(str(p.get(k, "")) for k in ("id", "aliases", "title", "method", "notes", "venue")).lower()
        if kw in hay:
            hits += 1
            sub = "archive" if p.get("status") == "archived" else "papers"
            print(f"{p['id']}  ({p.get('venue')}, {p.get('status')})")
            print(f"  hub: {hub / sub / p['id']}")
            for name, target in (p.get("links") or {}).items():
                print(f"  {name}: {target}")
    if not hits:
        print(f"no paper matches '{keyword}'")


SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", ".hfcache", "node_modules", ".ipynb_checkpoints", ".pytest_cache"}


def find(keyword: str, pattern: str, hub: Path, depth: int = 5) -> None:
    """File-name search inside the registered paths of the matching papers only, depth-limited, no symlink following."""
    reg = load(hub)
    kw, pat = keyword.lower(), pattern.lower()
    papers = [p for p in reg["papers"]
              if kw in " ".join(str(p.get(k, "")) for k in ("id", "aliases", "title", "method")).lower()]
    if not papers:
        sys.exit(f"no paper matches '{keyword}'")
    seen = set()
    for p in papers:
        print(f"== {p['id']}")
        for name, target in (p.get("links") or {}).items():
            root = os.path.realpath(str(target))
            if not os.path.isdir(root):
                continue
            base_depth = root.rstrip("/").count("/")
            dev = os.stat(root).st_dev
            for cur, dirs, files in os.walk(root):
                d = cur.count("/") - base_depth
                dirs[:] = [x for x in dirs if x not in SKIP_DIRS and d < depth
                           and os.stat(os.path.join(cur, x)).st_dev == dev]
                for f in files + dirs:
                    full = os.path.join(cur, f)
                    if pat in f.lower() and full not in seen:
                        seen.add(full)
                        print(f"  {name}/{os.path.relpath(os.path.join(cur, f), root)}")


def main(argv: list) -> None:
    if not argv or argv[0] not in ("sync", "check", "where", "find"):
        sys.exit(__doc__)
    cmd = argv[0]
    if cmd == "find":
        if len(argv) < 3:
            sys.exit(__doc__)
        find(argv[1], argv[2], Path(argv[3]) if len(argv) > 3 else DEFAULT_HUB)
        return
    if cmd == "where":
        if len(argv) < 2:
            sys.exit(__doc__)
        where(argv[1], Path(argv[2]) if len(argv) > 2 else DEFAULT_HUB)
        return
    hub = Path(argv[1]) if len(argv) > 1 else DEFAULT_HUB
    sync(hub) if cmd == "sync" else check(hub)


if __name__ == "__main__":
    main(sys.argv[1:])
