# -*- coding: utf-8 -*-
"""Print the block that contains a given phrase (used to locate the audit items)."""
import os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)


def show(ch, phrase, width=600):
    t = open(os.path.join(ROOT, 'translated_zh', f'{ch}_zh.md'), encoding='utf-8').read()
    i = t.find(phrase)
    if i < 0:
        print(ch, 'NOT FOUND:', phrase)
        return
    print('=' * 14, ch, phrase)
    print(t[max(0, i - width // 2):i + width])
    print()


if __name__ == '__main__':
    for arg in sys.argv[1:]:
        ch, phrase = arg.split('::', 1)
        show(ch, phrase)
