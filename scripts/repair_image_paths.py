# -*- coding: utf-8 -*-
"""Repair image paths that were mangled by the caption LaTeX cleaner (it stripped underscores
such as Figure_6_1.png -> Figure61.png).  Match each broken name against the real files in
images/ by ignoring underscores."""
import glob, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZH = os.path.join(ROOT, 'proofread_20261106', 'translated_zh')
IMG = os.path.join(ROOT, 'images')

index = {}
for name in os.listdir(IMG):
    key = name.replace('_', '').lower()
    index.setdefault(key, []).append(name)

fixed_total = 0
for p in sorted(glob.glob(os.path.join(ZH, '*_zh.md'))):
    text = open(p, encoding='utf-8').read()
    out, n = [], 0
    for line in text.split('\n'):
        if line.startswith('![') and '](images/' in line:
            m = re.search(r'\]\(images/([^)]+)\)', line)
            if m:
                broken = m.group(1)
                if not os.path.exists(os.path.join(IMG, broken)):
                    cand = index.get(broken.replace('_', '').lower())
                    if cand and len(cand) == 1:
                        line = line.replace('images/' + broken, 'images/' + cand[0])
                        n += 1
                    else:
                        print('UNRESOLVED', os.path.basename(p), broken, cand)
        out.append(line)
    if n:
        open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
        print(os.path.basename(p)[:-6], n)
        fixed_total += n
print('paths repaired', fixed_total)
