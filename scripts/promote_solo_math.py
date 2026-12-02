# -*- coding: utf-8 -*-
"""Promote blocks that consist solely of one inline-math expression to display math.

A paragraph whose entire content is "$...$" was surely a display equation in the original;
keeping it inline only shrinks fractions and integrals.

usage: python promote_solo_math.py [--dry]
"""
import glob, os, re, sys

sys.stdout.reconfigure(encoding='utf-8')
BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
ZH = os.path.join(ROOT, 'translated_zh')

SOLO = re.compile(r'^\$([^$\n]+)\$$')


def main():
    dry = '--dry' in sys.argv
    total = 0
    for p in sorted(glob.glob(os.path.join(ZH, '*_zh.md'))):
        t = open(p, encoding='utf-8').read()
        blocks = [b.strip() for b in re.split(r'\n\s*\n', t) if b.strip()]
        out, n = [], 0
        for b in blocks:
            m = SOLO.match(b)
            if m and ('\\frac' in b or '\\int' in b or '\\sum' in b or '\\sqrt' in b or len(b) > 60):
                out.append('$$\n' + m.group(1) + '\n$$')
                n += 1
            else:
                out.append(b)
        if n:
            if not dry:
                open(p, 'w', encoding='utf-8', newline='\n').write('\n\n'.join(out) + '\n')
            print(os.path.basename(p)[:-6], n)
            total += n
    print('total', total, '(dry)' if dry else '')


if __name__ == '__main__':
    main()
