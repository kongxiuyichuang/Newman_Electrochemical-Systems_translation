# -*- coding: utf-8 -*-
"""Find figure/table captions that still contain raw LaTeX (backslash commands)."""
import glob, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
n = 0
for p in sorted(glob.glob(os.path.join(ROOT, 'translated_zh', '*_zh.md'))):
    for line in open(p, encoding='utf-8'):
        if line.startswith('![') and '\\' in line:
            print(os.path.basename(p)[:-6], '|', line.strip()[:180])
            n += 1
print('total', n)
