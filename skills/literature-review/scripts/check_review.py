#!/usr/bin/env python3
"""Mechanical check of a literature review draft (markdown or LaTeX).

Flags, per paragraph:
  digits       numbers in running text (citation keys, \cite{} contents and years inside citations are ignored)
  author-led   sentences that open with an author or paper ("Smith et al.", "Smith & Lee (2019)",
               "Smith, Lee and Kim (2020)", "Tan 2025 (...)", "\\citet{...}")
Citations recognized: \cite{..}, [key2020x; key2021y], (Author 2019), (Author et al., 2019; Other, 2020).
Run on the outline and the draft only; the concept matrix and argument.md may hold numbers.
  em-dash      em or en dashes, or LaTeX '---'
  few-cites    paragraphs with fewer than two distinct citation keys
Usage: check_review.py FILE [--min-cites N]
"""
import re
import sys

CITE = re.compile(r"\\cite[tp]?\*?(\[[^\]]*\])*\{([^}]*)\}|\[([a-z][a-z0-9_-]*\d{4}[a-z0-9_-]*(?:\s*;\s*[a-z][a-z0-9_-]*\d{4}[a-z0-9_-]*)*)\]|\(([A-Z][^()]*?,?\s(?:19|20)\d{2}[a-z]?(?:;\s*[A-Z][^()]*?,?\s(?:19|20)\d{2}[a-z]?)*)\)|\(([a-z][a-z0-9_-]*\d{4}[a-z0-9_-]*)\)")
AUTHOR_LED = re.compile(r"^\s*(\\citet|\\citeauthor|[A-Z][a-zA-Z'-]+((, [A-Z][a-zA-Z'-]+)*,? (and|&) [A-Z][a-zA-Z'-]+| et al\.?)?\s*((19|20)\d{2}[a-z]?\s*)?[\(\[]|[A-Z][a-zA-Z'-]+ et al\.)")


def keys(par):
    out = set()
    for m in CITE.finditer(par):
        raw = m.group(2) or m.group(3) or m.group(4) or m.group(5) or ""
        out.update(k.strip() for k in re.split(r"[;,]", raw) if k.strip())
    return out


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(1)
    min_cites = 2
    if "--min-cites" in args:
        i = args.index("--min-cites")
        min_cites = int(args[i + 1])
        del args[i:i + 2]
    text = open(args[0], encoding="utf-8").read()
    text = re.sub(r"(?m)^%.*$", "", text)
    text = re.sub(r"(?m)^(#.*|\\(sub)*section\*?\{.*)$", "", text)
    pars = [p for p in re.split(r"\n\s*\n", text) if p.strip()]
    n_flags = 0
    for i, par in enumerate(pars, 1):
        if par.lstrip().startswith("|"):
            continue
        flags = []
        body = CITE.sub(" ", par)
        body = re.sub(r"(?m)^\s*(\d+[.)]|\(\d+\)|[-*])\s", " ", body)
        body = re.sub(r"\(\d+\)", " ", body)
        nums = re.findall(r"(?<![A-Za-z_\\])\d[\d.,%]*", body)
        if nums:
            flags.append(f"digits: {', '.join(nums[:8])}")
        sents = re.split(r"(?<=[.!?])\s+", par)
        led = [s[:60] for s in sents if AUTHOR_LED.match(s)]
        if led:
            flags.append("author-led: " + " | ".join(led))
        if re.search(r"\u2014|\u2013|---", par):
            flags.append("em-dash")
        k = keys(par)
        if len(k) < min_cites:
            flags.append(f"few-cites: {len(k)}")
        if flags:
            n_flags += len(flags)
            print(f"[paragraph {i}] {par.strip()[:70]!r}")
            for f in flags:
                print(f"    {f}")
    print(f"{len(pars)} paragraphs, {n_flags} flags")


if __name__ == "__main__":
    main()
