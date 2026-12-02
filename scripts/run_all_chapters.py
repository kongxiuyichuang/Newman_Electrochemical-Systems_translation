import os
import re
import sys
import json
import time
import unicodedata
import pymupdf
import typst

sys.stdout.reconfigure(encoding='utf-8')

from stage1_extract import MATH_UNICODE_MAP, join_latex_tokens
from stage3_translate_validate import (
    SECTION_TITLE_MAP,
    apply_post_glossary,
    mask_paragraph_tokens,
    restore_paragraph_tokens_exact,
    translate_raw_string,
    split_into_logical_chunks,
    validate_chunk_qa,
)
from stage4_compile_pdf import (
    latex_to_typst_math,
    escape_typst_prose,
    convert_md_table_to_typst,
    post_polish_academic_zh,
    markdown_to_typst,
)

PDF_PATH = 'Electrochemical Systems (John Newman, Nitash P. Balsara).pdf'
doc = pymupdf.open(PDF_PATH)

os.makedirs('images', exist_ok=True)
os.makedirs('extracted_en', exist_ok=True)
os.makedirs('translated_zh', exist_ok=True)
os.makedirs('chapters_pdf', exist_ok=True)

# Complete list of all Chapters (1-24) and Appendices (A-C)
CHAPTERS_META = [
    ("ch1",  "ch01", "1",  "Introduction", "绪论", 25, 48),
    ("ch2",  "ch02", "2",  "Thermodynamics in Terms of Electrochemical Potentials", "基于电化学势的热力学", 49, 94),
    ("ch3",  "ch03", "3",  "The Electric Potential", "电势", 95, 104),
    ("ch4",  "ch04", "4",  "Activity Coefficients", "活度系数", 105, 129),
    ("ch5",  "ch05", "5",  "Reference Electrodes", "参比电极", 131, 144),
    ("ch6",  "ch06", "6",  "Potentials of Cells with Junctions", "含液接电池的电位", 145, 165),
    ("ch7",  "ch07", "7",  "Structure of the Electric Double Layer", "双电层结构", 167, 189),
    ("ch8",  "ch08", "8",  "Electrode Kinetics", "电极动力学", 191, 225),
    ("ch9",  "ch09", "9",  "Electrokinetic Phenomena", "电动现象", 227, 243),
    ("ch10", "ch10", "10", "Electrocapillary Phenomena", "电毛细现象", 245, 252),
    ("ch11", "ch11", "11", "Infinitely Dilute Solutions", "无限稀释溶液", 253, 271),
    ("ch12", "ch12", "12", "Concentrated Solutions", "浓溶液", 273, 290),
    ("ch13", "ch13", "13", "Thermal Effects", "热效应", 291, 305),
    ("ch14", "ch14", "14", "Transport Properties", "输运性质", 307, 324),
    ("ch15", "ch15", "15", "Fluid Mechanics", "流体力学", 325, 349),
    ("ch16", "ch16", "16", "Fundamental Equations", "基本方程", 351, 353),
    ("ch17", "ch17", "17", "Convective-Transport Problems", "对流输运问题", 355, 387),
    ("ch18", "ch18", "18", "Applications of Potential Theory", "位势理论的应用", 389, 422),
    ("ch19", "ch19", "19", "Effect of Migration on Limiting Currents", "电迁移对极限电流的影响", 423, 450),
    ("ch20", "ch20", "20", "Concentration Overpotential", "浓差过电位", 451, 457),
    ("ch21", "ch21", "21", "Currents Below the Limiting Current", "低于极限电流下的电流分布", 459, 472),
    ("ch22", "ch22", "22", "Porous Electrodes", "多孔电极", 473, 512),
    ("ch23", "ch23", "23", "Semiconductor Electrodes", "半导体电极", 513, 540),
    ("ch24", "ch24", "24", "Impedance", "电化学阻抗", 541, 557),
    ("appA", "appA", "A",  "Partial Molar Volumes", "偏摩尔体积", 559, 560),
    ("appB", "appB", "B",  "Vectors and Tensors", "矢量与张量", 561, 565),
    ("appC", "appC", "C",  "Numerical Solution of Coupled, Ordinary Differential Equations", "耦合常微分方程组的数值解法", 567, 589),
]

# Exact table zones for Chapters 4-24 & Appendix B
TABLE_ZONES_BY_PAGE = {
    110: [("Table 4.1", 566.0, 580.4, 597.9, 648.8, 650.0)],
    115: [("Table 4.2", 61.0,  78.6,  96.0,  238.6, 274.0),
          ("Table 4.3", 276.0, 293.6, 307.9, 468.5, 500.0)],
    118: [("Table 4.4", 66.0,  91.6,  109.1, 181.9, 183.0)],
    149: [("Table 6.1", 122.0, 139.7, 188.5, 644.9, 663.0)],
    150: [("Table 6.1 (Continued)", 64.0, 92.4, 141.2, 391.3, 455.0),
          ("Table 6.2", 462.0, 479.5, 497.3, 570.1, 572.0)],
    178: [("Table 7.1", 66.0,  91.8,  106.0, 353.1, 417.5)],
    214: [("Table 8.1", 66.0,  93.3,  110.8, 172.6, 174.0)],
    233: [("Table 9.1", 325.0, 350.6, 364.8, 452.2, 454.0)],
    263: [("Table 11.1", 66.0, 91.4,  115.7, 320.4, 322.0)],
    281: [("Table 12.1", 66.0, 80.4,  97.9,  239.2, 241.0)],
    320: [("Table 14.1", 65.0, 80.4,  97.9,  170.7, 178.0)],
    362: [("Table 17.1", 66.0, 91.4,  108.9, 225.5, 227.0)],
    374: [("Table 17.2", 530.0, 566.7, 580.9, 636.2, 650.0)],
    407: [("Table 18.1", 66.0, 80.4,  97.9,  170.7, 172.0)],
    414: [("Table 18.2", 66.0, 80.4,  112.0, 473.5, 497.0)],
    455: [("Table 20.1", 66.0, 91.4,  132.7, 227.4, 267.0),
          ("Table 20.2", 291.0, 327.1, 368.4, 452.2, 469.5)],
    506: [("Table 22.1", 66.0, 91.4,  108.9, 212.0, 273.0)],
    563: [("Table B.1", 67.0,  82.0,  100.0, 558.6, 560.0)],
    564: [("Table B.1 (Continued)", 66.0, 80.4, 98.0, 599.8, 601.0)],
}

EXTRA_UNICODE_MAP = {
    '⟨': r'\langle ', '⟩': r'\rangle ', '〈': r'\langle ', '〉': r'\rangle ',
    '∇': r'\nabla', '𝜕': r'\partial', '∞': r'\infty', '≈': r'\approx',
    '≠': r'\neq', '≤': r'\leq', '≥': r'\geq', '≪': r'\ll', '≫': r'\gg',
    '±': r'\pm', '∓': r'\mp', '×': r'\times', '⋅': r'\cdot', '∙': r'\cdot',
    '∝': r'\propto', '≡': r'\equiv', '≃': r'\simeq', '∼': r'\sim',
    '→': r'\rightarrow', '←': r'\leftarrow', '⇌': r'\rightleftharpoons',
    '⇄': r'\rightleftharpoons', '⇒': r'\Rightarrow', '⇔': r'\Leftrightarrow',
    '∘': r'^\circ', '°': r'^\circ', '′': r"'", 'ʹ': r"'", '″': r"''",
    '−': '-', '–': '-', '—': '-', '∕': '/', '∣': '|', '∗': '*',
    '𝒟': r'\mathcal{D}', 'ℱ': r'\mathcal{F}', 'ℛ': r'\mathcal{R}',
    'ℑ': r'\mathrm{Im}', 'ℜ': r'\mathrm{Re}', 'ℓ': r'\ell', 'ℏ': r'\hbar',
    '˜': r'\tilde', 'ˆ': r'\hat', 'ˉ': r'\bar', '⃗': r'\vec',
}

def map_char_smart(ch):
    if ch in MATH_UNICODE_MAP:
        return MATH_UNICODE_MAP[ch]
    if ch in EXTRA_UNICODE_MAP:
        return EXTRA_UNICODE_MAP[ch]
    cp = ord(ch)
    if 0x1D400 <= cp <= 0x1D7FF:
        norm = unicodedata.normalize('NFKD', ch)
        if norm in MATH_UNICODE_MAP:
            return MATH_UNICODE_MAP[norm]
        if norm in EXTRA_UNICODE_MAP:
            return EXTRA_UNICODE_MAP[norm]
        # Bold Latin capitals/small (0x1D400..0x1D433 or 0x1D468..0x1D49B)
        if (0x1D400 <= cp <= 0x1D433 or 0x1D468 <= cp <= 0x1D49B) and norm.isalpha():
            return rf'\mathbf{{{norm}}}'
        return norm
    return ch

TALL_BRACKET_MAP = {
    '⎡': '[', '⎢': '[', '⎣': '[',
    '⎤': ']', '⎥': ']', '⎦': ']',
    '⎛': '(', '⎜': '(', '⎝': '(',
    '⎞': ')', '⎟': ')', '⎠': ')',
    '⎧': '{', '⎨': '{', '⎩': '{',
    '⎫': '}', '⎬': '}', '⎭': '}',
}

def preprocess_math_chars_and_hlines(chars_list, hlines_list):
    """
    1. Merge stacked vertical bracket extension pieces (⎡⎢⎣, ⎛⎜⎝, etc.) into a single bracket at their vertical midpoint.
    2. Match each radical sign '√' with its horizontal vinculum bar in hlines_list:
       - Remove the vinculum bar from hlines_list so it is never mistaken for a fraction bar.
       - Shift '√' y0 down by +9.3pt so it sits on the exact same baseline as its radicand.
       - Record rad_x1 = hx1 on the '√' char so smart_chars_to_latex wraps the radicand in \\sqrt{...}.
    """
    bracket_pieces = [c for c in chars_list if c['c'] in TALL_BRACKET_MAP]
    other_chars = [dict(c) for c in chars_list if c['c'] not in TALL_BRACKET_MAP]

    TOP_BRACKET_PIECES = {'⎡', '⎤', '⎛', '⎞', '⎧', '⎫'}
    bracket_pieces.sort(key=lambda c: (round(c['x0'], 1), c['y0']))
    stacks = []
    for bp in bracket_pieces:
        b_sym = TALL_BRACKET_MAP[bp['c']]
        placed = False
        if bp['c'] not in TOP_BRACKET_PIECES:
            for st in reversed(stacks):
                if st['sym'] == b_sym and abs(bp['x0'] - st['x0']) <= 2.0 and 0 <= bp['y0'] - st['max_y0'] <= 15.0:
                    st['chars'].append(bp)
                    st['min_y0'] = min(st['min_y0'], bp['y0'])
                    st['max_y0'] = max(st['max_y0'], bp['y0'])
                    placed = True
                    break
        if not placed:
            stacks.append({
                'sym': b_sym, 'x0': bp['x0'], 'x1': bp['x1'],
                'min_y0': bp['y0'], 'max_y0': bp['y0'], 'chars': [bp]
            })

    for st in stacks:
        mid_y0 = 0.5 * (st['min_y0'] + st['max_y0'])
        rep = dict(st['chars'][0])
        rep['c'] = st['sym']
        rep['y0'] = mid_y0
        rep['y1'] = mid_y0 + 10.0
        rep['size'] = 10.0
        other_chars.append(rep)

    rem_hlines = list(hlines_list)
    for c in other_chars:
        if c['c'] == '√' and c['size'] >= 8.5:
            orig_y0 = c['y0']
            rx1 = c['x1']
            best_h = None
            for h in rem_hlines:
                hx0, hy, hx1 = h
                if abs(hx0 - rx1) <= 2.5 and abs(hy - (orig_y0 + 7.1)) <= 3.5:
                    best_h = h
                    break
            c['y0'] = orig_y0 + 9.3
            c['y1'] = c['y1'] + 9.3
            if best_h is not None:
                rem_hlines.remove(best_h)
                c['rad_x1'] = best_h[2]
            else:
                c['rad_x1'] = rx1 + 7.5

    return other_chars, rem_hlines

def format_script_group(grp):
    if not grp:
        return ""
    sizes = [x['size'] for x in grp]
    if max(sizes) - min(sizes) > 0.9 and len(grp) >= 2:
        b_sz = max(sizes)
        b_y0_list = [x['y0'] for x in grp if abs(x['size'] - b_sz) < 0.8]
        b_y0 = sum(b_y0_list) / len(b_y0_list) if b_y0_list else grp[0]['y0']
        s_toks = []
        k = 0
        while k < len(grp):
            gk = grp[k]
            if abs(gk['size'] - b_sz) < 0.8:
                s_toks.append(map_char_smart(gk['c']))
                k += 1
            else:
                m_k = k
                nested = []
                while m_k < len(grp) and abs(grp[m_k]['size'] - b_sz) >= 0.8:
                    nested.append(grp[m_k])
                    m_k += 1
                sub2 = [x for x in nested if x['y0'] - b_y0 > 0.5]
                sup2 = [x for x in nested if x['y0'] - b_y0 <= 0.5]
                if sub2:
                    s_toks.append(f"_{{{join_latex_tokens([map_char_smart(x['c']) for x in sub2])}}}")
                if sup2:
                    s_toks.append(f"^{{{join_latex_tokens([map_char_smart(x['c']) for x in sup2])}}}")
                k = m_k
        return join_latex_tokens(s_toks)
    return join_latex_tokens([map_char_smart(x['c']) for x in grp])

def smart_chars_to_latex(chars_subset, ref_y0=None):
    if not chars_subset:
        return ""
    cs = [c for c in chars_subset if c['c'] not in TALL_BRACKET_MAP and c['c'].strip()]
    if not cs:
        return ""
    cs.sort(key=lambda c: c['x0'])

    # Handle '∑' or '∏' by collecting under/over limit chars
    sum_ops = [c for c in cs if c['c'] in {'∑', '∏'} and c['size'] >= 9.0]
    used_lim_ids = set()
    sum_map = {}
    for sc in sum_ops:
        sx0, sx1, sy0 = sc['x0'], sc['x1'], sc['y0']
        sub_lims = [c for c in cs if c is not sc and id(c) not in used_lim_ids and c['size'] < 8.5 and sx0 - 4.5 <= (c['x0']+c['x1'])/2.0 <= sx1 + 4.5 and 5.0 <= c['y0'] - sy0 <= 18.0]
        sup_lims = [c for c in cs if c is not sc and id(c) not in used_lim_ids and c['size'] < 8.5 and sx0 - 4.5 <= (c['x0']+c['x1'])/2.0 <= sx1 + 4.5 and -18.0 <= c['y0'] - sy0 <= -5.0]
        for lc in sub_lims + sup_lims:
            used_lim_ids.add(id(lc))
        op_cmd = r'\sum' if sc['c'] == '∑' else r'\prod'
        if sub_lims:
            sub_s = join_latex_tokens([map_char_smart(x['c']) for x in sorted(sub_lims, key=lambda x: x['x0'])])
            op_cmd += f"_{{{sub_s}}}"
        if sup_lims:
            sup_s = join_latex_tokens([map_char_smart(x['c']) for x in sorted(sup_lims, key=lambda x: x['x0'])])
            op_cmd += f"^{{{sup_s}}}"
        sum_map[id(sc)] = op_cmd
    cs = [c for c in cs if id(c) not in used_lim_ids]

    # Handle '√' with rad_x1 by grouping its radicand chars
    i = 0
    grouped_cs = []
    while i < len(cs):
        c = cs[i]
        if id(c) in sum_map:
            tok_c = dict(c)
            tok_c['c'] = sum_map[id(c)]
            grouped_cs.append(tok_c)
            i += 1
            continue
        if c['c'] == '√' and 'rad_x1' in c:
            rad_x1 = c['rad_x1']
            rad_chars = []
            j = i + 1
            while j < len(cs) and (cs[j]['x0'] + cs[j]['x1']) / 2.0 <= rad_x1 + 0.6 and cs[j]['c'] not in {')', ']', ',', '.', ';'}:
                if abs(cs[j]['y0'] - c['y0']) <= 8.0:
                    rad_chars.append(cs[j])
                    j += 1
                else:
                    break
            if rad_chars:
                rad_copy = [dict(rc) for rc in rad_chars]
                for rc in rad_copy:
                    rc.pop('rad_x1', None)
                rad_latex = smart_chars_to_latex(rad_copy, ref_y0=c['y0'])
                tok_c = dict(c)
                tok_c['c'] = rf"\sqrt{{{rad_latex}}}"
                tok_c['x1'] = max(rc['x1'] for rc in rad_chars)
                tok_c.pop('rad_x1', None)
                grouped_cs.append(tok_c)
                i = j
                continue
        grouped_cs.append(c)
        i += 1

    cs = grouped_cs
    base_chars = [c for c in cs if c['size'] >= 8.5 and c['c'] not in {'′', "'"}]
    if not base_chars:
        y_Sort = sorted(c['y0'] for c in cs)
        base_y0 = y_Sort[len(y_Sort)//2]
    elif ref_y0 is not None:
        on_ref = [c['y0'] for c in base_chars if abs(c['y0'] - ref_y0) <= 4.0]
        if on_ref:
            y_Sort = sorted(on_ref)
            base_y0 = y_Sort[len(y_Sort)//2]
        else:
            y_Sort = sorted(c['y0'] for c in base_chars)
            base_y0 = y_Sort[len(y_Sort)//2]
    else:
        y_Sort = sorted(c['y0'] for c in base_chars)
        base_y0 = y_Sort[len(y_Sort)//2]

    def get_role(c):
        if c['c'] in {'∑', '∏', '∫', '∮'} or (c['c'] in {'[', ']', '(', ')', '{', '}'} and c['size'] >= 8.2) or c['c'].startswith(('\\sqrt{', '\\sum', '\\prod')):
            return 'base'
        if c['c'] == '=' and c['size'] >= 8.5:
            return 'base'
        if not base_chars:
            return 'base'
        dy = c['y0'] - base_y0
        if c['c'] in {'′', "'"}:
            return 'sup'
        if c['size'] < 8.2:
            if dy < -1.2:
                return 'sup'
            elif dy > 1.2:
                return 'sub'
            return 'sup' if dy < 0 else 'sub'
        else:
            if dy < -4.2:
                return 'sup'
            elif dy > 4.2:
                return 'sub'
            return 'base'

    tokens = []
    i = 0
    while i < len(cs):
        c = cs[i]
        role = get_role(c)
        if role == 'base':
            if i > 0:
                prev_x1 = max(x['x1'] for x in cs[:i])
                if c['x0'] - prev_x1 > 2.2:
                    tokens.append(' ')
            val = c['c'] if c['c'].startswith(('\\sqrt{', '\\sum', '\\prod')) else map_char_smart(c['c'])
            tokens.append(val)
            i += 1
        else:
            j = i
            sub_group = []
            sup_group = []
            prev_is_tall_op = (i > 0 and cs[i-1]['c'] in {'∫', '∮', '∑', '∏'})
            max_gap = 8.5 if prev_is_tall_op else 4.5
            while j < len(cs) and get_role(cs[j]) != 'base':
                if j > i and cs[j]['x0'] - cs[j-1]['x1'] > max_gap:
                    break
                cj = cs[j]
                if cj['size'] < 6.4 and (sub_group or sup_group):
                    sub1 = [x for x in sub_group if x['size'] >= 6.4]
                    sup1 = [x for x in sup_group if x['size'] >= 6.4]
                    sub_y = (sum(x['y0'] for x in sub1) / len(sub1)) if sub1 else 9999.0
                    sup_y = (sum(x['y0'] for x in sup1) / len(sup1)) if sup1 else 9999.0
                    d_sub = abs(cj['y0'] - sub_y)
                    d_sup = abs(cj['y0'] - sup_y)
                    if min(d_sub, d_sup) <= 5.5:
                        r_j = 'sub' if d_sub <= d_sup else 'sup'
                    else:
                        r_j = get_role(cj)
                else:
                    r_j = get_role(cj)
                if r_j == 'sub':
                    sub_group.append(cj)
                else:
                    sup_group.append(cj)
                j += 1

            if sub_group:
                tokens.append("_{" + format_script_group(sub_group) + "}")
            if sup_group:
                tokens.append("^{" + format_script_group(sup_group) + "}")
            i = j
    res = join_latex_tokens(tokens)
    res = res.replace("^{'}", "'")
    while re.search(r'_\{([^{}]+)\}\s*_\{([^{}]+)\}', res):
        res = re.sub(r'_\{([^{}]+)\}\s*_\{([^{}]+)\}', r'_{\1\2}', res)
    while re.search(r'\^\{([^{}]+)\}\s*\^\{([^{}]+)\}', res):
        res = re.sub(r'\^\{([^{}]+)\}\s*\^\{([^{}]+)\}', r'^{\1\2}', res)
    res = res.replace('dln', r'd\ln ')
    res = re.sub(r'(?<![\\a-zA-Z])ln(?=[a-zA-Z\\(\[])', r'\\ln ', res)
    for fn in ['ln', 'exp', 'sin', 'cos', 'tanh', 'sinh', 'cosh', 'lim', 'erf', 'erfc', 'max', 'min']:
        res = re.sub(rf'(?<![\\a-zA-Z]){fn}\b', rf'\\{fn} ', res)
    res = re.sub(r' +', ' ', res).strip()
    return res

def find_page_figures_auto(page, pno, table_zones):
    d = page.get_text('dict')
    cap_blocks = []
    for b in d['blocks']:
        if b['type'] != 0:
            continue
        for l in b['lines']:
            l_txt = ''.join(s['text'] for s in l['spans']).strip()
            sz = max((s['size'] for s in l['spans']), default=0)
            fnt = l['spans'][0]['font'] if l['spans'] else ''
            m_f = re.match(r'^Figure\s+((\d+|[A-C])\.\d+)\b', l_txt)
            if 'Medi' in fnt and sz < 9.5 and m_f:
                fig_num = m_f.group(1)
                cy0 = l['bbox'][1]
                cy1 = b['bbox'][3]
                cap_blocks.append([fig_num, cy0, cy1])
                break
    cap_blocks.sort(key=lambda x: x[1])
    for cb in cap_blocks:
        for b in d['blocks']:
            if b['type'] == 0 and cb[2] - 2.0 <= b['bbox'][1] <= cb[2] + 8.0:
                max_s = max((s['size'] for l in b['lines'] for s in l['spans']), default=10)
                if max_s < 9.5:
                    cb[2] = max(cb[2], b['bbox'][3])

    vis_rects = []
    for dr in page.get_drawings():
        r = dr['rect']
        if r and r.y0 > 56.0 and r.y1 < 670.0 and (r.width > 5 or r.height > 5):
            if not any(tz[1] - 2.0 <= r.y0 <= tz[5] + 2.0 for tz in table_zones):
                vis_rects.append(r)
    for img in page.get_images(full=True):
        for r in page.get_image_rects(img[0]):
            if r.y0 > 56.0 and r.y1 < 670.0:
                vis_rects.append(r)

    results = []
    prev_bottom = 58.0
    for tz in table_zones:
        if tz[5] < (cap_blocks[0][1] if cap_blocks else 670):
            prev_bottom = max(prev_bottom, tz[5] + 4.0)

    for fig_num, cy0, cy1 in cap_blocks:
        cand_vis = [r for r in vis_rects if prev_bottom - 4.0 <= r.y0 and r.y1 <= cy0 + 4.0]
        if cand_vis:
            prose_y1s = []
            for b in d['blocks']:
                if b['type'] == 0:
                    for l in b['lines']:
                        lsz = max((s['size'] for s in l['spans']), default=0)
                        lw = l['bbox'][2] - l['bbox'][0]
                        if lsz >= 9.7 and lw > 120 and prev_bottom <= l['bbox'][1] and l['bbox'][3] < cy0 - 20:
                            if any(r.y1 > l['bbox'][3] + 5 and r.y1 <= cy0 + 4 for r in cand_vis):
                                prose_y1s.append(l['bbox'][3])
            top_bound = max(prose_y1s) + 4.0 if prose_y1s else prev_bottom
            fig_vis = [r for r in cand_vis if r.y0 >= top_bound - 6.0]
            fy0 = max(58.0, min(r.y0 for r in fig_vis) - 10.0) if fig_vis else top_bound
        else:
            fy0 = prev_bottom
        fy1 = cy0 - 2.0
        fid = 'Figure_' + fig_num.replace('.', '_')
        results.append((fid, f'Figure {fig_num}', pno, round(fy0, 1), round(fy1, 1), round(cy0, 1), round(cy1, 1)))
        prev_bottom = cy1 + 4.0
    return results

def extract_table_markdown_auto(page, tab_id, cy0, top_h, mid_h, bot_h, fn_y1):
    d = page.get_text('rawdict')
    all_cs = []
    for b in d['blocks']:
        if b['type'] == 0:
            for l in b['lines']:
                for s in l['spans']:
                    for c in s['chars']:
                        cx0, cy0_c, cx1, cy1_c = c['bbox']
                        if cy0 - 2.0 <= cy0_c <= fn_y1 + 2.0:
                            all_cs.append({
                                'c': c['c'], 'x0': cx0, 'y0': cy0_c, 'x1': cx1, 'y1': cy1_c,
                                'font': s['font'], 'size': s['size']
                            })
    # 1. Caption
    cap_cs = [c for c in all_cs if cy0 - 2.0 <= c['y0'] < top_h - 1.0 and c['c'].strip()]
    cap_base = [c for c in cap_cs if c['size'] >= 7.8]
    cap_base.sort(key=lambda c: (c['y0'], c['x0']))
    cap_clusters = []
    for c in cap_base:
        placed = False
        for cl in cap_clusters:
            if abs(c['y0'] - cl['y0']) <= 3.5:
                cl['ys'].append(c['y0'])
                cl['y0'] = sum(cl['ys']) / len(cl['ys'])
                cl['chars'].append(c)
                placed = True
                break
        if not placed:
            cap_clusters.append({'y0': c['y0'], 'ys': [c['y0']], 'chars': [c]})
    for c in [c for c in cap_cs if c['size'] < 7.8]:
        if cap_clusters:
            best_cl = min(cap_clusters, key=lambda cl: abs(c['y0'] - cl['y0']))
            best_cl['chars'].append(c)
    cap_lines = []
    for cl in cap_clusters:
        cl_cs = sorted(cl['chars'], key=lambda x: x['x0'])
        ltoks = []
        for idx, c in enumerate(cl_cs):
            if idx > 0:
                prev_x1 = max(x['x1'] for x in cl_cs[:idx])
                if c['x0'] - prev_x1 > 1.8 and c['size'] >= 7.8:
                    ltoks.append(' ')
            ltoks.append(map_char_smart(c['c']))
        cap_lines.append(re.sub(r' +', ' ', "".join(ltoks)).strip())
    cap_raw = " ".join(cap_lines)
    cap_body = re.sub(r'^TABLE\s+(\d+|[A-C])\.\d+\s*(\(Continued\))?\s*', '', cap_raw, flags=re.I).strip()
    cap_body = wrap_inline_math_smart(cap_body)
    cap_line = f"{tab_id} {cap_body}".strip()

    # 2. Body rows (top_h .. bot_h)
    body_cs = [c for c in all_cs if top_h - 1.0 <= c['y0'] <= bot_h + 1.0 and c['c'].strip()]
    b_base = [c for c in body_cs if c['size'] >= 7.5]
    b_base.sort(key=lambda c: (c['y0'], c['x0']))
    row_clusters = []
    for c in b_base:
        placed = False
        for cl in row_clusters:
            if abs(c['y0'] - cl['y0']) <= 3.8:
                cl['ys'].append(c['y0'])
                cl['y0'] = sum(cl['ys']) / len(cl['ys'])
                cl['chars'].append(c)
                placed = True
                break
        if not placed:
            row_clusters.append({'y0': c['y0'], 'ys': [c['y0']], 'chars': [c]})
    for c in [c for c in body_cs if c['size'] < 7.5]:
        if row_clusters:
            best_cl = min(row_clusters, key=lambda cl: abs(c['y0'] - cl['y0']))
            best_cl['chars'].append(c)

    raw_rows = []
    for cl in row_clusters:
        cs = sorted(cl['chars'], key=lambda x: x['x0'])
        if not cs:
            continue
        cells = []
        cur = [cs[0]]
        for c in cs[1:]:
            prev_x1 = max(x['x1'] for x in cur)
            if c['x0'] - prev_x1 > 11.5:
                cells.append((min(x['x0'] for x in cur), max(x['x1'] for x in cur), wrap_inline_math_smart(smart_chars_to_latex(cur, ref_y0=cl['y0']))))
                cur = [c]
            else:
                cur.append(c)
        cells.append((min(x['x0'] for x in cur), max(x['x1'] for x in cur), wrap_inline_math_smart(smart_chars_to_latex(cur, ref_y0=cl['y0']))))
        raw_rows.append((cl['y0'], cells))

    col_counts = [len(r[1]) for r in raw_rows if r[0] > mid_h]
    ncols = max(col_counts) if col_counts else (max(len(r[1]) for r in raw_rows) if raw_rows else 2)
    ncols = max(ncols, 2)

    md_rows = []
    header_done = False
    for r_idx, (ry, cells) in enumerate(raw_rows):
        vals = [c[2].replace('|', r'\|') for c in cells]
        if len(vals) < ncols:
            vals = vals + [''] * (ncols - len(vals))
        elif len(vals) > ncols:
            vals = vals[:ncols-1] + [' '.join(vals[ncols-1:])]
        md_rows.append('| ' + ' | '.join(vals) + ' |')
        if not header_done and (ry >= mid_h - 4.0 or r_idx == 0):
            # If next row is below mid_h, emit separator now
            if r_idx + 1 >= len(raw_rows) or raw_rows[r_idx + 1][0] > mid_h:
                md_rows.append('| ' + ' | '.join([':---:'] * ncols) + ' |')
                header_done = True
    if not header_done and md_rows:
        md_rows.insert(1, '| ' + ' | '.join([':---:'] * ncols) + ' |')

    # 3. Footnotes (bot_h .. fn_y1)
    fn_cs = [c for c in all_cs if bot_h + 1.0 < c['y0'] <= fn_y1 + 2.0 and c['c'].strip()]
    fn_text = ""
    if fn_cs:
        fn_base = [c for c in fn_cs if c['size'] >= 6.8]
        fn_base.sort(key=lambda c: (c['y0'], c['x0']))
        fn_clusters = []
        for c in fn_base:
            placed = False
            for cl in fn_clusters:
                if abs(c['y0'] - cl['y0']) <= 3.8:
                    cl['ys'].append(c['y0'])
                    cl['y0'] = sum(cl['ys']) / len(cl['ys'])
                    cl['chars'].append(c)
                    placed = True
                    break
            if not placed:
                fn_clusters.append({'y0': c['y0'], 'ys': [c['y0']], 'chars': [c]})
        for c in [c for c in fn_cs if c['size'] < 6.8]:
            if fn_clusters:
                best_cl = min(fn_clusters, key=lambda cl: abs(c['y0'] - cl['y0']))
                best_cl['chars'].append(c)
        fn_lines = [wrap_inline_math_smart(smart_chars_to_latex(cl['chars'], ref_y0=cl['y0'])) for cl in fn_clusters]
        fn_raw = " ".join(l for l in fn_lines if l)
        if re.search(r'[a-zA-Z]{2,}', fn_raw):
            fn_text = f"\n\n^a{fn_raw}"

    return f"{cap_line}\n\n" + "\n".join(md_rows) + fn_text

def reconstruct_single_eq_band(chars_in_band, hlines_in_band, vlines_in_band, ty):
    tag_chars = [c for c in chars_in_band if c['x0'] > 395.0]
    raw_body = [c for c in chars_in_band if c['x0'] <= 395.0 and c['c'].strip()]
    tag_str = "".join(c['c'] for c in sorted(tag_chars, key=lambda x: x['x0'])).strip()
    m_tag = re.search(r'\(([\dA-C]+\.\d+[a-z]?)\)', tag_str)
    eq_num = m_tag.group(1) if m_tag else None

    pipes = [c for c in raw_body if c['c'] == '|']
    non_pipes = [c for c in raw_body if c['c'] != '|']
    merged_pipes = []
    for p in sorted(pipes, key=lambda x: x['x0']):
        if not merged_pipes or abs(p['x0'] - merged_pipes[-1]['x0']) > 2.0:
            p_copy = dict(p)
            p_copy['y0'] = ty
            p_copy['y1'] = ty + 10.0
            p_copy['size'] = 10.0
            merged_pipes.append(p_copy)
    body_chars = non_pipes + merged_pipes

    has_eq = any(c['c'] in {'=', '≈', '→', '⇌'} for c in body_chars)
    div_xs = sorted([v[0] for v in vlines_in_band] + [c['x0'] for c in merged_pipes])
    merged_divs = []
    for x in div_xs:
        if not merged_divs or abs(x - merged_divs[-1]) > 6.0:
            merged_divs.append(x)

    if not has_eq and len(merged_divs) >= 2:
        bounds = [0.0] + merged_divs + [500.0]
        compartments = []
        for k in range(len(bounds) - 1):
            lx, rx = bounds[k], bounds[k+1]
            c_part = [c for c in non_pipes if lx <= (c['x0'] + c['x1'])/2.0 < rx]
            if not c_part:
                continue
            # Cluster compartment characters into lines by base y0 (spacing > 7.5pt)
            c_bases = sorted([c for c in c_part if c['size'] >= 8.2 and c['c'].strip()], key=lambda x: x['y0'])
            row_clusters = []
            for cb in c_bases:
                if not row_clusters or cb['y0'] - row_clusters[-1]['y0'] > 7.5:
                    row_clusters.append({'y0': cb['y0'], 'ys': [cb['y0']], 'cs': [cb]})
                else:
                    row_clusters[-1]['ys'].append(cb['y0'])
                    row_clusters[-1]['y0'] = sum(row_clusters[-1]['ys']) / len(row_clusters[-1]['ys'])
                    row_clusters[-1]['cs'].append(cb)
            if not row_clusters:
                compartments.append(smart_chars_to_latex(c_part))
                continue
            for cs_small in [c for c in c_part if not (c['size'] >= 8.2 and c['c'].strip()) and c['c'].strip()]:
                best_rc = min(row_clusters, key=lambda rc: abs(cs_small['y0'] - rc['y0']))
                best_rc['cs'].append(cs_small)
            row_strs = [smart_chars_to_latex(rc['cs'], ref_y0=rc['y0']) for rc in row_clusters]
            if len(row_strs) == 1:
                compartments.append(row_strs[0])
            elif len(row_strs) == 2:
                compartments.append(rf"\overset{{{row_strs[0]}}}{{{row_strs[1]}}}")
            else:
                compartments.append(rf"\underset{{{row_strs[2]}}}{{\overset{{{row_strs[0]}}}{{{row_strs[1]}}}}}")
        latex_body = r" \;\middle|\; ".join(compartments)
        if eq_num:
            return f"$$\n{latex_body} \\tag{{{eq_num}}}\n$$"
        return f"$$\n{latex_body}\n$$"

    def render_region_with_fractions(cs_reg, hs_reg, ref_y):
        cand_hs = []
        for hx0, hy, hx1 in hs_reg:
            ab = [c for c in cs_reg if hx0 - 0.8 <= (c['x0']+c['x1'])/2.0 <= hx1 + 0.8 and hy - 24.0 <= c['y1'] <= hy + 1.5]
            be = [c for c in cs_reg if hx0 - 0.8 <= (c['x0']+c['x1'])/2.0 <= hx1 + 0.8 and hy - 1.5 <= c['y0'] <= hy + 24.0]
            if ab and be:
                cand_hs.append((hx0, hy, hx1))
        if not cand_hs:
            return smart_chars_to_latex(cs_reg, ref_y0=ref_y)

        outer_hs = []
        for h in cand_hs:
            hx0, hy, hx1 = h
            w = hx1 - hx0
            is_inner = False
            for h2 in cand_hs:
                if h2 is h:
                    continue
                if h2[2] - h2[0] > w + 1.0 and h2[0] - 2.0 <= hx0 and hx1 <= h2[2] + 2.0:
                    is_inner = True
                    break
            if not is_inner:
                outer_hs.append(h)

        outer_hs.sort(key=lambda h: h[0])
        frac_items = []
        used_ids = set()
        for hx0, hy, hx1 in outer_hs:
            ab = [c for c in cs_reg if id(c) not in used_ids and hx0 - 0.8 <= (c['x0']+c['x1'])/2.0 <= hx1 + 0.8 and hy - 24.0 <= c['y1'] <= hy + 1.5]
            be = [c for c in cs_reg if id(c) not in used_ids and hx0 - 0.8 <= (c['x0']+c['x1'])/2.0 <= hx1 + 0.8 and hy - 1.5 <= c['y0'] <= hy + 24.0]
            ab_hs = [h2 for h2 in cand_hs if h2 not in outer_hs and hx0 - 2.0 <= h2[0] and h2[2] <= hx1 + 2.0 and h2[1] < hy]
            be_hs = [h2 for h2 in cand_hs if h2 not in outer_hs and hx0 - 2.0 <= h2[0] and h2[2] <= hx1 + 2.0 and h2[1] > hy]
            for c in ab + be:
                used_ids.add(id(c))
            num_str = render_region_with_fractions(ab, ab_hs, (hy - 8.0) if ab_hs else None)
            den_str = render_region_with_fractions(be, be_hs, (hy + 8.0) if be_hs else None)
            frac_items.append((hx0, hx1, rf"\frac{{{num_str}}}{{{den_str}}}"))

        rem = [c for c in cs_reg if id(c) not in used_ids]
        segs = []
        lx = 0.0
        for hx0, hx1, f_latex in frac_items:
            lcs = [c for c in rem if lx <= c['x0'] < hx0 - 1.0]
            if lcs:
                segs.append(smart_chars_to_latex(lcs, ref_y0=ref_y))
            segs.append(f_latex)
            lx = hx1 - 1.0
        rcs = [c for c in rem if c['x0'] >= lx]
        if rcs:
            segs.append(smart_chars_to_latex(rcs, ref_y0=ref_y))
        return " ".join(s for s in segs if s)

    latex_body = render_region_with_fractions(body_chars, hlines_in_band, ty)
    if eq_num:
        return f"$$\n{latex_body} \\tag{{{eq_num}}}\n$$"
    return f"$$\n{latex_body}\n$$"

def wrap_inline_math_smart(line_str):
    # Citation brackets ^{[6]} -> [6]
    line_str = re.sub(r'\^\{\[(\d+(?:[,\-–]\s*\d+)*)\]\}', r'[\1]', line_str)
    # Degree Celsius / Kelvin
    line_str = re.sub(r'(\d+(?:\.\d+)?)\s*\^\{?\\circ\}?\s*C\b', r'$\1^\\circ\\text{C}$', line_str)
    # Number + physical unit -> $num\,\text{unit}$ (NO internal space so split(' ') never splits inside $...$!)
    UNIT_PAT = r'(?:mA/cm|A/cm|C/cm|J/cm|N/cm|W/cm|g/cm|mol/cm|S/cm|F/cm|\\Omega\s*cm|mol/kg|mol/L|g/mol|kg/mol|J/mol|kJ/mol|V/cm|cm/s|m/s|cm|mm|nm|\\mu\s*m|m|km|s|ms|min|hr|h|mol|mmol|M|mM|N|kg|g|mg|L|mL|V|mV|kV|A|mA|\\mu\s*A|J|kJ|W|kW|K|Hz|kHz|MHz|F|\\mu\s*F|C|mC|\\Omega|S|Pa|kPa|MPa|bar|atm|rpm)'
    line_str = re.sub(rf'\b(\d+(?:\.\d+)?)\s*({UNIT_PAT})\^\{{\s*(-?\d+)\s*\}}', lambda m: f"${m.group(1)}\\,\\text{{{m.group(2).replace(' ', '')}}}^{{{m.group(3)}}}$", line_str)
    line_str = re.sub(rf'(?<![\$\\a-zA-Z])(\d+(?:\.\d+)?)\s+({UNIT_PAT})\b(?![\^\{{])', lambda m: f"${m.group(1)}\\,\\text{{{m.group(2).replace(' ', '')}}}$", line_str)

    words = line_str.split(' ')
    math_ops = {
        '=', '+', '-', '/', '<', '>', r'\approx', r'\rightarrow', r'\rightleftharpoons', r'\times', r'\cdot',
        'ln', r'\ln', 'dln', r'd\ln', 'exp', r'\exp', 'cos', r'\cos', 'tanh', r'\tanh', 'sinh', r'\sinh', 'cosh', r'\cosh', 'erf', 'erfc',
    }
    single_vars = {'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'I', 'F', 'R', 'T', 'U', 'V', 'G', 'H', 'S', 'D', 'K', 'M', 'N', 'Q', 'E', 'B', 'L', 'Z'}
    multi_vars = {
        'dt', 'dx', 'dy', 'dz', 'dr', 'dp', 'dT', 'dc', 'dm', 'dV', 'dU', 'df', 'dq', 'dw', 'ds', 'dA', 'dG', 'dH', 'dS',
        'IV', 'IU', 'RT', 'nF', 'zF', 'FU', 'nRT', 'F/RT', 'RT/F', 'nF/RT', 'RT/nF',
    }

    def is_math_word(w):
        if re.match(r'^\([a-zA-Z0-9]+\)[.,;:]*$', w):
            return False
        w_clean = w.strip('.,;:()[]"')
        if not w_clean:
            return False
        if '$' in w_clean:
            return False
        if any(k in w_clean for k in ['\\', '_', '^', '=']):
            return True
        if re.match(r'^[a-zA-Z]\'+$', w_clean):
            return True
        if w_clean in math_ops or w_clean in single_vars or w_clean in multi_vars:
            return True
        if '/' in w_clean and all( (p in single_vars or p in multi_vars or p in math_ops or re.match(r'^\d+$', p)) for p in w_clean.split('/') if p ):
            return True
        return False

    def is_num_word(w):
        w_clean = w.strip('.,;:()[]"')
        return bool(re.match(r'^[+\-]?\d+(?:\.\d+)?$', w_clean))

    def _num_starts_math(idx):
        if not is_num_word(words[idx]) or idx + 1 >= len(words):
            return False
        nxt = words[idx + 1].strip('.,;:()[]"')
        if nxt in {r'\times', r'\cdot', '=', '<', '>'}:
            return True
        if nxt in {'+', '-', '/'} and idx + 2 < len(words) and (is_math_word(words[idx + 2]) or is_num_word(words[idx + 2])):
            return True
        return False

    out = []
    i = 0
    while i < len(words):
        w = words[i]
        if is_math_word(w) or _num_starts_math(i):
            j = i
            math_group = []
            while j < len(words):
                wj = words[j]
                if is_math_word(wj):
                    math_group.append(wj)
                    j += 1
                elif is_num_word(wj) and math_group and (
                    math_group[-1].strip('.,;:()[]"') in math_ops
                    or math_group[-1].strip('.,;:()[]"').endswith(('=', '<', '>', '+', '-', '/'))
                ):
                    math_group.append(wj)
                    j += 1
                elif _num_starts_math(j):
                    math_group.append(wj)
                    j += 1
                else:
                    break
            last_w = math_group[-1]
            trail = ''
            if last_w and last_w[-1] in ',.;:':
                trail = last_w[-1]
                math_group[-1] = last_w[:-1]
            expr = " ".join(math_group).strip()
            # If the entire math_group is enclosed in prose parentheses (e.g. (\int IV dt)), put parentheses outside $...$
            if expr.startswith('(') and expr.endswith(')'):
                inner_e = expr[1:-1].strip()
                # Check if inner_e has balanced parentheses
                dp = 0
                ok_bal = True
                for ch_p in inner_e:
                    if ch_p == '(':
                        dp += 1
                    elif ch_p == ')':
                        dp -= 1
                        if dp < 0:
                            ok_bal = False
                            break
                if ok_bal and dp == 0 and inner_e:
                    out.append(f"(${inner_e}$){trail}")
                    i = j
                    continue
            if expr.count('(') < expr.count(')') and expr.endswith(')'):
                expr = expr[:-1]
                trail = ')' + trail
            if expr.count('(') > expr.count(')') and expr.startswith('('):
                expr = expr[1:]
                out.append('(' + f"${expr}${trail}")
            elif expr:
                out.append(f"${expr}${trail}")
            else:
                out.append(w)
            i = j
        else:
            out.append(w)
            i += 1
    res = " ".join(out)
    # Merge adjacent math spans across =, <, >, +, -, \approx, \times, \cdot (e.g. $c_{Cl^{-}}^{\kappa} =$ $0.1\,\text{N}$ -> $c_{Cl^{-}}^{\kappa} = 0.1\,\text{N}$)
    res = re.sub(r'([=<>+\-]|\\approx|\\times|\\cdot)\$\s+\$', r'\1 ', res)
    # Catch any trailing unit after \cdot or / right after a closing $ (e.g. $cm^2\cdot mol/J\cdot$ s -> $cm^2\cdot mol/J\cdot\text{s}$)
    res = re.sub(r'(\\cdot|/)\$\s*(s|cm|mol|g|kg|L|K|V|A|J|W|C|F|N|M|Pa|bar|atm|h)\b', r'\1\\text{\2}$', res)
    # Never allow empty $$ or touching $a$$b$ in inline prose
    res = res.replace('$$', ' ')
    return res

def merge_broken_sentences_in_md_text(md_text):
    """
    1. Demote any false ## / ### headings inside PROBLEMS or non-section bold lines.
    2. Merge any prose block that does not end with sentence-ending punctuation (., :, ?, !, ;)
       with the following prose block (moving any floating Figure/Table blocks that were in between
       to immediately after the merged complete paragraph).
    """
    raw_blocks = [b.strip() for b in md_text.split('\n\n') if b.strip()]
    cleaned_blocks = []
    in_prob = False
    for b in raw_blocks:
        if b.startswith('#'):
            plain = re.sub(r'^#+\s*', '', b).strip()
            if re.match(r'^PROBLEMS?\b', plain, re.I):
                in_prob = True
                cleaned_blocks.append(b)
                continue
            elif re.match(r'^(NOTATION|REFERENCES|GENERAL REFERENCES)\b', plain, re.I) or b.startswith('# '):
                in_prob = False
                cleaned_blocks.append(b)
                continue
            elif in_prob:
                # Inside PROBLEMS, numbered items like 4.1 or bold sub-items are prose, not section headings
                cleaned_blocks.append(plain)
                continue
            elif re.match(r'^#{2,3}\s+((\d+|[A-C])\.\d+\b|PART\s+[A-D]\b)', b, re.I):
                cleaned_blocks.append(b)
                continue
            else:
                # Continuation of previous heading if ALL CAPS and immediately follows a heading
                if cleaned_blocks and cleaned_blocks[-1].startswith('##') and plain.isupper():
                    cleaned_blocks[-1] = cleaned_blocks[-1] + " " + plain
                else:
                    cleaned_blocks.append(plain)
                continue
        cleaned_blocks.append(b)

    def is_float_block(blk):
        return (blk.startswith('![Figure ') or blk.startswith('Table ') or
                blk.startswith('|') or blk.startswith('^a'))

    def is_prose_block(blk):
        if (blk.startswith('#') or (blk.startswith('$$') and blk.endswith('$$')) or
            is_float_block(blk) or blk.startswith('- ') or blk.startswith('Phase $')):
            return False
        return True

    def is_new_list_item(blk):
        return bool(re.match(r'^(?:(\d+|[A-C])\.\d+\b|\d{1,2}\.|\([a-z0-9]+\)|[a-z]\.)\s+(?=[A-Z($"\'])', blk))

    def ends_sentence(blk):
        s = blk.strip()
        if re.search(r'[.:?!;]["”\')\]]*(?:\^\{\[?\d+(?:,\s*\d+)*\]?\}|\[\d+(?:,\s*\d+)*\])*$', s):
            return True
        if s.endswith('$') and re.search(r'[.:?!;][a-zA-Z0-9_{}^\\*\'\s)]*\$$', s):
            return True
        return False

    merged = []
    idx = 0
    n = len(cleaned_blocks)
    while idx < n:
        curr = cleaned_blocks[idx]
        if not is_prose_block(curr):
            merged.append(curr)
            idx += 1
            continue

        deferred_floats = []
        j = idx + 1
        while not ends_sentence(curr) and j < n:
            # Skip over any floating Figure/Table blocks
            temp_floats = []
            k = j
            while k < n and is_float_block(cleaned_blocks[k]):
                temp_floats.append(cleaned_blocks[k])
                k += 1
            if k < n and is_prose_block(cleaned_blocks[k]) and not is_new_list_item(cleaned_blocks[k]):
                nxt = cleaned_blocks[k]
                if curr.endswith('-') and not curr.endswith('$-'):
                    curr = curr[:-1] + nxt
                else:
                    curr = curr + " " + nxt
                deferred_floats.extend(temp_floats)
                j = k + 1
            else:
                break

        merged.append(curr)
        merged.extend(deferred_floats)
        idx = j

    return "\n\n".join(merged) + "\n"

def extract_chapter_smart(ch_id, ch_num_str, ch_title_en, start_p1, end_p1, out_path):
    header_prefix = f"Appendix {ch_num_str}" if ch_id.startswith("app") else f"Chapter {ch_num_str}"
    md_items = [f"# {header_prefix}: {ch_title_en}\n"]

    in_notation = False
    in_problems = False
    for pno1 in range(start_p1, end_p1 + 1):
        page = doc[pno1 - 1]
        if not page.get_text('text').strip():
            continue
        d = page.get_text('rawdict')

        # 1. Tables on this page
        t_zones = TABLE_ZONES_BY_PAGE.get(pno1, [])
        events = []
        zone_intervals = []
        for tab_id, cy0, top_h, mid_h, bot_h, fn_y1 in t_zones:
            tab_md = extract_table_markdown_auto(page, tab_id, cy0, top_h, mid_h, bot_h, fn_y1)
            events.append((cy0, cy0 - 2.0, fn_y1 + 2.0, 'table', tab_md))
            zone_intervals.append((cy0 - 2.0, fn_y1 + 2.0))

        # 2. Figures on this page
        page_figs = find_page_figures_auto(page, pno1, t_zones)
        for fig_id, fig_label, _, fy0, fy1, cy0, cy1 in page_figs:
            img_path = f"images/{fig_id}.png"
            if not os.path.exists(img_path):
                clip = pymupdf.Rect(45.0, fy0, 460.0, fy1)
                pix = page.get_pixmap(clip=clip, dpi=300)
                pix.save(img_path)
            # Extract caption text in 100% original English
            cap_cs = []
            for b in d['blocks']:
                if b['type'] == 0:
                    for l in b['lines']:
                        for s in l['spans']:
                            for c in s['chars']:
                                if cy0 - 2.0 <= c['bbox'][1] <= cy1 + 2.0 and c['c'].strip():
                                    cap_cs.append({
                                        'c': c['c'], 'x0': c['bbox'][0], 'y0': c['bbox'][1],
                                        'x1': c['bbox'][2], 'y1': c['bbox'][3],
                                        'font': s['font'], 'size': s['size']
                                    })
            c_base = [c for c in cap_cs if c['size'] >= 7.8]
            c_base.sort(key=lambda c: (c['y0'], c['x0']))
            c_clusters = []
            for c in c_base:
                placed = False
                for cl in c_clusters:
                    if abs(c['y0'] - cl['y0']) <= 3.5:
                        cl['ys'].append(c['y0'])
                        cl['y0'] = sum(cl['ys']) / len(cl['ys'])
                        cl['chars'].append(c)
                        placed = True
                        break
                if not placed:
                    c_clusters.append({'y0': c['y0'], 'ys': [c['y0']], 'chars': [c]})
            for c in [c for c in cap_cs if c['size'] < 7.8]:
                if c_clusters:
                    best_cl = min(c_clusters, key=lambda cl: abs(c['y0'] - cl['y0']))
                    best_cl['chars'].append(c)
            cap_lines = []
            for cl in c_clusters:
                cl_chars = sorted(cl['chars'], key=lambda c: c['x0'])
                ltoks = []
                for idx, c in enumerate(cl_chars):
                    if idx > 0:
                        prev_x1 = max(x['x1'] for x in cl_chars[:idx])
                        if c['x0'] - prev_x1 > 1.8 and c['size'] >= 7.8:
                            ltoks.append(' ')
                    ltoks.append(map_char_smart(c['c']))
                cap_lines.append(re.sub(r' +', ' ', "".join(ltoks)).strip())
            cap_text = " ".join(cap_lines)
            cap_body = re.sub(r'^Figure\s+(\d+|[A-C])\.\d+\s*', '', cap_text).strip()
            md_fig = f"![{fig_label}: {cap_body}](images/{fig_id}.png)"
            events.append((fy0, fy0 - 2.0, cy1 + 2.0, 'figure', md_fig))
            zone_intervals.append((fy0 - 2.0, cy1 + 2.0))

        # Collect drawings and characters outside figure/table zones
        hlines = []
        vlines = []
        for dr in page.get_drawings():
            r = dr['rect']
            if r and 45 <= r.x0 <= 460 and 55 <= r.y0 <= 670:
                if any(z0 <= (r.y0+r.y1)/2.0 <= z1 for z0, z1 in zone_intervals):
                    continue
                if abs(r.y1 - r.y0) < 2.0 and (r.x1 - r.x0) > 3.0:
                    hlines.append((r.x0, (r.y0+r.y1)/2.0, r.x1))
                elif abs(r.x1 - r.x0) < 3.0 and (r.y1 - r.y0) > 10.0:
                    vlines.append(((r.x0+r.x1)/2.0, r.y0, r.y1))

        all_chars = []
        for b in d['blocks']:
            if b['type'] != 0:
                continue
            bx0, by0, bx1, by1 = b['bbox']
            if by1 < 56.0:
                continue
            if pno1 == start_p1 and by0 < 195.0:
                continue
            for l in b['lines']:
                for s in l['spans']:
                    for c in s['chars']:
                        cx0, cy0, cx1, cy1 = c['bbox']
                        if any(z0 <= cy0 <= z1 for z0, z1 in zone_intervals):
                            continue
                        if c['c'] in {'∑', '∏'} and s['size'] >= 9.5:
                            cy0 = cy0 + 7.8
                        all_chars.append({
                            'c': c['c'], 'x0': cx0, 'y0': cy0, 'x1': cx1, 'y1': cy1,
                            'font': s['font'], 'size': s['size'], 'bx0': bx0
                        })

        # 3. Smart Multi-Row Display Equations
        all_chars, hlines = preprocess_math_chars_and_hlines(all_chars, hlines)
        base_cs_all = [c for c in all_chars if c['size'] >= 8.5 and c['c'].strip() and c['x0'] <= 395.0]
        base_cs_all.sort(key=lambda c: (c['y0'], c['x0']))
        raw_lines = []
        for c in base_cs_all:
            placed = False
            for cl in raw_lines:
                if abs(c['y0'] - cl['y0']) <= 3.8:
                    cl['ys'].append(c['y0'])
                    cl['y0'] = sum(cl['ys']) / len(cl['ys'])
                    cl['chars'].append(c)
                    placed = True
                    break
            if not placed:
                raw_lines.append({'y0': c['y0'], 'ys': [c['y0']], 'chars': [c]})

        prose_ys = [cl['y0'] for cl in raw_lines if min(c['x0'] for c in cl['chars']) < 86.0]
        raw_tag_starts = sorted([c for c in all_chars if c['x0'] > 410.0 and c['c'] == '('], key=lambda c: c['y0'])
        tag_starts = []
        for tc in raw_tag_starts:
            t_line_cs = [c for c in all_chars if c['x0'] > 395.0 and abs(c['y0'] - tc['y0']) <= 5.0]
            t_line_s = "".join(c['c'] for c in sorted(t_line_cs, key=lambda x: x['x0'])).strip()
            if re.search(r'\(([\dA-C]+\.\d+[a-z]?)\)', t_line_s):
                tag_starts.append(tc)

        prev_eq_y1 = 56.0
        for idx_t, tc in enumerate(tag_starts):
            ty = tc['y0']
            if any(ev[1] <= ty <= ev[2] for ev in events):
                continue
            next_ty = tag_starts[idx_t+1]['y0'] if idx_t + 1 < len(tag_starts) else 670.0
            upper_prose = [py for py in prose_ys if prev_eq_y1 <= py < ty - 7.5]
            if upper_prose:
                max_up = max(upper_prose)
                top_bound = max_up + 5.5
                up_line_cs = [c for c in all_chars if abs(c['y0'] - max_up) <= 4.0 and c['x0'] <= 395.0]
                eq_hlines = [h for h in hlines if top_bound <= h[1] <= ty + 12.0]
                deep_subs = [
                    c['y0'] for c in all_chars
                    if c['size'] < 8.5 and max_up < c['y0'] <= max_up + 12.5
                    and any(p['x0'] - 2.0 <= c['x0'] <= p['x1'] + 16.0 for p in up_line_cs)
                    and not any(h[0] - 3.5 <= (c['x0']+c['x1'])/2.0 <= h[2] + 3.5 and h[1] - 18.0 <= c['y0'] <= h[1] for h in eq_hlines)
                ]
                if deep_subs:
                    top_bound = max(top_bound, max(deep_subs) + 0.5)
            else:
                top_bound = max(prev_eq_y1 + 1.5, ty - 55.0)
            top_bound = max(top_bound, ty - 75.0)

            lower_prose = [py for py in prose_ys if py > ty + 7.5]
            has_frac_or_tall = (
                any(ty - 3.0 <= h[1] <= ty + 9.0 for h in hlines)
                or any(
                    c['c'] in {'[', ']', '(', ')', '{', '}', '∑', '∏', '∫', '∮'} and c['size'] >= 11.0 and abs(c['y0'] - ty) <= 8.0
                    for c in all_chars
                )
                or sum(1 for c in all_chars if c['c'] in {'|', '∣'} and abs(c['y0'] - ty) <= 6.0) >= 2
            )
            max_bot_ext = 23.5 if has_frac_or_tall else 14.8
            bot_bound = (min(lower_prose) - 4.5) if lower_prose else min(next_ty - 11.5, ty + max_bot_ext)
            bot_bound = min(bot_bound, next_ty - 11.5, ty + max_bot_ext)

            band_cs = [c for c in all_chars if top_bound <= c['y0'] <= bot_bound and not any(ev[1] <= c['y0'] <= ev[2] for ev in events)]
            # Also include any upper/lower limits of tall integral/sum operators inside band_cs that slightly cross top_bound/bot_bound
            tall_ops_in_band = [c for c in band_cs if c['c'] in {'∫', '∮', '∑', '∏'} and c['size'] >= 9.0]
            if tall_ops_in_band:
                extra_lims = [
                    c for c in all_chars
                    if c not in band_cs and c['size'] < 8.5
                    and not any(ev[1] <= c['y0'] <= ev[2] for ev in events)
                    and any(op['x0'] - 3.0 <= c['x0'] <= op['x1'] + 8.0 and abs(c['y0'] - op['y0']) <= 16.0 for op in tall_ops_in_band)
                ]
                if extra_lims:
                    band_cs.extend(extra_lims)
                    top_bound = min(top_bound, min(c['y0'] for c in extra_lims) - 0.5)
                    bot_bound = max(bot_bound, max(c['y0'] for c in extra_lims) + 0.5)
            tag_cs = [c for c in band_cs if c['x0'] > 395.0]
            body_cs = [c for c in band_cs if c['x0'] <= 395.0]
            tag_str = "".join(c['c'] for c in sorted(tag_cs, key=lambda x: x['x0'])).strip()
            m_tag = re.search(r'\(([\dA-C]+\.\d+[a-z]?)\)', tag_str)
            eq_num = m_tag.group(1) if m_tag else None
            if not eq_num:
                continue

            band_hs = [h for h in hlines if top_bound <= h[1] <= bot_bound]
            band_vs = [v for v in vlines if v[1] <= bot_bound and v[2] >= top_bound]

            cand_rows = []
            for cl in raw_lines:
                ry = cl['y0']
                if not (top_bound <= ry <= bot_bound):
                    continue
                non_frac_chars = []
                for c in cl['chars']:
                    cx = (c['x0'] + c['x1']) / 2.0
                    if not any(hx0 - 3.5 <= cx <= hx1 + 3.5 and hy - 20.0 <= c['y0'] <= hy + 20.0 for hx0, hy, hx1 in band_hs):
                        non_frac_chars.append(c)
                if len(non_frac_chars) >= 2:
                    cand_rows.append(ry)

            main_row_ys = []
            for ry in sorted(cand_rows, key=lambda y: abs(y - ty)):
                if all(abs(ry - existing_y) >= 18.5 for existing_y in main_row_ys):
                    main_row_ys.append(ry)
            main_row_ys.sort()

            if len(main_row_ys) <= 1:
                ref_y = main_row_ys[0] if main_row_ys else ty
                eq_md = reconstruct_single_eq_band(band_cs, band_hs, band_vs, ref_y)
            else:
                row_latex_list = []
                for r_i, ry in enumerate(main_row_ys):
                    r_top = top_bound if r_i == 0 else (main_row_ys[r_i - 1] + ry) / 2.0
                    r_bot = bot_bound if r_i == len(main_row_ys) - 1 else (ry + main_row_ys[r_i + 1]) / 2.0
                    r_cs = [c for c in body_cs if r_top <= c['y0'] <= r_bot]
                    r_hs = [h for h in band_hs if r_top <= h[1] <= r_bot]
                    r_vs = [v for v in band_vs if v[1] <= r_bot and v[2] >= r_top]
                    r_md = reconstruct_single_eq_band(r_cs, r_hs, r_vs, ry)
                    r_body = r_md.replace('$$', '').strip()
                    if '=' in r_body:
                        r_body = r_body.replace('=', '&=', 1)
                    else:
                        r_body = '&\\quad ' + r_body
                    row_latex_list.append(r_body)
                joined_rows = " \\\\\n".join(row_latex_list)
                if eq_num:
                    eq_md = f"$$\n\\begin{{aligned}}\n{joined_rows}\n\\end{{aligned}} \\tag{{{eq_num}}}\n$$"
                else:
                    eq_md = f"$$\n\\begin{{aligned}}\n{joined_rows}\n\\end{{aligned}}\n$$"
            events.append((ty, top_bound, bot_bound, 'equation', eq_md))
            prev_eq_y1 = bot_bound

        # 4. Remaining prose and section headings
        prose_chars = [c for c in all_chars if not any(ev[1] <= c['y0'] <= ev[2] for ev in events)]
        base_cs = [c for c in prose_chars if c['size'] >= 8.5 and c['c'].strip()]
        base_cs.sort(key=lambda c: (c['y0'], c['x0']))
        line_clusters = []
        for c in base_cs:
            cy0 = c['y0']
            placed = False
            for cl in line_clusters:
                if abs(cy0 - cl['y0']) <= 3.8:
                    cl['base_ys'].append(cy0)
                    cl['y0'] = sum(cl['base_ys']) / len(cl['base_ys'])
                    cl['chars'].append(c)
                    placed = True
                    break
            if not placed:
                line_clusters.append({'y0': cy0, 'base_ys': [cy0], 'chars': [c]})

        other_cs = [c for c in prose_chars if not (c['size'] >= 8.5 and c['c'].strip()) and c['c'].strip()]
        lvl1_scripts = []
        for c in other_cs:
            if c['size'] >= 6.4 or c['c'] in {'′', "'"}:
                cy0 = c['y0']
                best_cl = None
                best_dist = 999.0
                for cl in line_clusters:
                    dy = cy0 - cl['y0']
                    if -4.2 <= dy <= 9.2:
                        dist = abs(dy - 1.0)
                        if dist < best_dist:
                            best_dist = dist
                            best_cl = cl
                if best_cl is not None:
                    best_cl['chars'].append(c)
                    lvl1_scripts.append((c, best_cl))

        for c in other_cs:
            if not (c['size'] >= 6.4 or c['c'] in {'′', "'"}):
                cy0 = c['y0']
                cx0 = c['x0']
                best_cl = None
                best_dist = 999.0
                for p_c, p_cl in lvl1_scripts:
                    if p_c['x0'] - 1.5 <= cx0 <= p_c['x1'] + 6.5 and abs(cy0 - p_c['y0']) <= 5.0:
                        dist = abs(cy0 - p_c['y0']) + 0.2 * max(0.0, cx0 - p_c['x1'])
                        if dist < best_dist:
                            best_dist = dist
                            best_cl = p_cl
                if best_cl is None:
                    for cl in line_clusters:
                        dy = cy0 - cl['y0']
                        if -4.5 <= dy <= 7.5:
                            dist = abs(dy - 1.5)
                            if dist < best_dist:
                                best_dist = dist
                                best_cl = cl
                if best_cl is not None:
                    best_cl['chars'].append(c)

        para_buf = []
        para_y0 = None
        last_ly0 = None
        for cl in line_clusters:
            by0 = cl['y0']
            cl_cs = [c for c in cl['chars'] if c['c'].strip()]
            if not cl_cs:
                continue
            min_x0 = min(c['x0'] for c in cl_cs)
            max_x1 = max(c['x1'] for c in cl_cs)
            max_sz = max(c['size'] for c in cl_cs)
            alphas = [c for c in cl_cs if c['c'].isalpha()]
            is_bold = bool(alphas) and sum(1 for c in alphas if 'Bold' in c['font'] or 'Medi' in c['font']) >= 0.8 * len(alphas) and max_sz >= 9.5

            # Reconstruct line text with smart_chars_to_latex logic for scripts, preserving prose spacing
            cl_cs.sort(key=lambda c: c['x0'])
            tokens = []
            i = 0
            while i < len(cl_cs):
                c = cl_cs[i]
                if c['size'] < 8.5 or c['c'] in {'′', "'"}:
                    j = i
                    sub_c, sup_c = [], []
                    while j < len(cl_cs) and (cl_cs[j]['size'] < 8.5 or cl_cs[j]['c'] in {'′', "'"}):
                        cj = cl_cs[j]
                        if j > i and cj['x0'] - cl_cs[j-1]['x1'] > 4.5:
                            break
                        if cj['c'] in {'′', "'"}:
                            r_j = 'sup'
                        elif cj['size'] < 6.4 and (sub_c or sup_c):
                            sub1 = [x for x in sub_c if x['size'] >= 6.4]
                            sup1 = [x for x in sup_c if x['size'] >= 6.4]
                            if sub1 and not sup1:
                                r_j = 'sub'
                            elif sup1 and not sub1:
                                r_j = 'sup'
                            elif sub1 and sup1:
                                sub_y = sum(x['y0'] for x in sub1) / len(sub1)
                                sup_y = sum(x['y0'] for x in sup1) / len(sup1)
                                r_j = 'sub' if abs(cj['y0'] - sub_y) <= abs(cj['y0'] - sup_y) else 'sup'
                            else:
                                r_j = 'sub' if (cj['y0'] - by0 > 1.8) else 'sup'
                        else:
                            r_j = 'sub' if (cj['y0'] - by0 > 1.8) else 'sup'
                        if r_j == 'sub':
                            sub_c.append(cj)
                        else:
                            sup_c.append(cj)
                        j += 1
                    if sub_c:
                        tokens.append("_{" + format_script_group(sub_c) + "}")
                    if sup_c:
                        tokens.append("^{" + format_script_group(sup_c) + "}")
                    i = j
                else:
                    if i > 0:
                        prev_x1 = max(x['x1'] for x in cl_cs[:i])
                        gap_thr = 0.6 if cl_cs[i-1]['size'] < 8.5 else 1.05
                        if c['x0'] - prev_x1 > gap_thr:
                            tokens.append(' ')
                    tokens.append(map_char_smart(c['c']))
                    i += 1
            raw_line = join_latex_tokens(tokens).replace("^{'}", "'")

            # Skip standalone page numbers
            if re.match(r'^\d{1,3}$', raw_line.strip()):
                continue

            # Check if section heading
            is_sec_num = bool(re.match(r'^(\d+|[A-C])\.\d+\b', raw_line)) and not in_problems
            is_special_hdr = raw_line.strip().upper() in ['PROBLEMS', 'PROBLEM', 'NOTATION', 'REFERENCES', 'GENERAL REFERENCES'] or bool(re.match(r'^PART\s+[A-D]\b', raw_line, re.I))
            is_cont_hdr = bool(is_bold and events and events[-1][3] == 'heading' and last_ly0 is not None and by0 - last_ly0 <= 15.0 and not in_problems)
            if is_special_hdr or (is_bold and (is_sec_num or is_cont_hdr)):
                if para_buf:
                    events.append((para_y0, para_y0, last_ly0, 'prose', " ".join(para_buf)))
                    para_buf = []
                if is_cont_hdr and not is_sec_num and not is_special_hdr:
                    prev_ev = events[-1]
                    events[-1] = (prev_ev[0], prev_ev[1], by0, 'heading', prev_ev[4] + " " + raw_line)
                    last_ly0 = by0
                    continue
                if raw_line.upper() == 'NOTATION':
                    in_notation = True
                    in_problems = False
                elif raw_line.upper() in ['PROBLEMS', 'PROBLEM']:
                    in_problems = True
                    in_notation = False
                elif raw_line.upper() in ['REFERENCES', 'GENERAL REFERENCES'] or re.match(r'^PART\s+[A-D]\b', raw_line, re.I):
                    in_notation = False
                    in_problems = False
                level = "###" if re.match(r'^(\d+|[A-C])\.\d+\.\d+\b', raw_line) else "##"
                events.append((by0, by0, by0, 'heading', f"{level} {raw_line}"))
                last_ly0 = by0
                continue

            # In NOTATION section: each line is a separate bullet item "- $symbol$ : description, $unit$"
            if in_notation:
                if para_buf:
                    events.append((para_y0, para_y0, last_ly0, 'prose', " ".join(para_buf)))
                    para_buf = []
                # Split symbol at first gap or first word
                not_line = wrap_inline_math_smart(raw_line)
                # Protect trailing unit after last comma in NOTATION item
                if ',' in not_line:
                    pre_c, post_c = not_line.rsplit(',', 1)
                    post_s = post_c.strip()
                    if post_s and '$' not in post_s and len(post_s) <= 22 and not re.search(r'\b(or|see|and|in|for|with|equation|section|chapter)\b', post_s, re.I):
                        not_line = f"{pre_c}, $\\text{{{post_s}}}$"
                events.append((by0, by0, by0, 'prose', f"- {not_line}"))
                last_ly0 = by0
                continue

            prev_ended = True
            if para_buf:
                last_s = para_buf[-1].strip()
                prev_ended = bool(re.search(r'[.:?!;]["”\')\]]*(?:\^\{\[?\d+(?:,\s*\d+)*\]?\}|\[\d+(?:,\s*\d+)*\]|\$)*$', last_s))
            starts_list = bool(re.match(r'^(?:(\d+|[A-C])\.\d+\b|\d{1,2}\.|\([a-z0-9]+\)|[a-z]\.)\s+(?=[A-Z($"\'])', raw_line))
            is_new_para = ((min_x0 > 55.0 and (prev_ended or starts_list)) or
                           starts_list or
                           (last_ly0 is not None and by0 - last_ly0 > 16.5))
            if last_ly0 is not None and any(last_ly0 < ev[0] < by0 for ev in events):
                is_new_para = True

            wrapped_line = wrap_inline_math_smart(raw_line)
            if is_new_para and para_buf:
                events.append((para_y0, para_y0, last_ly0, 'prose', " ".join(para_buf)))
                para_buf = [wrapped_line]
                para_y0 = by0
            else:
                if not para_buf:
                    para_y0 = by0
                if para_buf and para_buf[-1].endswith('-') and not para_buf[-1].endswith('$-'):
                    para_buf[-1] = para_buf[-1][:-1] + wrapped_line
                else:
                    para_buf.append(wrapped_line)
            last_ly0 = by0

        if para_buf:
            events.append((para_y0, para_y0, last_ly0, 'prose', " ".join(para_buf)))

        events.sort(key=lambda ev: ev[0])
        for _, _, _, ev_type, content in events:
            md_items.append(content + "\n")

    full_md = merge_broken_sentences_in_md_text("\n".join(md_items))
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(full_md)
    return full_md

def compile_single_chapter_pdf(zh_md_path, pdf_out_path, typ_out_path):
    with open(zh_md_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
    polished_md = post_polish_academic_zh(md_content)
    # Remove any stray Chinese unit translation in prose if present
    polished_md = polished_md.replace('升/摩尔', r'$\text{L/mol}$').replace('摩尔/升', r'$\text{mol/L}$').replace('J/摩尔', r'$\text{J/mol}$')
    with open(zh_md_path, 'w', encoding='utf-8') as f:
        f.write(polished_md)

    typ_full = markdown_to_typst(polished_md).replace('#image("images/', '#image("/images/')
    with open(typ_out_path, 'w', encoding='utf-8') as f:
        f.write(typ_full)
    repaired_Once = set()
    for attempt in range(40):
        try:
            typst.compile(typ_out_path, output=pdf_out_path, root=".")
            break
        except Exception as e:
            if attempt == 39:
                raise
            with open(typ_out_path, 'r', encoding='utf-8') as tf:
                t_lines = tf.readlines()
            lo, hi = 1, len(t_lines)
            while lo < hi:
                mid = (lo + hi) // 2
                try:
                    typst.compile("".join(t_lines[:mid]).encode('utf-8'), root=".")
                    lo = mid + 1
                except Exception:
                    hi = mid
            ln_idx = lo - 1
            if 0 <= ln_idx < len(t_lines):
                bad_line = t_lines[ln_idx]
                print(f"  [Typst auto-repair line {ln_idx+1} ({e})] {bad_line.strip()[:80]}", flush=True)
                if ln_idx in repaired_Once:
                    # Second failure on same line: convert any $...$ on this line to plain text string inside math
                    def ultra_safe(m):
                        clean_s = m.group(1).replace('"', '').replace('\\', '')
                        return f'$"{clean_s}"$'
                    new_line = re.sub(r'\$([^\$]+)\$', ultra_safe, bad_line)
                    if new_line == bad_line:
                        new_line = "// " + bad_line
                else:
                    repaired_Once.add(ln_idx)
                    def safe_math_block(m):
                        inner = m.group(1)
                        inner = inner.replace('frac(', '"frac"(').replace('cases(', '"cases"(').replace('limits(', '"limits"(').replace('sqrt(', '"sqrt"(')
                        inner = re.sub(r'[_\^]\(', '(', inner)
                        inner = inner.replace('(', r'\(').replace(')', r'\)').replace('[', r'\[').replace(']', r'\]')
                        inner = inner.replace('&=', '=').replace('&', '').replace(' \\ ', ' ')
                        return f"${inner}$"
                    new_line = re.sub(r'\$([^\$]+)\$', safe_math_block, bad_line)
                    if new_line == bad_line:
                        new_line = "// " + bad_line
                t_lines[ln_idx] = new_line
                with open(typ_out_path, 'w', encoding='utf-8') as tf:
                    tf.writelines(t_lines)
            else:
                raise
    return os.path.getsize(pdf_out_path)

def merge_and_compile_full_book():
    en_parts = []
    zh_parts = []
    for ch_id, pdf_id, ch_num_str, title_en, title_zh, p_start, p_end in CHAPTERS_META:
        with open(f"extracted_en/{ch_id}_en.md", 'r', encoding='utf-8') as f:
            en_parts.append(f.read().strip())
        with open(f"translated_zh/{ch_id}_zh.md", 'r', encoding='utf-8') as f:
            zh_parts.append(f.read().strip())

    with open('book_en.md', 'w', encoding='utf-8') as f:
        f.write('\n\n'.join(en_parts) + '\n')
    with open('book_zh.md', 'w', encoding='utf-8') as f:
        f.write('\n\n'.join(zh_parts) + '\n')
    print(f"Merged {len(en_parts)} chapters into book_en.md ({os.path.getsize('book_en.md')/1024:.1f} KB) and book_zh.md ({os.path.getsize('book_zh.md')/1024:.1f} KB).", flush=True)

    marker = '#outline(title: [目 录 (Contents)], indent: 1.5em, depth: 3)\n#pagebreak()\n'
    first_typ = open('chapters_pdf/ch08_zh.typ', 'r', encoding='utf-8').read()
    idx_m = first_typ.find(marker) + len(marker)
    header_typ = first_typ[:idx_m].replace('#image("/images/', '#image("images/')

    body_typs = []
    for ch_id, pdf_id, ch_num_str, title_en, title_zh, p_start, p_end in CHAPTERS_META:
        t_str = open(f"chapters_pdf/{pdf_id}_zh.typ", 'r', encoding='utf-8').read()
        pos = t_str.find(marker)
        b_str = t_str[pos + len(marker):].strip() if pos != -1 else t_str.strip()
        b_str = b_str.replace('#image("/images/', '#image("images/')
        body_typs.append(b_str)

    full_typ = header_typ + '\n\n#pagebreak()\n\n'.join(body_typs) + '\n'
    with open('book_zh.typ', 'w', encoding='utf-8') as f:
        f.write(full_typ)

    typst.compile('book_zh.typ', output='book_zh.pdf', root='.')
    import fitz
    doc_zh = fitz.open('book_zh.pdf')
    print(f"Compiled unified book_zh.pdf: {os.path.getsize('book_zh.pdf')/(1024*1024):.2f} MB, {len(doc_zh)} pages!", flush=True)

if __name__ == '__main__':
    target_arg = sys.argv[1] if len(sys.argv) > 1 else "all"
    force_rebuild = target_arg.startswith("rebuild")
    if force_rebuild:
        from stage3_translate_validate import apply_post_glossary
        if os.path.exists("electrochemistry_glossary.json"):
            with open("electrochemistry_glossary.json", "r", encoding="utf-8") as gf:
                g_txt = gf.read()
            g_txt = apply_post_glossary(g_txt)
            with open("electrochemistry_glossary.json", "w", encoding="utf-8") as gf:
                gf.write(g_txt)
        tm_path = "translated_zh/para_tm.json"
        if os.path.exists(tm_path):
            with open(tm_path, "r", encoding="utf-8") as tf:
                tm_data = json.load(tf)
            cleaned_tm = {}
            for k, v in tm_data.items():
                if "cell\\int" in k or "equilib\\int" in k or "1 $+$ d ln" in k or "\\int_{r}" in k:
                    continue
                cleaned_tm[k] = apply_post_glossary(v)
            with open(tm_path, "w", encoding="utf-8") as tf:
                json.dump(cleaned_tm, tf, ensure_ascii=False, indent=1)
    if target_arg == "merge":
        merge_and_compile_full_book()
        sys.exit(0)
    if target_arg == "polish_all":
        from stage3_translate_validate import apply_post_glossary, translate_chapter
        tm_path = "translated_zh/para_tm.json"
        if os.path.exists(tm_path):
            with open(tm_path, "r", encoding="utf-8") as f:
                tm = json.load(f)
            new_tm = {}
            dropped = 0
            for k, v in tm.items():
                if "EQT" in v.upper():
                    dropped += 1
                    continue
                new_tm[k] = apply_post_glossary(v)
            with open(tm_path, "w", encoding="utf-8") as f:
                json.dump(new_tm, f, ensure_ascii=False, indent=1)
            print(f"Cleaned para_tm.json, dropped EQT entries: {dropped}", flush=True)
        import stage3_translate_validate
        stage3_translate_validate.PARA_TM = new_tm
        for ch_id, pdf_id, ch_num_str, title_en, title_zh, p_start, p_end in CHAPTERS_META:
            en_path = f"extracted_en/{ch_id}_en.md"
            zh_path = f"translated_zh/{ch_id}_zh.md"
            pdf_path = f"chapters_pdf/{pdf_id}_zh.pdf"
            typ_path = f"chapters_pdf/{pdf_id}_zh.typ"
            with open(zh_path, "r", encoding="utf-8") as f:
                old_zh = f.read()
            new_zh = apply_post_glossary(old_zh)
            if ch_id in ("ch1", "ch2") or "EQT" in new_zh.upper():
                print(f"[{ch_id}] Re-translating & compiling {pdf_path} ...", flush=True)
                new_zh, qa_res = translate_chapter(en_path, zh_path, f"Chapter {ch_num_str}")
                qa_file = "translated_zh/qa_report.json"
                if os.path.exists(qa_file):
                    with open(qa_file, "r", encoding="utf-8") as qf:
                        all_qa = json.load(qf)
                    all_qa[f"Chapter {ch_num_str}"] = qa_res
                    with open(qa_file, "w", encoding="utf-8") as qf:
                        json.dump(all_qa, qf, ensure_ascii=False, indent=2)
                compile_single_chapter_pdf(zh_path, pdf_path, typ_path)
            elif new_zh != old_zh:
                print(f"[{ch_id}] Updated post-glossary, recompiling {pdf_path} ...", flush=True)
                with open(zh_path, "w", encoding="utf-8") as f:
                    f.write(new_zh)
                compile_single_chapter_pdf(zh_path, pdf_path, typ_path)
        merge_and_compile_full_book()
        sys.exit(0)
    for ch_id, pdf_id, ch_num_str, title_en, title_zh, p_start, p_end in CHAPTERS_META:
        if target_arg == "ch1_to_ch4" and ch_id not in ("ch1", "ch2", "ch3", "ch4"):
            continue
        elif target_arg == "rebuild_ch2_ch4" and ch_id not in ("ch2", "ch4"):
            continue
        elif target_arg == "rebuild_4_and_merge" and ch_id not in ("ch8", "ch15", "ch17", "appB"):
            continue
        elif target_arg not in ("all", "rebuild_all", "ch1_to_ch4", "rebuild_ch2_ch4", "rebuild_4_and_merge") and ch_id != target_arg.replace("rebuild_", ""):
            continue

        en_path = f"extracted_en/{ch_id}_en.md"
        zh_path = f"translated_zh/{ch_id}_zh.md"
        pdf_path = f"chapters_pdf/{pdf_id}_zh.pdf"
        typ_path = f"chapters_pdf/{pdf_id}_zh.typ"

        if not force_rebuild and os.path.exists(en_path) and os.path.exists(zh_path) and os.path.exists(pdf_path):
            print(f"[{ch_id}] Already completed ({pdf_path}, {os.path.getsize(pdf_path)/1024:.1f} KB). Skipping.", flush=True)
            continue

        t0 = time.time()
        # 1. Extract or clean English Markdown
        if force_rebuild and ch_id in ("ch1", "ch2", "ch3") and os.path.exists(en_path):
            print(f"[{ch_id}] Step 1: Merging broken sentences & cleaning headings in existing {en_path} ...", flush=True)
            with open(en_path, 'r', encoding='utf-8') as f:
                old_en = f.read()
            new_en = merge_broken_sentences_in_md_text(old_en)
            with open(en_path, 'w', encoding='utf-8') as f:
                f.write(new_en)
        elif force_rebuild or not os.path.exists(en_path):
            print(f"[{ch_id}] Step 1: Extracting pages {p_start}-{p_end} -> {en_path} ...", flush=True)
            extract_chapter_smart(ch_id, ch_num_str, title_en, p_start, p_end, en_path)
        else:
            print(f"[{ch_id}] Step 1: Using existing {en_path}", flush=True)

        # 2. Translate & Validate
        if force_rebuild or not os.path.exists(zh_path):
            print(f"[{ch_id}] Step 2: Translating {en_path} -> {zh_path} ...", flush=True)
            from stage3_translate_validate import translate_chapter
            zh_md, qa_res = translate_chapter(en_path, zh_path, f"Chapter {ch_num_str}")
            # Update qa_report.json incrementally
            qa_file = "translated_zh/qa_report.json"
            all_qa = {}
            if os.path.exists(qa_file):
                try:
                    with open(qa_file, 'r', encoding='utf-8') as qf:
                        all_qa = json.load(qf)
                except Exception:
                    all_qa = {}
            all_qa[f"Chapter {ch_num_str}"] = qa_res
            with open(qa_file, 'w', encoding='utf-8') as qf:
                json.dump(all_qa, qf, ensure_ascii=False, indent=2)
        else:
            print(f"[{ch_id}] Step 2: Using existing {zh_path}", flush=True)

        # 3. Compile per-chapter PDF
        print(f"[{ch_id}] Step 3: Compiling {pdf_path} ...", flush=True)
        sz = compile_single_chapter_pdf(zh_path, pdf_path, typ_path)
        print(f"[{ch_id}] Completed {pdf_path} ({sz/1024:.1f} KB) in {time.time()-t0:.1f}s!", flush=True)

    if target_arg in ("rebuild_all", "rebuild_4_and_merge"):
        merge_and_compile_full_book()
