"""Mechanical audit for natural-writing Part B, Layers 5 and 6.

Usage: python3 audit_text.py FILE [--tex]
Prints flagged sentences grouped by check: connectives, hedges, long sentences, fragments, colons and dashes,
term candidates (capitalized or quoted concept nouns used once). It only flags; a person or agent judges each one.
For LaTeX (--tex or .tex suffix): tables, figures, comments, and math are removed and \\cite/\\ref become [c]/[r].
"""
import re
import sys
from collections import Counter

CONNECTIVES = r"\b(because|since|so that|so|therefore|thus|hence|which shows|which means|as a result)\b"
HEDGES = r"\b(may|might|appears?|appear to|almost|probably|possibly|cannot tell|can not tell|not an effect|in case|consistent with|in line with|suggests? that|it is possible|to some extent|arguably)\b"


def clean_tex(s):
    s = re.sub(r"(?<!\\)%.*", "", s)
    s = re.sub(r"\\begin\{(table\*?|figure\*?|tabular|equation)\}.*?\\end\{\1\}", " ", s, flags=re.S)
    s = re.sub(r"\\(cite|citet|citep)\{[^}]*\}", "[c]", s)
    s = re.sub(r"\\(ref|label)\{[^}]*\}", "[r]", s)
    s = re.sub(r"\$[^$]*\$", "X", s)
    s = re.sub(r"\\(textit|textbf|emph|paragraph|section|subsection)\{([^}]*)\}", r"\2. ", s)
    s = re.sub(r"\\[a-zA-Z]+\*?", " ", s)
    return s.replace("~", " ").replace("{", "").replace("}", "")


def sentences(text):
    text = re.sub(r"\s+", " ", text)
    return [x.strip() for x in re.split(r"(?<=[.?!])\s+(?=[A-Z\[])", text) if len(x.split()) > 3]


def main():
    path = sys.argv[1]
    raw = open(path, encoding="utf-8").read()
    if path.endswith(".tex") or "--tex" in sys.argv:
        raw = clean_tex(raw)
    S = sentences(raw)
    checks = {
        "connective (keep only definition, design consequence, cited cause, deduction)": lambda x: re.search(CONNECTIVES, x, re.I),
        "hedge or defensive wording": lambda x: re.search(HEDGES, x, re.I),
        "long (>35 words)": lambda x: len(x.split()) > 35,
        "fragment (no verb-like word)": lambda x: not re.search(r"\b(is|are|was|were|be|been|has|have|had|do|does|did|can|could|would|will|shows?|found|made|got|asked|\w+ed|\w+s)\b", x),
        "colon in prose": lambda x: re.search(r"[a-z]\: [a-zA-Z]", x),
        "dash": lambda x: re.search(r"(—|–| -- )", x),
    }
    for name, f in checks.items():
        hits = [x for x in S if f(x)]
        print(f"\n## {name}: {len(hits)}")
        for x in hits:
            print("-", x[:300])
    words = Counter(w.lower() for w in re.findall(r"\b[a-zA-Z][a-zA-Z\-']{5,}\b", raw))
    rare = sorted(w for w, c in words.items() if c == 1)
    print(f"\n## words used once (check for undefined terms or synonym switches): {len(rare)}")
    print(", ".join(rare[:300]))


if __name__ == "__main__":
    main()
