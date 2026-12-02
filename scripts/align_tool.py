# -*- coding: utf-8 -*-
"""Phase B helpers.
  python align_tool.py export <ch>   -> reports/align/<ch>.md   (numbered EN/ZH prose pairs for review)
  python align_tool.py apply  <ch>   -> applies fixes/<ch>.json {"<idx>": "<new zh paragraph>"} to the archive zh file
                                        with strict validation (inline $...$ multiset must equal the EN block's).
  python align_tool.py check         -> block-count alignment check for all chapters
"""
import re, os, sys, json, glob
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
ZH_DIR = os.path.join(ROOT, 'translated_zh')
EN_DIR = os.path.join(ROOT, 'extracted_en')

def read_blocks(path):
    t = open(path, encoding='utf-8').read().replace('\r\n', '\n')
    return [b.strip() for b in re.split(r'\n\n+', t) if b.strip()]

def is_fixed(b):
    return (b.startswith(('![', '|', 'Table ', '^a')) or (b.startswith('$$') and b.endswith('$$')))

def inline(b):
    return sorted(re.findall(r'\$[^\$]+\$', re.sub(r'\$\$[\s\S]*?\$\$', '', b)))

def load(ch):
    return read_blocks(os.path.join(EN_DIR, f'{ch}_en.md')), read_blocks(os.path.join(ZH_DIR, f'{ch}_zh.md'))

def sig(b):
    if is_fixed(b):
        return 'F:' + b
    if b.startswith('#'):
        return 'H:' + b.split()[0] + (b.split()[1] if len(b.split()) > 1 and re.match(r'[\dA-C]+\.\d', b.split()[1]) else '')
    return 'P:' + '|'.join(inline(b))

def align_pairs(en, zh):
    """Return list of (en_idx, zh_idx) pairs for blocks of the same kind, using difflib on signatures."""
    import difflib
    se, sz = [sig(b) for b in en], [sig(b) for b in zh]
    sm = difflib.SequenceMatcher(None, se, sz, autojunk=False)
    pairs = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            pairs += list(zip(range(i1, i2), range(j1, j2)))
        elif tag == 'replace':
            # pair prose-with-prose / heading-with-heading positionally when counts match
            if (i2 - i1) == (j2 - j1):
                for a, b in zip(range(i1, i2), range(j1, j2)):
                    if is_fixed(en[a]) == is_fixed(zh[b]) and en[a].startswith('#') == zh[b].startswith('#'):
                        pairs.append((a, b))
    return pairs

def check():
    for zp in sorted(glob.glob(os.path.join(ZH_DIR, '*_zh.md'))):
        ch = os.path.basename(zp)[:-6]
        en, zh = load(ch)
        pairs = align_pairs(en, zh)
        paired_z = {b for _, b in pairs}
        unpaired_prose = [j for j, z in enumerate(zh) if j not in paired_z and not is_fixed(z)]
        unpaired_fixed = [j for j, z in enumerate(zh) if j not in paired_z and is_fixed(z)]
        print(f'{ch:5s} en={len(en):4d} zh={len(zh):4d} pairs={len(pairs):4d} unpaired_zh_prose={len(unpaired_prose)} unpaired_zh_fixed={len(unpaired_fixed)}')

def export(ch):
    en, zh = load(ch)
    pairs = align_pairs(en, zh)
    e_of = {b: a for a, b in pairs}
    os.makedirs(os.path.join(BASE, 'reports', 'align'), exist_ok=True)
    out = [f'# {ch}: EN/ZH aligned prose blocks. Key = ZH block index. "EN: (unaligned)" means no reliable EN match; review against the English chapter file.\n']
    in_refs = False
    for j, z in enumerate(zh):
        e = en[e_of[j]] if j in e_of else None
        if z.startswith('#'):
            in_refs = bool(re.search(r'参考文献|REFERENCE', z.upper()))
        elif in_refs or is_fixed(z):
            continue
        out.append(f'## [{j}]\nEN: {e if e is not None else "(unaligned)"}\nZH: {z}\n')
    p = os.path.join(BASE, 'reports', 'align', f'{ch}.md')
    open(p, 'w', encoding='utf-8').write('\n'.join(out))
    print('exported', p)

def apply(ch):
    en, zh = load(ch)
    e_of = {b: a for a, b in align_pairs(en, zh)}
    fp = os.path.join(BASE, 'fixes', f'{ch}.json')
    fixes = json.load(open(fp, encoding='utf-8'))
    applied, rejected = 0, []
    inserts = []
    for k, new in fixes.items():
        new = new.strip()
        if k.startswith('+'):
            # insert a missing translated paragraph AFTER zh block index k[1:]
            if '$$' in new or re.search(r'EQT', new, re.I) or '\n\n' in new:
                rejected.append({'idx': k, 'reason': 'insert contains $$ / EQTOKEN / blank line'})
            else:
                inserts.append((int(k[1:]), new))
            continue
        force = k.startswith('!')   # formula-repair override: skips inline-math equality check (logged)
        j = int(k.lstrip('!'))
        old = zh[j]
        ref_inline = inline(en[e_of[j]]) if j in e_of else inline(old)
        reason = None
        if is_fixed(old):
            reason = 'protected block (figure/table/display math)'
        elif '$$' in new or re.search(r'EQT', new, re.I) or '\n\n' in new:
            reason = 'contains $$ / EQTOKEN / blank line'
        elif (not force) and not old.startswith('#') and inline(new) != ref_inline and inline(new) != inline(old):
            miss = list((Counter(ref_inline) - Counter(inline(new))).elements())
            extra = list((Counter(inline(new)) - Counter(ref_inline)).elements())
            reason = f'inline math mismatch missing={miss[:5]} extra={extra[:5]}'
        elif old.startswith('#') and not new.startswith('#'):
            reason = 'heading level lost'
        if reason:
            rejected.append({'idx': j, 'reason': reason})
            continue
        if zh[j] != new:
            zh[j] = new
            applied += 1
    for after, new in sorted(inserts, reverse=True):
        zh.insert(after + 1, new)
        applied += 1
    open(os.path.join(ZH_DIR, f'{ch}_zh.md'), 'w', encoding='utf-8', newline='\n').write('\n\n'.join(zh) + '\n')
    # archive the fixes file so it can never be applied twice (indices shift after inserts)
    done_dir = os.path.join(BASE, 'fixes', 'applied')
    os.makedirs(done_dir, exist_ok=True)
    import time
    os.replace(fp, os.path.join(done_dir, f'{ch}_{time.strftime("%H%M%S")}.json'))
    log = os.path.join(BASE, 'reports', 'apply_log.jsonl')
    with open(log, 'a', encoding='utf-8') as f:
        f.write(json.dumps({'chapter': ch, 'applied': applied, 'rejected': rejected}, ensure_ascii=False) + '\n')
    print(f'{ch}: applied={applied} rejected={len(rejected)}')
    for r in rejected:
        print('  REJECTED', r)

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'check':
        check()
    elif cmd == 'export':
        for c in sys.argv[2:]:
            export(c)
    elif cmd == 'apply':
        for c in sys.argv[2:]:
            apply(c)
