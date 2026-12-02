# -*- coding: utf-8 -*-
"""Scan chapters for LaTeX constructs that stage4 converts poorly."""
import glob, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
PATS = {
    'left/right': r'\\left|\\right',
    'begin{': r'\\begin\{',
    'overbrace': r'\\overbrace',
    'substack': r'\\substack',
    'dfrac': r'\\dfrac',
    'tfrac': r'\\tfrac',
    'sqrt[': r'\\sqrt\[',
    'text-backslash': r'\\text\{[^}]*\\',
    '96,': r'96,\$',
}
for p in sorted(glob.glob(os.path.join(ROOT, 'translated_zh', '*_zh.md'))):
    t = open(p, encoding='utf-8').read()
    c = {k: len(re.findall(v, t)) for k, v in PATS.items() if re.search(v, t)}
    if c:
        print(os.path.basename(p)[:-6], c)
