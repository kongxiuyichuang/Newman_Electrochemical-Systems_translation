# -*- coding: utf-8 -*-
"""List any remaining split-looking macros / stray " d " inside math, to verify the repair."""
import glob, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
ZH = os.path.join(ROOT, 'translated_zh')
pat = re.compile(r'\\[A-Za-z]+ d [A-Za-z]+')
n = 0
for p in sorted(glob.glob(os.path.join(ZH, '*_zh.md'))):
    t = open(p, encoding='utf-8').read()
    for m in pat.finditer(t):
        print(os.path.basename(p), m.group(0))
        n += 1
print('remaining', n)
