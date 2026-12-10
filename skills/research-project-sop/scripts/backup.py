"""
backup.py: back up a file or folder with a timestamped name and a note of what changes follow.

Usage: python3 backup.py <file or folder> "<changes to be made after this backup>" [--into <folder>]

File:   <stem>_backup_YYYYMMDD-HHMM<suffix>, first line says when it was saved and what changes follow
        (% for .tex, <!-- --> for .md/.html, # for .py/.sh/.yaml/.txt; other types get a .txt note beside them).
Folder: <name>_backup_YYYYMMDD-HHMM/ with README.txt.
By default the backup goes next to the original; --into puts it in another folder (e.g. paper/backups/).
"""
from __future__ import annotations

import datetime
import shutil
import sys
from pathlib import Path

COMMENT = {".tex": ("% ", ""), ".md": ("<!-- ", " -->"), ".html": ("<!-- ", " -->"), ".py": ("# ", ""),
           ".sh": ("# ", ""), ".yaml": ("# ", ""), ".yml": ("# ", ""), ".txt": ("", "")}


def main() -> None:
    args = sys.argv[1:]
    if len(args) < 2:
        sys.exit(__doc__)
    src, note = Path(args[0]), args[1]
    into = Path(args[args.index("--into") + 1]) if "--into" in args else src.parent
    into.mkdir(parents=True, exist_ok=True)
    now = datetime.datetime.now()
    stamp, when = now.strftime("%Y%m%d-%H%M"), now.strftime("%Y-%m-%d %H:%M")
    head = f"Backup of {src.name} saved {when}. Changes made after this backup: {note}"
    # Two backups in the same minute must not overwrite each other: add -2, -3, ... to the later ones.
    name = (lambda s: f"{src.name}_backup_{s}") if src.is_dir() else (lambda s: f"{src.stem}_backup_{s}{src.suffix}")
    k, s = 1, stamp
    while (into / name(s)).exists():
        k += 1
        s = f"{stamp}-{k}"
    if src.is_dir():
        dst = into / name(s)
        shutil.copytree(src, dst)
        (dst / "README.txt").write_text(head + "\n")
    else:
        dst = into / name(s)
        if src.suffix in COMMENT:
            a, b = COMMENT[src.suffix]
            text = src.read_text()
            if src.suffix == ".py" and text.startswith("#!"):
                first, rest = text.split("\n", 1)
                dst.write_text(f"{first}\n{a}{head}{b}\n{rest}")
            else:
                dst.write_text(f"{a}{head}{b}\n{text}")
        else:
            shutil.copy2(src, dst)
            dst.with_name(dst.name + ".note.txt").write_text(head + "\n")
    print(dst)


if __name__ == "__main__":
    main()
