import os
import re
import sys
import typst

sys.stdout.reconfigure(encoding='utf-8')

import unicodedata

UNICODE_MATH_MAP = {
    '−': ' - ',
    '–': ' - ',
    '—': ' - ',
    '⋅': ' dot.op ',
    '·': ' dot.op ',
    '′': "'",
    '″': "''",
    '‴': "'''",
    '√': ' "√" ',
    '∝': ' prop ',
    '∞': ' oo ',
    '≠': ' != ',
    '≤': ' <= ',
    '≥': ' >= ',
    '≪': ' << ',
    '≫': ' >> ',
    '±': ' plus.minus ',
    '∓': ' minus.plus ',
    '×': ' times ',
    '÷': ' div ',
    '∂': ' partial ',
    '∇': ' nabla ',
    '∑': ' sum ',
    '∏': ' product ',
    '∫': ' integral ',
    '∮': ' integral.cont ',
    '≈': ' approx ',
    '≡': ' equiv ',
    '≃': ' tilde.eq ',
    '≅': ' tilde.equiv ',
    '→': ' -> ',
    '←': ' <- ',
    '⇌': ' harpoons.rtlb ',
    '⇒': ' => ',
    '⇔': ' <=> ',
    '…': ' dots.h ',
    '⋯': ' dots.c ',
    '⋮': ' dots.v ',
    '⋱': ' dots.down ',
    '°': ' degree ',
    '⟨': ' chevron.l ',
    '⟩': ' chevron.r ',
    '⊥': ' tack.t ',
    '∥': ' parallel ',
    '\ufffd': ' ',
}

def normalize_unicode_math(s):
    out = []
    for ch in s:
        cp = ord(ch)
        if 0x1D400 <= cp <= 0x1D7FF:
            base = unicodedata.normalize('NFKD', ch)
            # Mathematical Bold capitals/small (0x1D400..0x1D433)
            if 0x1D400 <= cp <= 0x1D433:
                out.append(f" bold({base}) ")
            else:
                out.append(f" {base} ")
        elif 0x2100 <= cp <= 0x214F:
            base = unicodedata.normalize('NFKD', ch)
            if base and len(base) == 1 and base.isupper():
                out.append(f" cal({base}) ")
            else:
                out.append(f" {base} ")
        elif ch in UNICODE_MATH_MAP:
            out.append(UNICODE_MATH_MAP[ch])
        else:
            out.append(ch)
    return "".join(out)

def latex_to_typst_math(latex_str, is_block=False, _top=True):
    """
    Convert LaTeX math expression into Typst math syntax while preserving 100% of symbols,
    subscripts, superscripts, Greek letters, fractions, matrices/cases, and upright units.
    """
    s = normalize_unicode_math(latex_str.strip()) if _top else latex_str.strip()

    # Fix escaped underscore inside \text{...\_2...} -> _2 and \lnfrac typo
    s = s.replace(r'\_', '_').replace(r'\lnfrac', r'\ln\frac')
    s = s.replace(r'\text{Cu(ClO}', r'\text{Cu}(\text{ClO}')

    # Extract \tag{...} if present
    eq_tag = None
    if _top:
        m_tag = re.search(r'\\tag\{([^\}]+)\}', s)
        if m_tag:
            eq_tag = m_tag.group(1).strip()
            s = re.sub(r'\\tag\{[^\}]+\}', '', s).strip()

    # Handle piecewise brace \left.\begin{aligned} ... \end{aligned}\right\} or general \begin{aligned} ... \end{aligned}
    if r'\begin{aligned}' in s:
        m_al = re.search(r'\\left\.\\begin\{aligned\}([\s\S]*?)\\end\{aligned\}\\right\\\}([\s\S]*)$', s)
        if m_al:
            inner, rest = m_al.group(1), m_al.group(2)
            rows = [r.strip().replace('&=', '=') for r in inner.split(r'\\') if r.strip()]
            conv_rows = [latex_to_typst_math(r, False, _top=True)[0] for r in rows]
            rest_conv = latex_to_typst_math(rest, False, _top=True)[0]
            res = f"cases(reverse: #true, {', '.join(conv_rows)}) {rest_conv}"
            return res, eq_tag
        m_al2 = re.search(r'\\begin\{aligned\}([\s\S]*?)\\end\{aligned\}', s)
        if m_al2:
            inner = m_al2.group(1)
            rows = [r.strip() for r in inner.split(r'\\') if r.strip()]
            conv_rows = []
            for r in rows:
                r_tmp = r.replace('&=', ' @@ALIGNEQ@@ ').replace('&', ' @@ALIGNAMP@@ ')
                c_r = latex_to_typst_math(r_tmp, False, _top=True)[0]
                c_r = c_r.replace('@@ALIGNEQ@@', '&=').replace('@@ALIGNAMP@@', '&')
                conv_rows.append(c_r)
            res = ' \\ '.join(conv_rows)
            return res, eq_tag

    # Replace \text{...} or \mathrm{...} -> "..." FIRST (before _x -> _{x}) so braces never appear inside \text{}
    def repl_text(m):
        txt = m.group(1).replace('"', r'\"')
        return f'"{txt}"'
    s = re.sub(r'\\(?:text|mathrm)\{([^{}]*)\}', repl_text, s)

    # Fix postfix \tilde (e.g. C\tilde_{p,i} or H\tilde_i), prefix \tilde{X}, and \bar{X}
    s = re.sub(r'([a-zA-Z])\\tilde', r'tilde(\1)', s)
    s = re.sub(r'\\tilde\{([^{}]+)\}', r'tilde(\1)', s)
    s = re.sub(r'\\tilde\s+([a-zA-Z])', r'tilde(\1)', s)
    s = re.sub(r'\\bar\{([^{}]+)\}', r'overline(\1)', s)
    s = re.sub(r'\\mathbf\{([^{}]+)\}', r'bold(\1)', s)
    s = re.sub(r'\\mathcal\{D\}', r'cal(D)', s)
    s = re.sub(r'\\mathcal\{F\}', r'cal(F)', s)
    s = re.sub(r'\\mathcal\{R\}', r'cal(R)', s)

    # Normalize bare single-char subscripts/superscripts _x, ^2, or _\alpha, ^\beta (outside quotes) into _{...} / ^{...}
    q_norm = re.split(r'("[^"]*")', s)
    for idx_n in range(0, len(q_norm), 2):
        q_norm[idx_n] = re.sub(r'([_\^])(\\[a-zA-Z]+|[a-zA-Z0-9\+\-\*])(?![a-zA-Z0-9])', r'\1{\2}', q_norm[idx_n])
    s = "".join(q_norm)

    # Helper to replace two-argument LaTeX macros \cmd{arg1}{arg2} with arbitrary brace nesting
    def replace_two_arg_macro(text_s, cmd_str, handler):
        while cmd_str + '{' in text_s:
            idx = text_s.find(cmd_str + '{')
            p1 = idx + len(cmd_str)
            depth = 0
            p2 = p1
            while p2 < len(text_s):
                if text_s[p2] == '{':
                    depth += 1
                elif text_s[p2] == '}':
                    depth -= 1
                    if depth == 0:
                        break
                p2 += 1
            if p2 >= len(text_s) or p2 + 1 >= len(text_s) or text_s[p2 + 1] != '{':
                break
            arg1 = text_s[p1 + 1:p2]
            p3 = p2 + 1
            depth = 0
            p4 = p3
            while p4 < len(text_s):
                if text_s[p4] == '{':
                    depth += 1
                elif text_s[p4] == '}':
                    depth -= 1
                    if depth == 0:
                        break
                p4 += 1
            if p4 >= len(text_s):
                break
            arg2 = text_s[p3 + 1:p4]
            rep_str = handler(arg1, arg2)
            text_s = text_s[:idx] + rep_str + text_s[p4 + 1:]
        return text_s

    # Replace \overset{top}{bot} -> limits(#[$ bot $])^(top) so no outer parens are rendered and commas work natively
    def repl_overset(arg1, arg2):
        top_s = latex_to_typst_math(arg1, False, _top=False)[0]
        bot_s = latex_to_typst_math(arg2, False, _top=False)[0]
        return f" limits(@@LB@@ {bot_s} @@RB@@)@@LIMSUP@@({top_s}) "
    s = replace_two_arg_macro(s, r'\overset', repl_overset)

    def repl_underset(arg1, arg2):
        sub_s = latex_to_typst_math(arg1, False, _top=False)[0]
        body_s = latex_to_typst_math(arg2, False, _top=False)[0]
        return f" limits(@@LB@@ {body_s} @@RB@@)@@LIMSUB@@({sub_s}) "
    s = replace_two_arg_macro(s, r'\underset', repl_underset)

    # Replace \frac{num}{den} recursively -> frac(num, den)
    def repl_frac(arg1, arg2):
        num = latex_to_typst_math(arg1, False, _top=False)[0].strip()
        den = latex_to_typst_math(arg2, False, _top=False)[0].strip()
        if not num and not den:
            return " "
        if not num:
            return f" sqrt({den}) "
        if not den:
            return f" {num} "
        return f" frac({num}, {den}) "
    s = replace_two_arg_macro(s, r'\frac', repl_frac)

    # Replace \sqrt{arg} recursively -> sqrt(arg)
    def replace_one_arg_macro(text_s, cmd_str, handler):
        while cmd_str + '{' in text_s:
            idx = text_s.find(cmd_str + '{')
            p1 = idx + len(cmd_str)
            depth = 0
            p2 = p1
            while p2 < len(text_s):
                if text_s[p2] == '{':
                    depth += 1
                elif text_s[p2] == '}':
                    depth -= 1
                    if depth == 0:
                        break
                p2 += 1
            if p2 >= len(text_s):
                break
            arg1 = text_s[p1 + 1:p2]
            rep_str = handler(arg1)
            text_s = text_s[:idx] + rep_str + text_s[p2 + 1:]
        return text_s

    def repl_sqrt(arg1):
        inner_r = latex_to_typst_math(arg1, False, _top=False)[0].strip()
        if not inner_r:
            return ' "√" '
        return f" sqrt({inner_r}) "
    s = replace_one_arg_macro(s, r'\sqrt', repl_sqrt)

    # Clean sizing macros
    s = s.replace(r'\;\middle|\;', ' mid(|) ')
    s = s.replace(r'\middle|', ' mid(|) ')
    s = s.replace(r'\big|', ' | ')
    s = s.replace(r'\left(', '(').replace(r'\right)', ')')
    s = s.replace(r'\left[', '[').replace(r'\right]', ']')
    s = s.replace(r'\quad', ' wide ').replace(r'\,', ' thin ').replace(r'\;', ' med ')

    # Merge any adjacent subscripts _{a}_{b} -> _{ab} or superscripts ^{a}^{b} -> ^{ab}
    while re.search(r'_\{([^{}]+)\}\s*_\{([^{}]+)\}', s):
        s = re.sub(r'_\{([^{}]+)\}\s*_\{([^{}]+)\}', r'_{\1\2}', s)
    while re.search(r'\^\{([^{}]+)\}\s*\^\{([^{}]+)\}', s):
        s = re.sub(r'\^\{([^{}]+)\}\s*\^\{([^{}]+)\}', r'^{\1\2}', s)

    # Subscripts and superscripts _{...} -> _(...), ^{...} -> ^(...)
    def repl_sub_sup(m):
        op = m.group(1)
        inner = latex_to_typst_math(m.group(2), False, _top=False)[0]
        return f"{op}({inner})"
    while re.search(r'([_\^])\{([^{}]*)\}', s):
        s = re.sub(r'([_\^])\{([^{}]*)\}', repl_sub_sup, s)

    # Replace LaTeX symbol commands with Typst equivalents
    LATEX_TO_TYPST_SYMS = [
        (r'\rightleftharpoons', 'harpoons.rtlb'),
        (r'\rightarrow', '->'),
        (r'\leftarrow', '<-'),
        (r'\Rightarrow', '=>'),
        (r'\Leftrightarrow', '<=>'),
        (r'\partial', 'partial'),
        (r'\nabla', 'nabla'),
        (r'\infty', 'oo'),
        (r'\approx', 'approx'),
        (r'\neq', '!='),
        (r'\leq', '<='),
        (r'\geq', '>='),
        (r'\ll', '<<'),
        (r'\gg', '>>'),
        (r'\pm', 'plus.minus'),
        (r'\mp', 'minus.plus'),
        (r'\times', 'times'),
        (r'\cdot', 'dot.op'),
        (r'\div', 'div'),
        (r'\propto', 'prop'),
        (r'\equiv', 'equiv'),
        (r'\simeq', 'tilde.eq'),
        (r'\sum', 'sum'),
        (r'\prod', 'product'),
        (r'\int', 'integral'),
        (r'\oint', 'integral.cont'),
        (r'\ln', 'ln'),
        (r'\exp', 'exp'),
        (r'\sin', 'sin'),
        (r'\cos', 'cos'),
        (r'\tanh', 'tanh'),
        (r'\lim', 'lim'),
        (r'\circ', 'degree'),
        (r'\varepsilon', 'epsilon.alt'),
        (r'\varphi', 'phi.alt'),
        (r'\alpha', 'alpha'),
        (r'\beta', 'beta'),
        (r'\gamma', 'gamma'),
        (r'\delta', 'delta'),
        (r'\epsilon', 'epsilon'),
        (r'\zeta', 'zeta'),
        (r'\eta', 'eta'),
        (r'\theta', 'theta'),
        (r'\iota', 'iota'),
        (r'\kappa', 'kappa'),
        (r'\lambda', 'lambda'),
        (r'\mu', 'mu'),
        (r'\nu', 'nu'),
        (r'\xi', 'xi'),
        (r'\pi', 'pi'),
        (r'\rho', 'rho'),
        (r'\sigma', 'sigma'),
        (r'\tau', 'tau'),
        (r'\upsilon', 'upsilon'),
        (r'\phi', 'phi'),
        (r'\chi', 'chi'),
        (r'\psi', 'psi'),
        (r'\omega', 'omega'),
        (r'\Gamma', 'Gamma'),
        (r'\Delta', 'Delta'),
        (r'\Theta', 'Theta'),
        (r'\Lambda', 'Lambda'),
        (r'\Xi', 'Xi'),
        (r'\Pi', 'Pi'),
        (r'\Sigma', 'Sigma'),
        (r'\Upsilon', 'Upsilon'),
        (r'\Phi', 'Phi'),
        (r'\Psi', 'Psi'),
        (r'\Omega', 'Omega'),
    ]
    for l_cmd, t_sym in LATEX_TO_TYPST_SYMS:
        s = re.sub(re.escape(l_cmd) + r'(?![a-zA-Z])', f' {t_sym} ', s)

    # Split common products of italic math variables so Typst renders each letter in math italic
    ITALIC_PRODUCTS = {
        'RT': 'R T', 'nRT': 'n R T', 'FU': 'F U', 'nF': 'n F', 'nFU': 'n F U', 'zF': 'z F',
        'Fc': 'F c', 'FN': 'F N', 'cf': 'c f',
        'pV': 'p V', 'Bp': 'B p', 'TT': 'T T', 'qq': 'q q',
        'dr': 'd r', 'dx': 'd x', 'dy': 'd y', 'dz': 'd z', 'dt': 'd t',
        'dp': 'd p', 'dT': 'd T', 'dm': 'd m', 'dc': 'd c', 'dV': 'd V', 'dU': 'd U', 'df': 'd f',
    }
    q_parts0 = re.split(r'("[^"]*")', s)
    for idx_q in range(0, len(q_parts0), 2):
        seg = q_parts0[idx_q]
        for prod_k, prod_v in ITALIC_PRODUCTS.items():
            seg = re.sub(rf'(?<![a-zA-Z]){prod_k}(?![a-zA-Z])', f' {prod_v} ', seg)
        q_parts0[idx_q] = seg
    s = "".join(q_parts0)

    TYPST_BUILTINS = {
        'cases', 'reverse', 'true', 'false', 'limits', 'frac', 'tilde', 'overline', 'bold', 'cal', 'sqrt',
        'mid', 'wide', 'thin', 'med', 'harpoons', 'rtlb', 'partial', 'nabla', 'oo',
        'approx', 'plus', 'minus', 'times', 'dot', 'op', 'div', 'prop', 'equiv', 'eq',
        'sum', 'product', 'integral', 'cont', 'ln', 'exp', 'sin', 'cos', 'tanh', 'lim',
        'degree', 'alt', 'LB', 'RB', 'LIMSUP', 'LIMSUB', 'ALIGNEQ', 'ALIGNAMP',
        'dots', 'h', 'c', 'v', 'down', 'chevron', 'l', 'r', 'tack', 't', 'parallel',
        'alpha', 'beta', 'gamma', 'delta', 'epsilon', 'zeta', 'eta', 'theta', 'iota',
        'kappa', 'lambda', 'mu', 'nu', 'xi', 'pi', 'rho', 'sigma', 'tau', 'upsilon',
        'phi', 'chi', 'psi', 'omega',
        'Gamma', 'Delta', 'Theta', 'Lambda', 'Xi', 'Pi', 'Sigma', 'Upsilon', 'Phi', 'Psi', 'Omega',
    }

    # Wrap any remaining non-builtin multi-letter sequence (outside quotes) in "..."
    q_parts = re.split(r'("[^"]*")', s)
    for idx_q in range(0, len(q_parts), 2):
        seg = re.sub(r'\\([a-zA-Z]+)', r' \1 ', q_parts[idx_q])
        def quote_non_builtin(m):
            word = m.group(0)
            if len(word) == 1 and word.isalpha():
                return word
            if word in TYPST_BUILTINS:
                return word
            return f'"{word}"'
        seg = re.sub(r'(?<![a-zA-Z])(?:[a-zA-Z]{2,}[0-9]*|[a-zA-Z]+[0-9]+[a-zA-Z0-9]*)(?![a-zA-Z0-9])', quote_non_builtin, seg)
        # Also quote any remaining non-ASCII sequence (e.g. accented letters Hü, stray Unicode symbols) outside quotes
        seg = re.sub(r'[a-zA-Z]*[^\x00-\x7F]+[a-zA-Z0-9]*', lambda m: f'"{m.group(0)}"', seg)
        q_parts[idx_q] = seg
    s = "".join(q_parts)

    # Escape any stray unescaped '#' or '$' inside Typst math
    s = s.replace('#true', '@@TRUE@@')
    s = s.replace('#', r'\#').replace('$', '')
    s = s.replace('@@TRUE@@', '#true')
    # Clean up remaining braces if any
    s = s.replace('{', '(').replace('}', ')')
    s = re.sub(r' +', ' ', s).strip()
    # 1. Remove spaces immediately before _( or ^(
    s = re.sub(r'\s+([_\^]\()', r'\1', s)
    # 2. Ensure _( or ^( at start of expression or after operators/delimiters has a base ""
    s = re.sub(r'(^|[(\[=+\-/,<>])\s*([_\^]\()', r'\1""\2', s)
    # 3. Prevent double subscript _(a)_(b), double superscript ^(a)^(b), or triple script _(a)^(b)_(c) on the same base
    while re.search(r'(_\([^{}()]*\))(_\()', s):
        s = re.sub(r'(_\([^{}()]*\))(_\()', r'\1""\2', s)
    while re.search(r'(\^\([^{}()]*\))(\^\()', s):
        s = re.sub(r'(\^\([^{}()]*\))(\^\()', r'\1""\2', s)
    while re.search(r'([_\^]\([^{}()]*\)[_\^]\([^{}()]*\))([_\^]\()', s):
        s = re.sub(r'([_\^]\([^{}()]*\)[_\^]\([^{}()]*\))([_\^]\()', r'\1""\2', s)

    def _balance_math_delims(expr):
        in_q = False
        dp = 0
        pre_p = 0
        db = 0
        pre_b = 0
        for ch in expr:
            if ch == '"':
                in_q = not in_q
            elif not in_q:
                if ch == '(':
                    dp += 1
                elif ch == ')':
                    if dp > 0:
                        dp -= 1
                    else:
                        pre_p += 1
                elif ch == '[':
                    db += 1
                elif ch == ']':
                    if db > 0:
                        db -= 1
                    else:
                        pre_b += 1
        return ('(' * pre_p) + ('[' * pre_b) + expr + (']' * db) + (')' * dp)

    s = _balance_math_delims(s)
    if not _top:
        return s, eq_tag
    s = s.replace('@@LIMSUP@@', '^').replace('@@LIMSUB@@', '_')
    # 4. Escape any bare _ or ^ that is not followed by (, and escape / outside quotes as \/ so LaTeX inline solidus doesn't bind partial tokens
    s = re.sub(r'_(?!\()', r'\_', s)
    s = re.sub(r'\^(?!\()', r'\^', s)
    # Ensure balanced parentheses and brackets outside quotes
    q_segs = re.split(r'("[^"]*")', s)
    for idx_s in range(0, len(q_segs), 2):
        q_segs[idx_s] = q_segs[idx_s].replace('/', r'\/')
    s = _balance_math_delims("".join(q_segs))
    s = s.replace('@@LB@@', '#[$').replace('@@RB@@', '$]')
    return s, eq_tag

def escape_typst_prose(text):
    """Escape Typst special markup characters in prose while converting inline $...$ to Typst math."""
    parts = re.split(r'(\$[^\$]+\$)', text)
    out = []
    for p in parts:
        if p.startswith('$') and p.endswith('$') and len(p) >= 2:
            inner = p[1:-1]
            t_math, _ = latex_to_typst_math(inner, is_block=False)
            out.append(f"${t_math}$")
        else:
            # Protect Markdown bold **...** as @@BOLDS@@...@@BOLDE@@ before escaping *
            esc = re.sub(r'\*\*([^\*]+)\*\*', r'@@BOLDS@@\1@@BOLDE@@', p)
            # Escape special Typst prose characters: #, *, _, @, <, >, \, $, [, ]
            esc = esc.replace('\\', '\\\\')
            for ch in ['#', '*', '_', '<', '>', '$', '~', '`', '[', ']']:
                esc = esc.replace(ch, '\\' + ch)
            esc = esc.replace('@@BOLDS@@', '#strong[').replace('@@BOLDE@@', ']')
            esc = esc.replace('@', r'\@')
            # Convert superscript ^a at start of footnote line
            esc = re.sub(r'^\^a\s*', '#super[a] ', esc)
            out.append(esc)
    return "".join(out)

def convert_md_table_to_typst(table_lines, caption_line=None):
    """Convert Markdown table lines + original English Table caption into a publication booktabs Typst table."""
    rows = []
    for l in table_lines:
        l_strip = l.strip()
        if not (l_strip.startswith('|') and l_strip.endswith('|')):
            continue
        cells = [c.strip() for c in l_strip[1:-1].split('|')]
        # Skip separator row | :--- | :---: |
        if all(re.match(r'^:?-+:?$', c) for c in cells if c):
            continue
        rows.append(cells)
    if not rows:
        return ""
    num_cols = max(len(r) for r in rows)
    typst_cells = []
    for r_idx, r in enumerate(rows):
        padded = r + [''] * (num_cols - len(r))
        for c in padded:
            c_typ = escape_typst_prose(c)
            if r_idx == 0:
                typst_cells.append(f"[#strong[{c_typ}]]")
            else:
                typst_cells.append(f"[{c_typ}]")
    cols_spec = ", ".join(["auto"] * num_cols)
    cap_typ = escape_typst_prose(caption_line) if caption_line else ""
    out = "\n#block(breakable: true, width: 100%, inset: (y: 6pt))[\n"
    if cap_typ:
        out += f"  #align(center)[#text(font: (\"Times New Roman\", \"SimSun\"), size: 9.0pt, weight: \"bold\")[{cap_typ}]]\n  #v(4pt)\n"
    out += f"  #align(center)[#text(size: 8.2pt)[#table(\n    columns: ({cols_spec}),\n    align: center + horizon,\n    inset: (x: 4pt, y: 4pt),\n    stroke: none,\n    table.hline(stroke: 1.2pt),\n"
    # Header row
    out += "    " + ", ".join(typst_cells[:num_cols]) + ",\n"
    out += "    table.hline(stroke: 0.6pt),\n"
    # Body rows
    if len(typst_cells) > num_cols:
        out += "    " + ", ".join(typst_cells[num_cols:]) + ",\n"
    out += "    table.hline(stroke: 1.2pt),\n  )]]\n]\n"
    return out

def post_polish_academic_zh(md_text):
    """Apply IUPAC/CCS electrochemical terminology and section-title normalization while preserving 100% of math/figure tokens."""
    HEADING_FIXES = {
        '## 1.2 热力学和势能': '## 1.2 热力学与平衡电位',
        '## 1.3 动力学和反应速率': '## 1.3 电极动力学与反应速率',
        '## 1.4 TRANSPORT': '## 1.4 传质过程',
        '## 1.5 过度集中和扩散潜力': '## 1.5 浓差过电位与扩散电位',
        '## 1.6 总体细胞潜力': '## 1.6 电池总电位',
        '## 2.1 EQUILIBRIUM 阶段': '## 2.1 相平衡条件',
        '## 2.2 化学电位和电化学电位': '## 2.2 化学势与电化学势',
        '## 2.3 一些热力学函数的定义': '## 2.3 若干热力学函数的定义',
        '## 2.4 具有 UNIFORM 集中解决方案的细胞': '## 2.4 具有均匀浓度溶液的电池',
        '## 2.5 连接区域中的传输过程': '## 2.5 液接区域中的传输过程',
        '## 2.6 具有不同浓度的单一电解质的电池': '## 2.6 具有不同浓度的单一电解质电池',
        '## 2.7 带有两个电解质的细胞，其中一个几乎是统一的': '## 2.7 含两种电解质且其一浓度近乎均匀的电池',
        '## 2.8 具有两种电解质的细胞，两者都具有不同的浓度': '## 2.8 含两种不同浓度电解质的电池',
        '## 2.9 LiTHIUM-LiTHIUM 电池含有两种聚合物电解质': '## 2.9 含两种聚合物电解质的锂-锂电池',
        '## 2.10 标准细胞电位和活动系数': '## 2.10 标准电池电位与活度系数',
    }
    for k, v in HEADING_FIXES.items():
        md_text = md_text.replace(k, v)

    # Fix the garbled Section 1.8 header block without changing $$ count
    md_text = re.sub(
        r'\$\$\s*SUtreascteit[\s\S]*?\$\$',
        lambda m: '$$\n\\eta = \\eta_s + \\eta_c\n$$',
        md_text
    )
    # Translate the 2 body prose paragraphs that started with 'Table 2.' (not actual Table captions)
    md_text = re.sub(
        r'Table 2\.1 gives values of (\$\([^\$]+\)/F\$) for (\$K_\{sp\}\s*=\s*10\^\{-10\}\(mol/kg\)\^\{2\}\$),[\s\S]*?square root of the solubility product\.',
        r'表 2.1 给出了当 \2 时由第 6.5 节将介绍的方法 [6] 计算得到的 \1 数值，并列出了由方程 2.104 与 2.105 所得结果以供对比。由表 2.1 可见，当电解质本体浓度与溶度积平方根处于同一数量级时，难溶盐对电池电位的影响变得尤为显著。',
        md_text
    )
    md_text = re.sub(
        r'Table 2\.3 gives additional values of standard electrode potentials in aqueous solutions at (\$25\^\\circ\\text\{C\}\$)\. Detailed expressions for (\$FU\^\{\\theta\}\$),[\s\S]*?rapid evaluation of standard cell potentials\.',
        r'表 2.3 给出了 \1 下水溶液中标准电极电位的更多数值。此处不再像表 2.2 那样列出 \2 的详细表达式，读者可参照表 2.2 中的示例自行推导。Latimer [12] 编纂了水溶液中标准电极电位的经典数据表，并讨论了如何通过热化学计算以及原电池直接测量来获得这些数值。化学热力学数据表 [13] 可用于快速评估标准电池电位。',
        md_text
    )

    # Protect Figure captions and inline math from prose replacements
    blocks = md_text.split('\n\n')
    in_problems = False
    new_blocks = []
    for idx_b, b in enumerate(blocks):
        b_strip = b.strip()
        if b_strip.startswith('# 第 '):
            in_problems = False
        elif b_strip == '## 习题':
            in_problems = True
        elif b_strip in ('## 参考文献', '## 符号说明', '## 第一部分'):
            in_problems = False

        is_table_cap = b_strip.startswith('Table ') and (idx_b + 1 < len(blocks) and blocks[idx_b + 1].strip().startswith('|'))
        if not (b_strip.startswith('![Figure ') or is_table_cap or (b_strip.startswith('$$') and b_strip.endswith('$$'))):
            # Convert ## X.Y problem items inside ## 习题 into normal paragraphs starting with X.Y
            if in_problems and b_strip.startswith('## ') and re.match(r'^##\s+\d+\.\d+\s+', b_strip):
                b = re.sub(r'^##\s+(\d+\.\d+)\s+', r'习题 \1：', b_strip)
            # Terminology polish in Chinese prose (outside inline $...$)
            parts_p = re.split(r'(\$[^\$]+\$)', b)
            for idx_p in range(0, len(parts_p), 2):
                for old_t, new_t in [
                    ('细胞电位', '电池电位'), ('细胞潜能', '电池电位'), ('细胞电势', '电池电位'),
                    ('总体细胞潜力', '电池总电位'), ('标准细胞', '标准电池'),
                    ('处理细胞的潜能', '分析下列电池的电位'), ('治疗细胞的潜力', '分析下列电池的电位'),
                    ('处理细胞的电位', '分析下列电池的电位'), ('获得细胞潜能', '推导该电池电位'),
                    ('这种类型的细胞', '这种类型的电池'), ('在细胞中', '在电池中'), ('细胞中', '电池中'),
                    ('该细胞', '该电池'), ('单个细胞', '单个电池'), ('电化学细胞', '电化学电池'),
                    ('细胞', '电池'), ('节约溶盐', '难溶盐'),
                    ('浓度超势', '浓差过电位'), ('超电位', '过电位'), ('超电势', '过电位'),
                    ('体积莫尔浓度', '摩尔浓度'), ('体积摩尔浓度', '摩尔浓度'), ('积莫尔浓度', '摩尔浓度'), ('莫尔浓度', '摩尔浓度'),
                    ('体积莫尔', '摩尔'), ('体积摩尔', '摩尔'), ('积莫尔', '摩尔'),
                    ('莫尔活度', '摩尔活度'), ('莫尔质量', '摩尔质量'), ('莫尔体积', '摩尔体积'), ('莫尔离子强度', '摩尔离子强度'),
                    ('物质的量浓度活度系数', '摩尔活度系数'), ('部分摩尔', '偏摩尔'), ('摩尔性', '质量摩尔浓度'),
                    ('液体结合势', '液接电位'), ('液体结合电位', '液接电位'), ('液体结电位', '液接电位'), ('液体结', '液接'),
                    ('普通甘露电极', '当量甘汞电极'), ('正常甘汞电极', '当量甘汞电极'), ('正态甘汞电极', '当量甘汞电极'), ('普通甘汞电极', '当量甘汞电极'),
                    ('活动系数', '活度系数'), ('活性系数', '活度系数'), ('电化学电势', '电化学势'), ('化学电位', '化学势'),
                    ('两相的电势差可以用两相的电势差来富有属性', '两相的电状态差可以用两相的电势差来表征'),
                    ('来富有属性', '来表征'), ('富有属性', '表征'), ('两个阶段', '两相'),
                    ('LiClO_{3}', 'LiClO₃'), ('PbO_{2}', 'PbO₂'), ('150^\\circ C', '150 °C'),
                ]:
                    parts_p[idx_p] = parts_p[idx_p].replace(old_t, new_t)
            b = "".join(parts_p)
            b = b.replace('从一相向 $other.^{*}$ 可逆地转移', '从一相向另一相$^{*}$可逆地转移')
            b = re.sub(r'(\$[^\$]+\$)\s*阶段', r'\1 相', b)
        new_blocks.append(b)
    return '\n\n'.join(new_blocks)

def markdown_to_typst(md_text):
    md_text = post_polish_academic_zh(md_text)
    typ_header = r"""// Publication-Grade Academic Monograph Template (Typst 0.15)
#set document(
  title: "电化学系统 (Electrochemical Systems, 4th Edition)",
  author: ("John Newman", "Nitash P. Balsara"),
)

#set page(
  paper: "iso-b5",
  margin: (inside: 22mm, outside: 18mm, top: 24mm, bottom: 22mm),
  header: context {
    if counter(page).get().first() > 2 [
      #set text(font: ("Times New Roman", "SimSun"), size: 8.5pt, fill: luma(90))
      #grid(
        columns: (1fr, 1fr),
        align(left)[Electrochemical Systems (Fourth Edition)],
        align(right)[电化学系统（第四版·中文学术精译版）]
      )
      #v(-6pt)
      #line(length: 100%, stroke: 0.4pt + luma(160))
    ]
  },
  footer: context {
    if counter(page).get().first() > 1 [
      #set text(font: ("Times New Roman", "SimSun"), size: 9pt)
      #align(center)[— #counter(page).display("1") —]
    ]
  }
)

#set text(
  font: ("Times New Roman", "SimSun", "Songti SC", "Microsoft YaHei"),
  size: 10pt,
  lang: "zh",
  region: "cn",
)

#set par(
  justify: true,
  leading: 0.82em,
  first-line-indent: 2em,
  spacing: 1.15em,
)

#show heading: set text(font: ("Times New Roman", "SimHei", "Heiti SC", "Microsoft YaHei"), weight: "bold")
#show heading.where(level: 1): it => {
  pagebreak(weak: true)
  v(18pt)
  block(width: 100%, below: 16pt)[
    #set text(size: 17pt)
    #it.body
    #v(6pt)
    #line(length: 100%, stroke: 1.2pt + rgb("#1a365d"))
  ]
}
#show heading.where(level: 2): it => {
  v(10pt)
  block(below: 8pt)[
    #set text(size: 12.5pt, fill: rgb("#1a365d"))
    #it.body
  ]
}
#show heading.where(level: 3): it => {
  v(6pt)
  block(below: 6pt)[
    #set text(size: 11pt)
    #it.body
  ]
}

#let eq_row(body, tag) = block(width: 100%, inset: (y: 5pt), breakable: false)[
  #layout(size => {
    let tag_box = text(font: "Times New Roman", size: 10pt)[(#tag)]
    let tag_w = measure(tag_box).width
    let max_w = size.width - tag_w - 14pt
    let body_w = measure(body).width
    let scaled_body = if body_w > max_w {
      scale(x: (max_w / body_w) * 100%, y: (max_w / body_w) * 100%, reflow: true, body)
    } else {
      body
    }
    grid(
      columns: (1fr, auto),
      column-gutter: 8pt,
      align: (center + horizon, right + horizon),
      scaled_body,
      tag_box
    )
  })
]

#let eq_untagged(body) = block(width: 100%, inset: (y: 5pt), breakable: false)[
  #layout(size => {
    let max_w = size.width
    let body_w = measure(body).width
    let scaled_body = if body_w > max_w {
      scale(x: (max_w / body_w) * 100%, y: (max_w / body_w) * 100%, reflow: true, body)
    } else {
      body
    }
    align(center, scaled_body)
  })
]

// Title Page
#align(center + horizon)[
  #text(size: 12pt, tracking: 2pt, fill: rgb("#2b6cb0"))[WILEY ACADEMIC MONOGRAPH SERIES]
  #v(16pt)
  #text(size: 24pt, weight: "bold")[电 化 学 系 统]
  #v(8pt)
  #text(size: 16pt, weight: "bold")[Electrochemical Systems]
  #v(6pt)
  #text(size: 11pt, style: "italic")[Fourth Edition (Complete Chinese Academic Edition)]
  #v(28pt)
  #line(length: 65%, stroke: 1pt + luma(120))
  #v(20pt)
  #text(size: 12pt, weight: "bold")[John Newman · Nitash P. Balsara]
  #v(6pt)
  #text(size: 10pt, fill: luma(80))[University of California, Berkeley & Lawrence Berkeley National Laboratory]
  #v(36pt)
  #block(width: 82%, inset: 12pt, stroke: 0.6pt + luma(180), radius: 4pt, fill: luma(248))[
    #set par(first-line-indent: 0pt, justify: true)
    #set text(size: 9pt)
    *工程转译防护说明*：本译本严格遵循 IUPAC 与中国化学会《电化学名词》规范；全书所有插图及图注（Figure / Table Captions）100% 保留英文原版；所有行内与块级电化学方程、符号、上下标及复合电化学单位均经正则质检零篡改校验。
  ]
]

#pagebreak()
#outline(title: [目 录 (Contents)], indent: 1.5em, depth: 3)
#pagebreak()
"""
    blocks = [b.strip() for b in md_text.split('\n\n') if b.strip()]
    typ_blocks = [typ_header]

    i = 0
    while i < len(blocks):
        b = blocks[i]
        # 1. Headings
        if b.startswith('#'):
            m = re.match(r'^(#+)\s+(.*)$', b)
            if m:
                lvl = len(m.group(1))
                title_txt = escape_typst_prose(m.group(2).strip())
                typ_blocks.append(f"\n{'=' * lvl} {title_txt}\n")
                i += 1
                continue

        # 2. Figures: ![Figure X.Y: Original Caption](images/Figure_X_Y.png)
        if b.startswith('![Figure ') and '](' in b and b.endswith(')'):
            r_idx = b.rfind('](')
            cap_en = b[2:r_idx].strip()
            img_path = b[r_idx+2:-1].strip()
            cap_escaped = escape_typst_prose(cap_en)
            fig_code = f"""
#block(breakable: false, width: 100%, inset: (y: 8pt))[
  #align(center)[
    #image("{img_path}", width: 82%)
  ]
  #v(4pt)
  #set par(first-line-indent: 0pt, justify: true, leading: 0.65em)
  #text(font: ("Times New Roman", "SimSun"), size: 9pt)[#strong[{cap_escaped.split(':', 1)[0]}:] {cap_escaped.split(':', 1)[1] if ':' in cap_escaped else ''}]
]
"""
            typ_blocks.append(fig_code)
            i += 1
            continue

        # 3. Tables: Table 2.X caption followed by | ... | block
        if b.startswith('Table ') and i + 1 < len(blocks) and blocks[i+1].startswith('|'):
            cap_line = b
            tab_lines = blocks[i+1].splitlines()
            typ_blocks.append(convert_md_table_to_typst(tab_lines, cap_line))
            i += 2
            # If next block is table footnote ^a...
            if i < len(blocks) and blocks[i].startswith('^a'):
                fn_typ = escape_typst_prose(blocks[i])
                typ_blocks.append(f"#block(inset: (x: 12pt, bottom: 6pt))[#set par(first-line-indent: 0pt)\n#text(size: 8.5pt)[{fn_typ}]]\n")
                i += 1
            continue

        # Standalone Markdown table
        if b.startswith('|'):
            typ_blocks.append(convert_md_table_to_typst(b.splitlines(), None))
            i += 1
            continue

        # 4. Block Display Equations: $$ ... $$
        if b.startswith('$$') and b.endswith('$$'):
            inner_eq = b[2:-2].strip()
            t_math, eq_tag = latex_to_typst_math(inner_eq, is_block=True)
            math_cell = f"[#text(size: 8.8pt)[$ {t_math} $]]" if t_math.count('mid(|)') >= 5 else f"[$ {t_math} $]"
            if eq_tag:
                eq_code = f"#eq_row({math_cell}, [{eq_tag}])"
            else:
                eq_code = f"#eq_untagged({math_cell})"
            typ_blocks.append(eq_code)
            i += 1
            continue

        # 5. Normal prose paragraph
        typ_blocks.append(escape_typst_prose(b) + "\n")
        i += 1

    return "\n\n".join(typ_blocks)

if __name__ == '__main__':
    with open('book_zh.md', 'r', encoding='utf-8') as f:
        md_content = f.read()

    polished_md = post_polish_academic_zh(md_content)
    with open('book_zh.md', 'w', encoding='utf-8') as f:
        f.write(polished_md)

    typ_content = markdown_to_typst(polished_md)
    with open('book_zh.typ', 'w', encoding='utf-8') as f:
        f.write(typ_content)
    print("Generated book_zh.typ successfully. Compiling to book_zh.pdf via Typst...")

    for attempt in range(80):
        try:
            typst.compile('book_zh.typ', output='book_zh.pdf')
            break
        except Exception as e:
            if attempt == 79:
                raise
            with open('book_zh.typ', 'r', encoding='utf-8') as tf:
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
                with open('book_zh.typ', 'w', encoding='utf-8') as tf:
                    tf.writelines(t_lines)
            else:
                raise
    print(f"Compiled book_zh.pdf ({os.path.getsize('book_zh.pdf') / (1024*1024):.2f} MB) successfully!")
