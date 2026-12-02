# -*- coding: utf-8 -*-
"""Find display blocks whose closing delimiter was mangled ('$$' became ')' or '$').

usage: python scan_bad_closers.py [--fix]
"""
import glob, os, re, sys

sys.stdout.reconfigure(encoding='utf-8')
BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
ZH = os.path.join(ROOT, 'translated_zh')

PAT = re.compile(r'\$\$\n(?P<body>.*?)\n(?P<closer>\)|\$)\n', re.S)


def main():
    fix = '--fix' in sys.argv
    total = 0
    for p in sorted(glob.glob(os.path.join(ZH, '*_zh.md'))):
        t = open(p, encoding='utf-8').read()
        hits = []
        for m in PAT.finditer(t):
            body = m.group('body')
            if '\\tag{' in body or '=' in body:
                hits.append(m)
        if not hits:
            continue
        print(os.path.basename(p), len(hits))
        for m in hits[:4]:
            print('   ', repr(m.group('body')[-60:]), '->', repr(m.group('closer')))
        total += len(hits)
        if fix:
            t = PAT.sub(lambda m: '$$\n' + m.group('body') + '\n$$\n', t)
            open(p, 'w', encoding='utf-8', newline='\n').write(t)
    print('total', total, 'fixed' if fix else 'dry')


if __name__ == '__main__':
    main()
