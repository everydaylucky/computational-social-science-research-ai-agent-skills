"""Mechanical audit for writing-style Part B, Layers 5 and 6.

Usage: python3 audit_text.py FILE [--tex] [--claims CLAIMS_FILE]
Prints flagged sentences grouped by check: connectives, hedges, long sentences, fragments, colons and dashes,
causal verbs, generalization words, "no effect"/null wording, term candidates (capitalized or quoted concept
nouns used once), self-reference variants, and statistics printed more than once.
It only flags; a person or agent judges each one.
For LaTeX (--tex or .tex suffix): tables, figures, comments, and math are removed and \\cite/\\ref become [c]/[r].

--claims CLAIMS_FILE: an optional file with one claim-type row per line (as in analysis_rules.md's
"claim type" column: causal / associational / descriptive). When given, every sentence flagged for a
causal verb is printed with a reminder to check it against that file's rows; the script does not match
sentences to rows automatically.
"""
import re
import sys
from collections import Counter

CONNECTIVES = r"\b(because|since|so that|so|therefore|thus|hence|which shows|which means|as a result)\b"
HEDGES = r"\b(may|might|appears?|appear to|almost|probably|possibly|cannot tell|can not tell|not an effect|in case|consistent with|in line with|suggests? that|it is possible|to some extent|arguably)\b"
CAUSAL_VERBS = r"\b(increases?|increased|decreases?|decreased|reduces?|reduced|causes?|caused|leads? to|led to|results? in|resulted in|drives?|drove|boosts?|boosted|raises?|raised|lowers?|lowered|the effect of)\b"
GENERALIZATION_WORDS = r"\b(editors|newcomers|users|contributors|volunteers|readers|people|members)\b"
GENERALIZATION_SAFE = r"\b(sample|studied|in our data|in this data|in the data)\b"
NULL_WORDING = r"\b(no effect|null result|not significant|no (?:significant )?difference)\b"
SELF_REFERENCE = r"\b(this study|this paper|this work|this research|the present study|the current study|our study)\b"
# A statistic is a number with a decimal point, a percent sign, or a value of 10 or more.
# Small whole numbers (step numbers 1, 2, 3) are left out as noise.
STATISTIC = r"(?<![\w.])\d+(?:\.\d+)?%?"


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


def is_statistic(x):
    return "." in x or x.endswith("%") or float(x.rstrip("%")) >= 10


def generalization_flag(x):
    if not re.search(GENERALIZATION_WORDS, x, re.I):
        return False
    return not re.search(GENERALIZATION_SAFE, x, re.I)


def main():
    path = sys.argv[1]
    claims_path = None
    if "--claims" in sys.argv:
        claims_path = sys.argv[sys.argv.index("--claims") + 1]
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
        "causal verb (check the comparison's claim type)": lambda x: re.search(CAUSAL_VERBS, x, re.I),
        "generalization word with no sample qualifier": generalization_flag,
        "no-effect or null wording (check the interval, not just the word)": lambda x: re.search(NULL_WORDING, x, re.I),
    }
    for name, f in checks.items():
        hits = [x for x in S if f(x)]
        print(f"\n## {name}: {len(hits)}")
        for x in hits:
            line = "- " + x[:300]
            if claims_path and "causal verb" in name:
                line += f"  [check against claim type in {claims_path}]"
            print(line)
    words = Counter(w.lower() for w in re.findall(r"\b[a-zA-Z][a-zA-Z\-']{5,}\b", raw))
    rare = sorted(w for w, c in words.items() if c == 1)
    print(f"\n## words used once (check for undefined terms or synonym switches): {len(rare)}")
    print(", ".join(rare[:300]))

    self_ref = Counter()
    for m in re.finditer(SELF_REFERENCE, raw, re.I):
        self_ref[m.group(0).lower()] += 1
    print(f"\n## self-reference variants (check for a single consistent term): {sum(self_ref.values())}")
    for term, count in sorted(self_ref.items(), key=lambda kv: -kv[1]):
        print(f"- {term}: {count}")

    stats = Counter(x for x in re.findall(STATISTIC, raw) if is_statistic(x))
    repeated = {k: v for k, v in stats.items() if v > 1}
    print(f"\n## statistics printed more than once (check precision and that they name the same quantity): {len(repeated)}")
    for stat, count in sorted(repeated.items(), key=lambda kv: -kv[1])[:100]:
        print(f"- {stat}: {count}")


if __name__ == "__main__":
    main()
