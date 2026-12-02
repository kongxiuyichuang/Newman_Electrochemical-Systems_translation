# -*- coding: utf-8 -*-
"""Dry-run validator for fixes/<ch>.json -- performs exactly the checks align_tool.apply()
does, without writing anything.

usage:  python check_fixes.py <ch> [fixes.json]
prints: OK <n>  REJECTED <k> -> idx / reason
"""
import sys, os, json, re
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
sys.path.insert(0, BASE)
import align_tool as A


def main():
    ch = sys.argv[1]
    fp = sys.argv[2] if len(sys.argv) > 2 else os.path.join(BASE, 'fixes', f'{ch}.json')
    en, zh = A.load(ch)
    e_of = {b: a for a, b in A.align_pairs(en, zh)}
    fixes = json.load(open(fp, encoding='utf-8'))
    ok, rej = 0, []
    for k, new in fixes.items():
        new = new.strip()
        if k.startswith('+'):
            if '$$' in new or re.search(r'EQT', new, re.I) or '\n\n' in new:
                rej.append((k, 'insert contains $$ / EQTOKEN / blank line'))
            else:
                ok += 1
            continue
        force = k.startswith('!')
        j = int(k.lstrip('!'))
        if j >= len(zh):
            rej.append((k, f'index out of range (len={len(zh)})'))
            continue
        old = zh[j]
        ref_inline = A.inline(en[e_of[j]]) if j in e_of else A.inline(old)
        reason = None
        if A.is_fixed(old):
            reason = 'protected block (figure/table/display math)'
        elif '$$' in new or re.search(r'EQT', new, re.I) or '\n\n' in new:
            reason = 'contains $$ / EQTOKEN / blank line'
        elif (not force) and not old.startswith('#') and A.inline(new) != ref_inline and A.inline(new) != A.inline(old):
            miss = list((Counter(ref_inline) - Counter(A.inline(new))).elements())
            extra = list((Counter(A.inline(new)) - Counter(ref_inline)).elements())
            reason = f'inline math mismatch missing={miss[:6]} extra={extra[:6]}'
        elif old.startswith('#') and not new.startswith('#'):
            reason = 'heading level lost'
        if reason:
            rej.append((k, reason))
        else:
            ok += 1
    print(f'OK {ok}  REJECTED {len(rej)}')
    for k, r in rej:
        print(f'  [{k}] {r}')
    print('--- sample of current blocks ---')
    for k in list(fixes)[:3]:
        j = int(k.lstrip('!+'))
        if j < len(zh):
            print(f'#{j} KIND={"FIXED" if A.is_fixed(zh[j]) else "prose"} first40={zh[j][:40]!r}')


if __name__ == '__main__':
    main()
