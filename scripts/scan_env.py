# -*- coding: utf-8 -*-
"""Count LaTeX environments and \\left variants across chapters."""
import collections
import glob, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
env = collections.Counter()
left = collections.Counter()
for p in sorted(glob.glob(os.path.join(ROOT, 'translated_zh', '*_zh.md'))):
    t = open(p, encoding='utf-8').read()
    for m in re.finditer(r'\\begin\{([a-zA-Z*]+)\}', t):
        env[m.group(1)] += 1
    for m in re.finditer(r'\\left(\\[{}|.]|\\[a-z]+|[(\[<])', t):
        left[m.group(1)] += 1
print('env:', dict(env))
print('left:', dict(left))
