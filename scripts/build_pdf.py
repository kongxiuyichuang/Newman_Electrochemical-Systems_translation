# -*- coding: utf-8 -*-
"""Build the book PDF and the 27 per-chapter PDFs from the proofread manuscripts.

* book_zh_reviewed.pdf  : one cover + ONE table of contents, then all 27 chapters
                         (per-chapter covers/TOCs stripped).
* chapters_pdf/<ch>_zh.pdf : standalone chapter, each with its own cover + TOC.

usage: python build_pdf.py [--book] [--chapters] [--chapter ch7 ...]
"""
import os, re, sys, glob

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
OUT = os.path.join(ROOT, 'build')
SRC = os.path.join(ROOT, 'translated_zh')   # working copies (archive is synced from these)
sys.path.insert(0, BASE)
import stage4_compile_pdf as S
import typst

ORDER = [f'ch{i}' for i in range(1, 25)] + ['appA', 'appB', 'appC']
MARK = '#outline(title: [目 录 (Contents)], indent: 1.5em, depth: 3)'

# stage4's LaTeX->Typst converter mangles two adjacent macros such as \partial\mathbf{v}
# into a quoted string "partialbold" (v).  Repair the emitted Typst here.
_MACRO = {'partial': 'partial', 'cdot': 'dot.op', 'times': 'times',
          'nabla': 'nabla', 'rho': 'rho', 'Phi': 'Phi', 'mu': 'mu', 'kappa': 'kappa',
          'epsilon': 'epsilon', 'lambda': 'lambda', 'sigma': 'sigma', 'omega': 'omega',
          'Omega': 'Omega', 'tau': 'tau', 'theta': 'theta', 'eta': 'eta', 'phi': 'phi',
          'Gamma': 'Gamma', 'Delta': 'Delta', 'Lambda': 'Lambda'}


def _fix_matrix_envs(typ):
    """\\vmat{a & b \\\\ c & d} / \\vdet{...} arrive as  "vmat" ( a & b \\\\ c & d )
    and become Typst matrices."""
    for key, delim in (('"vmat" (', '('), ('"vdet" (', '|')):
        out, i = [], 0
        while True:
            j = typ.find(key, i)
            if j < 0:
                out.append(typ[i:])
                break
            out.append(typ[i:j])
            k = j + len(key)
            depth = 1
            while k < len(typ) and depth > 0:
                if typ[k] == '(':
                    depth += 1
                elif typ[k] == ')':
                    depth -= 1
                k += 1
            inner = typ[j + len(key):k - 1]
            rows = [r.split('&') for r in inner.split('\\\\')]
            body = '; '.join(', '.join(c.strip() for c in row) for row in rows)
            out.append('mat(delim: "' + delim + '", ' + body + ')')
            i = k
        typ = ''.join(out)
    return typ


def fix_math_artifacts(typ):
    typ = _fix_matrix_envs(typ)
    def rep(m):
        w = m.group(1)
        return (_MACRO.get(w, w) + ' bold(')
    typ = re.sub(r'"([A-Za-z]+)bold"\s*\(', rep, typ)
    # any other "xxxbold" left without parenthesis
    typ = re.sub(r'"([A-Za-z]+)bold"', lambda m: _MACRO.get(m.group(1), m.group(1)) + ' bold', typ)
    # macros that stage4 passes through but Typst spells differently
    typ = re.sub(r'(?<![A-Za-z])oint(?![A-Za-z])', 'integral.cont', typ)
    typ = re.sub(r'(?<![A-Za-z])ooint(?![A-Za-z])', 'integral.cont.double', typ)
    typ = re.sub(r'(?<![A-Za-z])iiint(?![A-Za-z])', 'integral.triple', typ)
    typ = re.sub(r'(?<![A-Za-z])iint(?![A-Za-z])', 'integral.double', typ)
    typ = re.sub(r'(?<![A-Za-z])int(?![A-Za-z])', 'integral', typ)
    # bare English words left inside math by the table converter -> quoted text
    typ = re.sub(r'\$(where|and|with|at|is|the|for|of)(?![A-Za-z])', r'$"\1"', typ)
    # accents emitted as quoted strings: "hat" (C) -> hat(C)
    for acc in ('hat', 'bar', 'vec', 'dot', 'ddot', 'overline', 'underline', 'tilde'):
        typ = re.sub(r'"' + acc + r'"\s*\(', acc + '(', typ)
    # calligraphic / blackboard / fraktur letters: \mathcal{P} -> "mathcal" (P) => cal(P)
    typ = re.sub(r'"math(?:cal|scr)"\s*\(', 'cal(', typ)
    typ = re.sub(r'"mathbb"\s*\(', 'bb(', typ)
    typ = re.sub(r'"mathfrak"\s*\(', 'frak(', typ)
    typ = re.sub(r'"mathrm"\s*\(', 'upright(', typ)
    typ = re.sub(r'"mathit"\s*\(', 'italic(', typ)
    # adjacent macros swallowed into one quoted word: "epsiloncal" (D) => epsilon cal(D)
    typ = re.sub(r'"([A-Za-z]+)cal"\s*\(',
                 lambda m: _MACRO.get(m.group(1), m.group(1)) + ' cal(', typ)
    # symbols that stage4 leaves as quoted words
    typ = typ.replace('overline (', 'overline(')
    typ = typ.replace('"dollar"', '\\$')
    typ = re.sub(r'"varsigma"', 'ς', typ)
    typ = re.sub(r'"angle"', '∠', typ)
    typ = re.sub(r'"lbrace"', 'lr(brace.l', typ)
    typ = re.sub(r'"rbrace"', 'brace.r)', typ)
    # relation symbols that stage4 leaves as quoted words
    typ = re.sub(r'"sim"', 'tilde.op', typ)
    typ = re.sub(r'"simeq"', 'tilde.eq', typ)
    typ = re.sub(r'"cong"', 'tilde.equiv', typ)
    typ = re.sub(r'"le"', 'lt.eq', typ)
    typ = re.sub(r'"ge"', 'gt.eq', typ)
    # a prime written after a grouped subscript (x_(r theta)') makes Typst print the
    # parentheses; use the Unicode prime instead (double prime first)
    typ = re.sub(r"_\(([^()']*)\)''", lambda m: '_(' + m.group(1) + ')″', typ)
    typ = re.sub(r"_\(([^()']*)\)'", lambda m: '_(' + m.group(1) + ')′', typ)
    return typ


TRANSLATOR = '锂电之路'

_HEADER_OLD = """      #grid(
        columns: (1fr, 1fr),
        align(left)[Electrochemical Systems (Fourth Edition)],
        align(right)[电化学系统（第四版·中文学术精译版）]
      )"""

_HEADER_NEW = """      #grid(
        columns: (1fr, auto, 1fr),
        align(left)[Electrochemical Systems (Fourth Edition)],
        align(center)[#text(size: 8.2pt)[译：__TRANSLATOR__]],
        align(right)[电化学系统（第四版·中文学术精译版）]
      )"""


def add_translator(typ):
    """Put the translator's name in the running head (left: English title, centre: translator,
    right: Chinese title).  Also shrinks the header font slightly so the three parts fit."""
    typ = typ.replace(_HEADER_OLD, _HEADER_NEW.replace('__TRANSLATOR__', TRANSLATOR))
    typ = typ.replace('font: ("Times New Roman", "SimSun"), size: 8.5pt, fill: luma(90)',
                      'font: ("Times New Roman", "SimSun"), size: 8.2pt, fill: luma(90)')
    return typ


def _no_indent_exercises(typ):
    """Exercise items should start flush left: a zero-height block before each one makes the
    following paragraph the first of its block, so Typst's first-line indent is not applied."""
    h = typ.find('== 习题')
    if h < 0:
        return typ
    e = typ.find('== 符号说明', h)
    if e < 0:
        e = len(typ)
    head, body, tail = typ[:h], typ[h:e], typ[e:]
    body = re.sub(r'(?m)^(\d+\.\d+) ', r'#block(height: 0pt, above: 0pt, below: 0pt)\n\1 ', body)
    return head + body + tail


def _no_indent_exercises(typ):
    """Exercise items should start flush left like the first one after the heading."""
    h = typ.find('== 习题')
    if h < 0:
        return typ
    e = typ.find('== 符号说明', h)
    if e < 0:
        e = len(typ)
    head, body, tail = typ[:h], typ[h:e], typ[e:]
    lines = body.split('\n')
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if re.match(r'^\d+\.\d+ ', ln):
            chunk = [ln]
            j = i + 1
            while j < len(lines) and lines[j].strip() != '':
                chunk.append(lines[j])
                j += 1
            out.append('#block[#set par(first-line-indent: 0em)\n' + '\n'.join(chunk) + ']')
            i = j
            continue
        out.append(ln)
        i += 1
    return head + '\n'.join(out) + tail


def _code_blocks(md):
    """@@CODE@@ ... @@ENDCODE@@ -> placeholder token; returns (md, [code,...])."""
    codes = []

    def rep(m):
        codes.append(m.group(1))
        return '@@CODEBLOCK%d@@' % (len(codes) - 1)

    md = re.sub(r'@@CODE@@\n(.*?)\n@@ENDCODE@@', rep, md, flags=re.S)
    return md, codes


def _insert_code(typ, codes):
    blocks = []
    for code in codes:
        body = (code.replace('\\', '\\\\').replace('"', '\\"')
                    .replace('\n', '\\n'))
        blocks.append('#block(width: 100%, inset: 8pt, fill: luma(247), radius: 2pt)['
                      '#set text(size: 8.2pt, font: ("Consolas", "Courier New"))\n'
                      '#raw("' + body + '", block: true)]')
    if not blocks:
        return typ
    # the markdown converter escapes the '@' signs, so accept both forms
    return re.sub(r'\\?@\\?@CODEBLOCK(\d+)\\?@\\?@',
                  lambda m: blocks[int(m.group(1))], typ)


def chapter_typ(ch):
    md = open(os.path.join(SRC, f'{ch}_zh.md'), encoding='utf-8').read()
    md = md.replace('\\left\\{', '\\lbrace').replace('\\right\\}', '\\rbrace')
    md, codes = _code_blocks(md)
    typ = fix_math_artifacts(S.markdown_to_typst(md))
    typ = _insert_code(typ, codes)
    return add_translator(_no_indent_exercises(typ))


def split_header_body(typ):
    """Return (front matter incl. cover+TOC, chapter body)."""
    i = typ.find(MARK)
    if i < 0:
        return '', typ
    j = typ.find('#pagebreak()', i)
    body = typ[j + len('#pagebreak()'):] if j >= 0 else typ[i + len(MARK):]
    return typ[:j + len('#pagebreak()')], body.lstrip('\n')


def build_book():
    front, _ = split_header_body(chapter_typ('ch1'))
    parts = []
    for ch in ORDER:
        _, body = split_header_body(chapter_typ(ch))
        body = body.replace('#image("images/', '#image("/images/')
        parts.append(body)
    # front matter images (none) keep as is; outline stays once
    full = front.replace('#image("images/', '#image("/images/') + '\n\n' \
        + '\n\n#pagebreak()\n\n'.join(parts) + '\n'
    typ_p = os.path.join(OUT, 'book_zh_reviewed.typ')
    open(typ_p, 'w', encoding='utf-8', newline='\n').write(full)
    pdf_p = os.path.join(OUT, 'book_zh_reviewed.pdf')
    typst.compile(typ_p, output=pdf_p, root=ROOT)
    import pymupdf
    n = len(pymupdf.open(pdf_p))
    print(f'BOOK ok: {pdf_p}  {os.path.getsize(pdf_p)/1048576:.2f} MB  {n} pages  TOC count={full.count("#outline")}')


def build_chapter(ch):
    typ = chapter_typ(ch).replace('#image("images/', '#image("/images/')
    d = os.path.join(OUT, 'chapters_pdf')
    os.makedirs(d, exist_ok=True)
    typ_p = os.path.join(d, f'{ch}_zh.typ')
    open(typ_p, 'w', encoding='utf-8', newline='\n').write(typ)
    pdf_p = os.path.join(d, f'{ch}_zh.pdf')
    typst.compile(typ_p, output=pdf_p, root=ROOT)
    import pymupdf
    n = len(pymupdf.open(pdf_p))
    print(f'{ch}: {n} pages, {os.path.getsize(pdf_p)/1048576:.2f} MB')


def main():
    args = sys.argv[1:]
    if '--chapter' in args:
        i = args.index('--chapter')
        for ch in args[i + 1:]:
            build_chapter(ch)
        return
    do_book = '--chapters' not in args or '--book' in args
    do_chs = '--chapters' in args
    if do_chs:
        for ch in ORDER:
            build_chapter(ch)
    if do_book and not do_chs:
        build_book()


if __name__ == '__main__':
    main()
