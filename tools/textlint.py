#!/usr/bin/env python3
"""Lint a .tex (or .md) report for language problems that a reviewer would flag.

textlint.py FILE [FILE2 ...]

Checks, each producing one row per hit:
  em_dash        an em dash (U+2014) or en dash (U+2013) used as a dash
                 (a hyphenated number range like "2004-2009" is not flagged)
  undefined_abbr an ALLCAPS token of 2-6 letters with no parenthetical
                 definition "(... ABBR ...)" earlier in the same file, and
                 not in the whitelist file (textlint_whitelist.txt next to
                 FILE, or passed with --whitelist)
  banned_word    a word from the banned list (skills/writing-style's own
                 list if it has one; else the small built-in fallback below)
  long_sentence  a sentence (split on .!?) of more than 40 words

Output: a TSV to stdout with columns line, number, source, status, matching
the texnums.py shape so the two tools can be diffed the same way; for
textlint "number" holds the offending token/count and "source" holds the
check name. "status" is "fail" for em_dash and banned_word (checkable,
unambiguous defects that block the gate) or "warn" for undefined_abbr and
long_sentence (judgment calls -- a real acronym, or a dense but correct
sentence -- so they are reported but do not fail by default).

Exit 1 if any fail row is produced; with --strict, exit 1 if any row
(fail or warn) is produced. A whitelist of known-fine abbreviations lives
in tools/textlint_whitelist.txt next to this script (project names,
conference names, common stats/CS acronyms); a per-report
textlint_whitelist.txt next to FILE, or --whitelist, adds to it.
"""
import argparse, re, sys, os

FALLBACK_BANNED = [
    "delve", "leverage", "utilize", "robust", "seamless", "cutting-edge",
    "furthermore", "moreover", "in conclusion", "it is important to note",
    "paradigm", "synerg", "holistic", "unleash", "game-changer", "landscape",
]

DASH_RE = re.compile(r"[–—]")
RANGE_DASH_RE = re.compile(r"\d\s*[–—]\s*\d")
ABBR_RE = re.compile(r"\b[A-Z]{2,6}\b")
DEFN_RE = re.compile(r"\(([^)]*)\)")
SENT_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")


def find_banned_list():
    here = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(here)
    cand = os.path.join(repo_root, "skills", "writing-style", "references", "banned_words.txt")
    if os.path.isfile(cand):
        with open(cand) as f:
            words = [w.strip().lower() for w in f if w.strip() and not w.startswith("#")]
        if words:
            return words
    return FALLBACK_BANNED


CHECK_STATUS = {
    "em_dash": "fail",
    "banned_word": "fail",
    "undefined_abbr": "warn",
    "long_sentence": "warn",
}


def load_whitelist(tex_path, explicit):
    names = set()
    here = os.path.dirname(os.path.abspath(__file__))
    paths = [os.path.join(here, "textlint_whitelist.txt")]
    if explicit:
        paths.append(explicit)
    paths.append(os.path.join(os.path.dirname(os.path.abspath(tex_path)), "textlint_whitelist.txt"))
    for p in paths:
        if p and os.path.isfile(p):
            with open(p) as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#"):
                        names.add(line)
    return names


def strip_comments_and_commands(line):
    # drop a LaTeX comment (not \%)
    line = re.sub(r"(?<!\\)%.*$", "", line)
    return line


def process_file(path, whitelist_arg, rows, had_failure):
    with open(path, errors="replace") as f:
        lines = f.readlines()

    banned = find_banned_list()
    whitelist = load_whitelist(path, whitelist_arg)

    full_text = "\n".join(strip_comments_and_commands(l) for l in lines)
    defined = set()
    for dm in DEFN_RE.finditer(full_text):
        inner = dm.group(1)
        for am in ABBR_RE.finditer(inner):
            defined.add(am.group(0))

    seen_defined_so_far = set()
    buf_sentence = []
    buf_start_line = None

    def flag(lineno, token, check):
        rows.append((lineno, token, check, CHECK_STATUS[check]))
        had_failure[0] = True

    for i, raw in enumerate(lines, start=1):
        line = strip_comments_and_commands(raw.rstrip("\n"))
        if not line.strip():
            continue

        # em dash / en dash used as a dash (not a numeric range)
        for dm in DASH_RE.finditer(line):
            ctx = line[max(0, dm.start() - 1):dm.start() + 2]
            if RANGE_DASH_RE.search(line[max(0, dm.start() - 2):dm.start() + 3]):
                continue
            flag(i, repr(dm.group(0)), "em_dash")

        # undefined abbreviations: track definitions as we go, flag first
        # use that comes before (or without) any definition
        for am in ABBR_RE.finditer(line):
            tok = am.group(0)
            if tok in whitelist:
                continue
            is_def_here = False
            after = line[am.end():am.end() + 4]
            before_paren = line[:am.start()].rstrip().endswith("(")
            if before_paren or after.startswith(")"):
                is_def_here = True
            win_start = max(0, am.start() - 60)
            win_end = min(len(line), am.end() + 60)
            if "(" in line[am.start():win_end] and ")" in line[am.start():win_end]:
                is_def_here = True
            if tok in seen_defined_so_far:
                continue
            if is_def_here:
                seen_defined_so_far.add(tok)
                continue
            if tok in defined and tok not in seen_defined_so_far:
                # defined later in the file but used here first: still flag
                flag(i, tok, "undefined_abbr")
                continue
            if tok not in defined:
                flag(i, tok, "undefined_abbr")

        low = line.lower()
        for w in banned:
            if w in low:
                flag(i, w, "banned_word")

        # long sentences: accumulate across lines until a terminator, since
        # each sentence in these reports is usually its own line already
        buf_sentence.append(line)
        if buf_start_line is None:
            buf_start_line = i
        joined = " ".join(buf_sentence)
        for sm in SENT_SPLIT_RE.split(joined):
            pass
        if re.search(r"[.!?]\s*$", line.strip()):
            text = " ".join(buf_sentence)
            for sent in SENT_SPLIT_RE.split(text):
                words = [w for w in re.findall(r"[A-Za-z'\-]+", sent)]
                if len(words) > 40:
                    flag(buf_start_line, str(len(words)), "long_sentence")
            buf_sentence = []
            buf_start_line = None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--whitelist", default=None)
    ap.add_argument("--strict", action="store_true", help="also fail on warn rows")
    args = ap.parse_args()

    rows = []
    had_failure = [False]
    for path in args.files:
        process_file(path, args.whitelist, rows, had_failure)

    rows.sort(key=lambda r: r[0])
    print("line\tnumber\tsource\tstatus")
    for line, number, source, status in rows:
        print(f"{line}\t{number}\t{source}\t{status}")

    fail_count = sum(1 for r in rows if r[3] == "fail")
    warn_count = sum(1 for r in rows if r[3] == "warn")
    if warn_count:
        by_check = {}
        for _l, _n, check, status in rows:
            if status == "warn":
                by_check[check] = by_check.get(check, 0) + 1
        parts = ", ".join(f"{v} {k}" for k, v in by_check.items())
        print(f"textlint: {warn_count} warning(s): {parts}", file=sys.stderr)

    failed = fail_count > 0 or (args.strict and warn_count > 0)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
