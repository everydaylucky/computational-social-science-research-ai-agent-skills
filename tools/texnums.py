#!/usr/bin/env python3
"""Check that numbers in a .tex report sentence match the source-file comment that follows it.

Convention (see nightly_reports/PROCESS.md and sections/icwsm/ddi.tex,
sections/cscw/reply_source.tex): a sentence states a number, and a LaTeX
comment somewhere in the same paragraph (i.e. before the next blank line)
names the TSV/CSV/JSON/MD file the number came from, e.g.:

    Of these 14,924 questions, 27 percent never got a reply.
    % results/counts.tsv, "S: no-reply share" 26.68; checks/x.tsv, rows 14,924

texnums.py FILE.tex [FILE2.tex ...] [--strict]

For each "% <path>...: <key> <value>, ..." comment:
  - resolves <path> against a base directory (see path resolution below)
  - checks every number written in the comment appears in that file
    (rounding to the number of digits shown, thousands separators and
    percent-vs-fraction forms allowed)
For each sentence (a run of non-comment lines up to the next comment or
blank line): checks every number in it appears in some comment, or some
resolved source file, anywhere in the same paragraph (the comment does not
have to be the line directly below the sentence).

Output: a TSV to stdout with columns line, number, source, status, where
status is one of:
  ok                     the number was found where it should be
  fail_not_in_source     the comment names a file that DID resolve, but the
                          number is not in it -- a real, checkable mismatch
  warn_source_unresolved the comment names a file that could not be found,
                          so the number could not be checked either way
  warn_uncommented       a sentence states a number with no comment, or a
                          comment number outside any path segment, covering it
                          anywhere in the paragraph

Exit code is 1 if any row is fail_*, or (with --strict) if any row is
fail_* or warn_*; else 0. A one-line warning count is also written to
stderr whenever there are warn_* rows, since those do not fail the gate
but are worth a human glance.

Path resolution
  Starting at the .tex file's directory, walk upward looking for a file
  named "texnums.paths" (TSV: glob-pattern-for-the-tex-path<TAB>base-dir,
  base-dir relative to the directory holding texnums.paths). The most
  specific (longest) matching pattern wins. If no texnums.paths is found,
  or no pattern matches, the base dir is the .tex file's own directory.
  A line "% texnums-base: <dir>" anywhere in the file overrides the base
  dir (relative to the mapped base dir, else to the .tex file's directory,
  else treated as absolute) for every bare-filename comment from that line
  to the end of the file (or until the next such line) -- for files like
  qD.tex that name one working folder once and then use bare filenames.
  A bare filename (no directory in the comment) is otherwise searched for
  by basename under the base dir (bounded depth, since these are small
  per-task folders named by the mapping file, never a shared filesystem
  root).

Ignored by rule (not flagged even when they don't resolve to a source file):
  - four-digit numbers that read as a year, 1900-2099
  - a number immediately preceded by "Section", "Table", "Figure",
    "Appendix" or inside \\ref{...}/\\label{...} (a cross-reference, not data)
  - numbers spelled as words (not matched by the numeric regex at all, so
    nothing to do: "ten groups" never produces a numeric token)
"""
import argparse, re, sys, os, json, fnmatch, subprocess

NUM_RE = re.compile(
    r"(?<![A-Za-z0-9_])[-+]?\d{1,3}(?:,\d{3})+(?:\.\d+)?(?![A-Za-z0-9_])"
    r"|(?<![A-Za-z0-9_])[-+]?\d+(?:\.\d+)?(?![A-Za-z0-9_])"
)
YEAR_RE = re.compile(r"^(19|20)\d{2}$")
COMMENT_RE = re.compile(r"(?<!\\)%(.*)$")
BASE_DIRECTIVE_RE = re.compile(r"^\s*texnums-base:\s*(.+?)\s*$", re.IGNORECASE)
PATH_SEG_RE = re.compile(r"^\s*([\w./\-]+\.(?:tsv|csv|json|md))\s*[:,]?\s*(.*)$", re.IGNORECASE)
REF_BEFORE_RE = re.compile(r"(Section|Table|Figure|Appendix)\s*$", re.IGNORECASE)
DERIVED_MARKER_RE = re.compile(r"derived\s*:", re.IGNORECASE)
JOB_BEFORE_RE = re.compile(r"\bjobs?\s*$", re.IGNORECASE)
EQUALS_BEFORE_RE = re.compile(r"=\s*$")

FAIL_STATUSES = {"fail_not_in_source"}
WARN_STATUSES = {"warn_source_unresolved", "warn_uncommented"}
# ok_derived is neither: a number computed from other numbers in the same
# comment (a ratio, a sum, a job id), not itself required to sit in the file


def split_top_level(text, sep=";"):
    """Split on sep, but not inside [...] or (...)."""
    parts, depth, cur = [], 0, []
    for ch in text:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth = max(0, depth - 1)
        if ch == sep and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    parts.append("".join(cur))
    return [p for p in (s.strip() for s in parts) if p]


def find_report_root_mapping(tex_path):
    d = os.path.dirname(os.path.abspath(tex_path))
    while True:
        cand = os.path.join(d, "texnums.paths")
        if os.path.isfile(cand):
            return d, cand
        parent = os.path.dirname(d)
        if parent == d:
            return os.path.dirname(os.path.abspath(tex_path)), None
        d = parent


def load_mapping(mapping_file):
    rows = []
    if not mapping_file:
        return rows
    with open(mapping_file) as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) != 2:
                continue
            rows.append((parts[0].strip(), parts[1].strip()))
    return rows


def resolve_base_dir(tex_path):
    root, mapping_file = find_report_root_mapping(tex_path)
    mapping = load_mapping(mapping_file)
    rel = os.path.relpath(os.path.abspath(tex_path), root)
    rel = rel.replace(os.sep, "/")
    best = None
    for pattern, base_dir in mapping:
        if fnmatch.fnmatch(rel, pattern):
            if best is None or len(pattern) > len(best[0]):
                best = (pattern, base_dir)
    if best is None:
        return os.path.dirname(os.path.abspath(tex_path))
    base = best[1]
    if not os.path.isabs(base):
        base = os.path.join(root, base)
    return os.path.normpath(base)


def resolve_override_base(tex_path, default_base, value):
    for candidate in (
        os.path.join(default_base, value),
        os.path.join(os.path.dirname(os.path.abspath(tex_path)), value),
        value,
    ):
        if os.path.isdir(candidate):
            return os.path.normpath(candidate)
    return os.path.normpath(os.path.join(default_base, value))


def resolve_path(base_dir, path):
    m = resolve_paths(base_dir, path)
    return m[0] if m else None


def resolve_paths(base_dir, path):
    """All candidate files: the exact path, else every same-named file under base_dir
    (a bare name can match an old and a rerun copy; a number passes if any copy holds it)."""
    cand = os.path.join(base_dir, path)
    if os.path.isfile(cand):
        return [cand]
    # bare filename or an unmatched sub-path: search by basename under base_dir
    name = os.path.basename(path)
    if not os.path.isdir(base_dir):
        return None
    matches = []
    for dirpath, dirnames, filenames in os.walk(base_dir):
        depth = dirpath[len(base_dir):].count(os.sep)
        if depth >= 6:
            dirnames[:] = []
            continue
        if name in filenames:
            matches.append(os.path.join(dirpath, name))
    return matches


_file_cache = {}


def numbers_in_file(path):
    if path in _file_cache:
        return _file_cache[path]
    nums = set()
    try:
        ext = os.path.splitext(path)[1].lower()
        with open(path, errors="replace") as f:
            text = f.read()
        if ext == ".json":
            try:
                data = json.loads(text)
                _collect_json_numbers(data, nums)
            except Exception:
                pass
        for m in NUM_RE.finditer(text):
            tok = m.group(0)
            v = parse_number(tok)
            if v is not None:
                nums.add(round(v, 10))
    except OSError:
        nums = None
    _file_cache[path] = nums
    return nums


def _collect_json_numbers(data, out):
    if isinstance(data, (int, float)) and not isinstance(data, bool):
        out.add(round(float(data), 10))
    elif isinstance(data, dict):
        for v in data.values():
            _collect_json_numbers(v, out)
    elif isinstance(data, list):
        for v in data:
            _collect_json_numbers(v, out)


def parse_number(tok):
    s = tok.replace(",", "")
    try:
        return float(s)
    except ValueError:
        return None


def decimals_shown(tok):
    if "." in tok:
        return len(tok.split(".", 1)[1])
    return 0


def matches_source(tok, value, source_nums):
    """True if the number token (as written) can be found in source_nums,
    tolerating rounding to the shown digits and percent-vs-fraction forms."""
    if not source_nums:
        return False
    nd = decimals_shown(tok)
    tol = max(0.5 * 10 ** (-nd), 1e-9)
    candidates = {value, value / 100.0, value * 100.0}
    for c in candidates:
        for s in source_nums:
            if abs(s - c) <= tol or abs(s - c) <= abs(c) * 1e-6:
                return True
    return False


def is_ignored(tok, pre_context):
    if YEAR_RE.match(tok):
        return True
    if REF_BEFORE_RE.search(pre_context):
        return True
    return False


def is_derived(pre_context):
    """A number after 'derived:' earlier in the same comment segment, right
    after 'job'/'jobs', or on the right-hand side of '=' (an arithmetic
    result, not a value read off the source file)."""
    if DERIVED_MARKER_RE.search(pre_context):
        return True
    if JOB_BEFORE_RE.search(pre_context):
        return True
    if EQUALS_BEFORE_RE.search(pre_context):
        return True
    return False


def extract_numbers_with_context(text):
    out = []
    for m in NUM_RE.finditer(text):
        tok = m.group(0)
        pre = text[max(0, m.start() - 40):m.start()]
        out.append((tok, pre, m.start()))
    return out


def strip_latex_refs(text):
    return re.sub(r"\\(ref|label)\{[^}]*\}", "", text)


def process_file(path, rows):
    base_dir = resolve_base_dir(path)
    base_override = None
    with open(path, errors="replace") as f:
        lines = f.readlines()

    # group lines into paragraphs: runs of non-blank lines
    paragraphs = []
    cur = []
    for i, raw in enumerate(lines, start=1):
        line = raw.rstrip("\n")
        if line.strip() == "":
            if cur:
                paragraphs.append(cur)
                cur = []
            continue
        cur.append((i, line))
    if cur:
        paragraphs.append(cur)

    for para in paragraphs:
        sentence_lines = []
        comment_nums = set()
        resolved_sources = []  # list of file paths that resolved in this paragraph

        for lineno, line in para:
            m = COMMENT_RE.search(line) if line.lstrip().startswith("%") else None
            if m is None:
                sentence_lines.append((lineno, line))
                continue
            comment_text = m.group(1).strip()
            dm = BASE_DIRECTIVE_RE.match(comment_text)
            if dm:
                base_override = resolve_override_base(path, base_dir, dm.group(1))
                continue
            effective_base = base_override or base_dir
            for seg in split_top_level(comment_text, ";"):
                pm = PATH_SEG_RE.match(seg)
                if pm:
                    rel_path, rest = pm.group(1), pm.group(2)
                else:
                    rel_path, rest = None, seg
                src_path = None
                src_nums = None
                if rel_path:
                    cands = resolve_paths(effective_base, rel_path)
                    if cands:
                        src_path = cands[0]
                        resolved_sources.extend(cands)
                        src_nums = set()
                        for c in cands:
                            src_nums |= set(numbers_in_file(c))
                for tok, pre, _ in extract_numbers_with_context(rest):
                    v = parse_number(tok)
                    if v is None or is_ignored(tok, pre):
                        continue
                    comment_nums.add(v)
                    if rel_path is None:
                        continue  # a bare number with no path in its segment: nothing to check it against
                    if is_derived(pre):
                        status = "ok_derived"
                    elif src_path is None:
                        status = "warn_source_unresolved"
                    elif matches_source(tok, v, src_nums):
                        status = "ok"
                    else:
                        status = "fail_not_in_source"
                    rows.append((lineno, tok, rel_path, status))

        # now check every number in the paragraph's sentence text against
        # the union of this paragraph's comment numbers and its resolved files
        for lineno, line in sentence_lines:
            text = strip_latex_refs(line)
            for tok, pre, _ in extract_numbers_with_context(text):
                v = parse_number(tok)
                if v is None or is_ignored(tok, pre):
                    continue
                if is_derived(pre):
                    rows.append((lineno, tok, "", "ok_derived"))
                    continue
                ok = v in comment_nums or any(
                    matches_source(tok, v, {c}) for c in comment_nums
                )
                if not ok:
                    for src in resolved_sources:
                        if matches_source(tok, v, numbers_in_file(src)):
                            ok = True
                            break
                status = "ok" if ok else "warn_uncommented"
                rows.append((lineno, tok, ";".join(resolved_sources) if ok and resolved_sources else "", status))


def changed_lines(path, upstream):
    """Line numbers (in the current file) touched by the diff against
    `upstream`, from the +a,b hunk ranges of `git diff -U0 upstream -- path`.
    Returns None if git fails (e.g. no such ref, not a repo) -- caller then
    treats every line as changed."""
    try:
        d = os.path.dirname(os.path.abspath(path)) or "."
        r = subprocess.run(
            ["git", "-C", d, "diff", "-U0", upstream, "--", os.path.basename(path)],
            capture_output=True, text=True, timeout=15,
        )
        if r.returncode != 0:
            return None
        lines = set()
        for m in re.finditer(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@", r.stdout, re.MULTILINE):
            start = int(m.group(1))
            count = int(m.group(2)) if m.group(2) is not None else 1
            if count == 0:
                continue
            lines.update(range(start, start + count))
        return lines
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--strict", action="store_true", help="also fail on warn_* rows")
    ap.add_argument("--changed-only", metavar="UPSTREAM", default=None,
                     help="only fail_* rows on lines changed since UPSTREAM (e.g. origin/main) "
                          "count toward the exit code; other fail_* rows print as warnings instead")
    args = ap.parse_args()

    rows = []
    per_file_rows = {}
    for path in args.files:
        file_rows = []
        process_file(path, file_rows)
        per_file_rows[path] = file_rows
        rows.extend(file_rows)

    rows.sort(key=lambda r: r[0])
    print("line\tnumber\tsource\tstatus")
    for line, number, source, status in rows:
        print(f"{line}\t{number}\t{source}\t{status}")

    counts = {}
    for *_junk, status in rows:
        counts[status] = counts.get(status, 0) + 1
    warn_total = sum(counts.get(s, 0) for s in WARN_STATUSES)

    downgraded = 0
    gating_fail_total = 0
    if args.changed_only:
        for path, file_rows in per_file_rows.items():
            changed = changed_lines(path, args.changed_only)
            for line, _number, _source, status in file_rows:
                if status in FAIL_STATUSES:
                    if changed is None or line in changed:
                        gating_fail_total += 1
                    else:
                        downgraded += 1
    else:
        gating_fail_total = sum(counts.get(s, 0) for s in FAIL_STATUSES)

    if warn_total:
        parts = ", ".join(f"{counts.get(s, 0)} {s}" for s in WARN_STATUSES if counts.get(s, 0))
        print(f"texnums: {warn_total} warning(s): {parts}", file=sys.stderr)
    if downgraded:
        print(f"texnums: {downgraded} fail_not_in_source row(s) outside the diff vs "
              f"{args.changed_only}; printed as warnings, not gating", file=sys.stderr)

    failed = gating_fail_total > 0 or (args.strict and warn_total > 0)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
