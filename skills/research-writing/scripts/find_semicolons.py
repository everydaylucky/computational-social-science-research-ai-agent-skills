#!/usr/bin/env python3
"""List semicolons in prose and captions of a LaTeX file (skips comments, math, generated table blocks).
Usage: python3 find_semicolons.py main.tex"""
import re, sys
inblk = False
for i, l in enumerate(open(sys.argv[1]).read().split('\n'), 1):
    if '% BEGIN table' in l: inblk = True
    if '% END table' in l: inblk = False; continue
    if inblk or l.strip().startswith('%'): continue
    s = re.sub(r'\$[^$]*\$', '', l)
    for m in re.finditer(';', s):
        print(i, '...' + s[max(0, m.start()-80):m.start()+60] + '...')
