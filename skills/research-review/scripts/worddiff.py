#!/usr/bin/env python3
"""Word-level diff of two LaTeX files, ignoring generated table blocks.
Usage: python3 worddiff.py old.tex new.tex"""
import difflib, re, sys
def load(p):
    t = open(p).read()
    t = re.sub(r'% BEGIN table (\S+).*?% END table \1', '', t, flags=re.S)
    return t.split()
a, b = load(sys.argv[1]), load(sys.argv[2])
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if op != 'equal':
        print('---', ' '.join(a[max(0, i1-6):i1]), '[[-', ' '.join(a[i1:i2]), '-]] [[+', ' '.join(b[j1:j2]), '+]]', ' '.join(a[i2:i2+4]))
