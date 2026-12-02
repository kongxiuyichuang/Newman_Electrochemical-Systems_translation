# -*- coding: utf-8 -*-
"""Print the full display block that contains a given tag."""
import os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
ch = sys.argv[1]
tags = sys.argv[2:]
t = open(os.path.join(ROOT, 'translated_zh', f'{ch}_zh.md'), encoding='utf-8').read()
blocks = [b.strip() for b in re.split(r'\n\s*\n', t) if b.strip()]
for tag in tags:
    for b in blocks:
        if '\\tag{' + tag + '}' in b:
            print('=' * 12, tag)
            print(b)
            print()
            break
    else:
        print('NOT FOUND', tag)
