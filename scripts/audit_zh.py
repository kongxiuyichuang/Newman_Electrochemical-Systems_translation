# -*- coding: utf-8 -*-
"""Automated audit of translated chapters: flags MT artifacts, wrong terminology,
untranslated English paragraphs, broken decimals, and formula-count mismatches vs English."""
import re, os, sys, json, glob
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
ZH_DIR = os.path.join(ROOT, 'translated_zh')
EN_DIR = os.path.join(ROOT, 'extracted_en')

# Suspicious MT phrases / wrong terminology (pattern -> note)
SUSPECT = [
    r'角色塑造', r'进化', r'演化', r'交流电流密度', r'限制电流', r'浓度谱', r'冰点凹陷', r'体溶液',
    r'体积浓度', r'活性系数', r'绝对活性', r'溶剂的活性', r'运输', r'二级参考状态', r'节省的', r'未分离',
    r'乙酸离子', r'莫尔', r'体积摩尔', r'富有属性', r'液体结', r'甘露', r'稀释溶液', r'浓缩电池', r'浓度单元',
    r'摩尔度', r'潜能', r'化学潜', r'电解池的能量效率', r'物种的摩尔系数', r'摩尔系数', r'量表', r'量级上',
    r'普通离子', r'挥发性', r'熵和熵', r'潜在的测量', r'逆摩尔', r'迁移率与', r'表观转移系数',
    r'转移系数', r'电荷转移系数', r'过势', r'浓度过势', r'动力学电阻', r'欧姆电位下降', r'电位降低到',
    r'EQT', r'EQTOKEN', r'\\text\{\s*\$', r'\d+\s*[。．]\s*\d+', r'图\s*\d+\s*中[。．]', r'方程\s*\d+\s*[。．]',
    r'秒\b', r'厘米', r'摩尔/千克', r'伏特', r'毫伏', r'安培', r'开尔文',
    r'几何形状的电池', r'主体溶液', r'散装', r'批量', r'大部分溶液', r'公式 \d', r'等式 \d',
]

def strip_math(t):
    t = re.sub(r'\$\$[\s\S]*?\$\$', ' ', t)
    t = re.sub(r'\$[^\$]+\$', ' ', t)
    t = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' ', t)
    return t

def blocks(t):
    return [b.strip() for b in re.split(r'\n\s*\n', t) if b.strip()]

def main():
    report = {}
    total = Counter()
    for zp in sorted(glob.glob(os.path.join(ZH_DIR, '*_zh.md'))):
        ch = os.path.basename(zp).replace('_zh.md', '')
        zh = open(zp, encoding='utf-8').read()
        en = open(os.path.join(EN_DIR, f'{ch}_en.md'), encoding='utf-8').read()
        r = {'suspect': defaultdict(int), 'english_paras': [], 'inline_mismatch': None,
             'block_mismatch': None, 'unpaired_dollar_paras': []}
        body = strip_math(zh)
        for p in SUSPECT:
            n = len(re.findall(p, body))
            if n:
                r['suspect'][p] = n
                total[p] += n
        # Untranslated prose paragraphs (mostly Latin letters, excluding refs/tables/figs/notation)
        in_refs = False
        for b in blocks(zh):
            if b.startswith('#'):
                in_refs = bool(re.search(r'参考文献|REFERENCES', b))
                continue
            if in_refs or b.startswith(('|', '![', 'Table ', '$$', '^a')):
                continue
            plain = strip_math(b)
            letters = len(re.findall(r'[A-Za-z]', plain))
            cjk = len(re.findall(r'[\u4e00-\u9fff]', plain))
            if letters > 40 and cjk < letters * 0.15:
                r['english_paras'].append(b[:160])
            # unpaired $
            no_block = re.sub(r'\$\$[\s\S]*?\$\$', '', b)
            if no_block.count('$') % 2:
                r['unpaired_dollar_paras'].append(b[:160])
        zi = sorted(re.findall(r'\$[^\$]+\$', re.sub(r'\$\$[\s\S]*?\$\$', '', zh)))
        ei = sorted(re.findall(r'\$[^\$]+\$', re.sub(r'\$\$[\s\S]*?\$\$', '', en)))
        if zi != ei:
            r['inline_mismatch'] = {'en': len(ei), 'zh': len(zi),
                                    'missing_in_zh': list((Counter(ei) - Counter(zi)).elements())[:15],
                                    'extra_in_zh': list((Counter(zi) - Counter(ei)).elements())[:15]}
        zb = re.findall(r'\$\$[\s\S]*?\$\$', zh)
        eb = re.findall(r'\$\$[\s\S]*?\$\$', en)
        if zb != eb:
            r['block_mismatch'] = {'en': len(eb), 'zh': len(zb)}
        r['suspect'] = dict(r['suspect'])
        report[ch] = r
    out = os.path.join(BASE, 'reports', sys.argv[1] if len(sys.argv) > 1 else 'audit_before.json')
    json.dump({'total_suspect': dict(total.most_common()), 'chapters': report},
              open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('TOTAL suspect hits:')
    for k, v in total.most_common():
        print(f'  {v:5d}  {k}')
    for ch, r in report.items():
        flags = []
        if r['english_paras']: flags.append(f"EN-paras={len(r['english_paras'])}")
        if r['unpaired_dollar_paras']: flags.append(f"unpaired$={len(r['unpaired_dollar_paras'])}")
        if r['inline_mismatch']: flags.append(f"inline {r['inline_mismatch']['en']}vs{r['inline_mismatch']['zh']}")
        if r['block_mismatch']: flags.append(f"block {r['block_mismatch']}")
        if flags: print(ch, ' | '.join(flags))
    print('Saved', out)

if __name__ == '__main__':
    main()
