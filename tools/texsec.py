#!/usr/bin/env python3
"""Read or find parts of a LaTeX or Markdown file without reading the whole file.
(Markdown: # headings are sections, ## subsections, and so on.)

  texsec FILE                      outline: every \\section, \\subsection, table and figure with line ranges and word counts
  texsec FILE "Results"            print the section (or subsection) whose title contains the words, with line numbers
  texsec FILE --label tab:main     print the environment or section that holds \\label{tab:main}
  texsec FILE --grep "retention"   matching lines with line numbers and the section each sits in

Line numbers match the file, so an edit can target them directly.
"""
import argparse, re, sys

HEAD = re.compile(r"^\s*\\(part|chapter|section|subsection|subsubsection|paragraph)\*?\{(.+?)\}\s*$")
LEVEL = {"part": 0, "chapter": 1, "section": 2, "subsection": 3, "subsubsection": 4, "paragraph": 5}


MDHEAD = re.compile(r"^(#{1,6})\s+(.+?)\s*$")


def outline(lines, md=False):
    heads, fence = [], False
    for i, l in enumerate(lines):
        if md:
            if l.startswith("```"):
                fence = not fence
            m = None if fence else MDHEAD.match(l)
            if m:
                heads.append([i, len(m.group(1)) + 1, m.group(2)])
            continue
        m = HEAD.match(l)
        if m:
            heads.append([i, LEVEL[m.group(1)], m.group(2)])
    out = []
    for k, (i, lev, t) in enumerate(heads):
        end = next((j for j, l2, _ in heads[k + 1:] if l2 <= lev), len(lines))
        out.append((i, end, lev, t))
    return out


def show(lines, a, b):
    for i in range(a, b):
        print(f"{i + 1:5d}  {lines[i]}", end="" if lines[i].endswith("\n") else "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file"); ap.add_argument("title", nargs="?")
    ap.add_argument("--label"); ap.add_argument("--grep")
    a = ap.parse_args()
    lines = open(a.file, errors="ignore").readlines()
    md = a.file.endswith((".md", ".markdown"))
    secs = outline(lines, md)
    where = lambda i: next((t for s, e, lev, t in reversed(secs) if s <= i), "(preamble)")
    if a.grep:
        rx = re.compile(a.grep, re.I)
        for i, l in enumerate(lines):
            if rx.search(l):
                print(f"{i + 1:5d} [{where(i)[:30]}] {l.strip()[:160]}")
        return
    if a.label:
        i = next((i for i, l in enumerate(lines) if f"\\label{{{a.label}}}" in l), None)
        if i is None:
            sys.exit("label not found")
        s = next((j for j in range(i, -1, -1) if re.search(r"\\begin\{(table|figure|equation|align)\*?\}", lines[j])), None)
        if s is not None and i - s < 200:
            env = re.search(r"\\begin\{(\w+\*?)\}", lines[s]).group(1)
            e = next(j for j in range(i, len(lines)) if f"\\end{{{env}}}" in lines[j]) + 1
            return show(lines, s, e)
        sec = next((x for x in reversed(secs) if x[0] <= i), None)
        return show(lines, sec[0], sec[1])
    if a.title:
        hit = [x for x in secs if a.title.lower() in x[3].lower()]
        if not hit:
            sys.exit("no section title contains that text; run without a title to see the outline")
        s, e, _, _ = hit[0]
        return show(lines, s, e)
    for s, e, lev, t in secs:
        words = len(re.sub(r"\\[a-zA-Z]+|[{}%]", " ", "".join(lines[s:e])).split())
        print(f"{'  ' * (lev - 2)}{t[:70]:70s} lines {s + 1}-{e}  ~{words} words")
    for i, l in enumerate(lines):
        m = re.search(r"\\begin\{(table|figure)\*?\}", l)
        if m:
            lab = next((re.search(r"\\label\{([^}]+)\}", x).group(1) for x in lines[i:i + 80] if "\\label{" in x), "?")
            print(f"  [{m.group(1)} {lab}] line {i + 1}")


if __name__ == "__main__":
    main()
