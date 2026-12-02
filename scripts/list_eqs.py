# -*- coding: utf-8 -*-
"""List the tagged display equations of a chapter with their first characters (for a quick scan)."""
import os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
ch = sys.argv[1] if len(sys.argv) > 1 else 'ch4'
t = open(os.path.join(ROOT, 'translated_zh', f'{ch}_zh.md'), encoding='utf-8').read()
blocks = [b.strip() for b in re.split(r'\n\s*\n', t) if b.strip()]
n = 0
for b in blocks:
    if b.startswith('$$') and '\\tag{' in b:
        tag = re.search(r'\\tag\{([0-9.]+)\}', b).group(1)
        body = re.sub(r'\s+', ' ', b)[:120]
        print(tag, '|', body)
        n += 1
print('total', n)
