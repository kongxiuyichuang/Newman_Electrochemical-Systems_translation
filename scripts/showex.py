# -*- coding: utf-8 -*-
"""Print the exercise blocks for given problem numbers (e.g. ch12 12.2).

usage: python showex.py ch12 12.2 12.10
"""
import os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)


def main():
    ch = sys.argv[1]
    nums = sys.argv[2:]
    t = open(os.path.join(ROOT, 'translated_zh', f'{ch}_zh.md'), encoding='utf-8').read()
    blocks = [b.strip() for b in re.split(r'\n\s*\n', t) if b.strip()]
    start = next(i for i, b in enumerate(blocks) if b.startswith('## 习题'))
    for n in nums:
        for i in range(start, len(blocks)):
            if blocks[i].startswith(n + ' '):
                print('=' * 16, n, 'block', i)
                print(blocks[i][:900])
                print()
                break
        else:
            print('NOT FOUND', n)


if __name__ == '__main__':
    main()
