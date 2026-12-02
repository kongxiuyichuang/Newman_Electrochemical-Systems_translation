import pymupdf
import re
import os
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

PDF_PATH = 'Electrochemical Systems (John Newman, Nitash P. Balsara).pdf'
doc = pymupdf.open(PDF_PATH)
os.makedirs('images', exist_ok=True)
os.makedirs('extracted_en', exist_ok=True)

# 1. High-resolution 300 DPI figure specifications for Chapters 1-3 (pages 25-104)
FIGURES_SPEC = [
    ("Figure_1_1", "Figure 1.1", 26, 62.0, 206.0, 208.0, 243.0),
    ("Figure_1_2", "Figure 1.2", 29, 470.0, 605.0, 606.0, 653.0),
    ("Figure_1_3", "Figure 1.3", 31, 62.0, 370.0, 372.0, 390.0),
    ("Figure_1_4", "Figure 1.4", 31, 395.0, 610.0, 612.0, 630.0),
    ("Figure_1_5", "Figure 1.5", 33, 62.0, 272.0, 274.0, 298.0),
    ("Figure_1_6", "Figure 1.6", 35, 62.0, 320.0, 322.0, 338.0),
    ("Figure_1_7", "Figure 1.7", 37, 62.0, 300.0, 302.0, 327.0),
    ("Figure_1_8", "Figure 1.8", 38, 435.0, 635.0, 637.0, 652.0),
    ("Figure_1_9", "Figure 1.9", 39, 438.0, 635.0, 637.0, 652.0),
    ("Figure_1_10", "Figure 1.10", 41, 62.0, 242.0, 244.0, 280.0),
    ("Figure_1_11", "Figure 1.11", 42, 62.0, 288.0, 290.0, 306.0),
    ("Figure_1_12", "Figure 1.12", 43, 380.0, 615.0, 617.0, 653.0),
    ("Figure_1_13", "Figure 1.13", 44, 62.0, 297.0, 299.0, 313.0),
    ("Figure_2_1", "Figure 2.1", 58, 470.0, 623.0, 625.0, 652.0),
    ("Figure_2_2", "Figure 2.2", 73, 408.0, 602.0, 604.0, 651.0),
    ("Figure_2_3", "Figure 2.3", 81, 62.0, 295.0, 297.0, 336.0),
    ("Figure_2_4", "Figure 2.4", 85, 62.0, 243.0, 245.0, 270.0),
    ("Figure_3_1", "Figure 3.1", 97, 430.0, 528.0, 530.0, 555.0),
    ("Figure_3_2", "Figure 3.2", 97, 560.0, 634.0, 636.0, 652.0),
    ("Figure_3_3", "Figure 3.3", 98, 268.0, 424.0, 426.0, 440.0),
    ("Figure_3_4", "Figure 3.4", 98, 450.0, 653.0, 655.0, 670.0),
    ("Figure_3_5", "Figure 3.5", 100, 538.0, 624.0, 626.0, 651.0),
    ("Figure_3_6", "Figure 3.6", 101, 365.0, 474.0, 476.0, 501.0),
    ("Figure_3_7", "Figure 3.7", 101, 508.0, 635.0, 637.0, 652.0),
]

for fig_id, fig_label, pno1, fy0, fy1, cy0, cy1 in FIGURES_SPEC:
    img_path = f"images/{fig_id}.png"
    if not os.path.exists(img_path):
        page = doc[pno1 - 1]
        clip = pymupdf.Rect(45.0, fy0, 460.0, fy1)
        pix = page.get_pixmap(clip=clip, dpi=300)
        pix.save(img_path)

# 2. Mathematical Unicode Symbol to LaTeX Map
MATH_UNICODE_MAP = {
    '𝛼': r'\alpha', '𝛽': r'\beta', '𝛾': r'\gamma', '𝛿': r'\delta',
    '𝜖': r'\epsilon', '𝝐': r'\epsilon', '𝜀': r'\varepsilon', '𝜁': r'\zeta',
    '𝜂': r'\eta', '𝜃': r'\theta', '𝜄': r'\iota', '𝜅': r'\kappa',
    '𝜆': r'\lambda', '𝜇': r'\mu', '𝜈': r'\nu', '𝜉': r'\xi',
    '𝜋': r'\pi', '𝜌': r'\rho', '𝜎': r'\sigma', '𝜏': r'\tau',
    '𝜐': r'\upsilon', '𝜙': r'\phi', '𝜑': r'\varphi', '𝜒': r'\chi',
    '𝜓': r'\psi', '𝜔': r'\omega',
    'Γ': r'\Gamma', 'Δ': r'\Delta', 'Θ': r'\Theta', 'Λ': r'\Lambda',
    'Ξ': r'\Xi', 'Π': r'\Pi', 'Σ': r'\Sigma', 'Υ': r'\Upsilon',
    'Φ': r'\Phi', 'Ψ': r'\Psi', 'Ω': r'\Omega',
    'α': r'\alpha', 'β': r'\beta', 'γ': r'\gamma', 'δ': r'\delta',
    'ϵ': r'\epsilon', 'ε': r'\varepsilon', 'ζ': r'\zeta', 'η': r'\eta',
    'θ': r'\theta', 'κ': r'\kappa', 'λ': r'\lambda', 'μ': r'\mu',
    'ν': r'\nu', 'ξ': r'\xi', 'π': r'\pi', 'ρ': r'\rho',
    'σ': r'\sigma', 'τ': r'\tau', 'ϕ': r'\phi', 'φ': r'\varphi',
    'χ': r'\chi', 'ψ': r'\psi', 'ω': r'\omega',
    '𝜕': r'\partial', '∇': r'\nabla', '∑': r'\sum', '∏': r'\prod',
    '∫': r'\int', '∮': r'\oint', '∞': r'\infty', '≈': r'\approx',
    '≠': r'\neq', '≤': r'\leq', '≥': r'\geq', '≪': r'\ll', '≫': r'\gg',
    '±': r'\pm', '∓': r'\mp', '×': r'\times', '⋅': r'\cdot', '∙': r'\cdot',
    '÷': r'\div', '∝': r'\propto', '≡': r'\equiv', '≃': r'\simeq',
    '→': r'\rightarrow', '←': r'\leftarrow', '⇌': r'\rightleftharpoons',
    '⇄': r'\rightleftharpoons', '⇒': r'\Rightarrow', '⇔': r'\Leftrightarrow',
    '∘': r'^\circ', '°': r'^\circ', '′': r"'", 'ʹ': r"'", '″': r"''",
    '−': '-', '–': '-', '∕': '/', '∣': '|', '∗': '*',
    '𝒟': r'\mathcal{D}', 'ℱ': r'\mathcal{F}', 'ℛ': r'\mathcal{R}',
    '˜': r'\tilde',
}

def map_char_latex(ch):
    return MATH_UNICODE_MAP.get(ch, ch)

def join_latex_tokens(tokens):
    """Join LaTeX tokens while inserting space only after backslash commands when followed by [a-zA-Z]."""
    out = []
    for idx, t in enumerate(tokens):
        out.append(t)
        if idx + 1 < len(tokens):
            nxt = tokens[idx + 1]
            if re.search(r'\\[a-zA-Z]+$', t) and re.match(r'^[a-zA-Z]', nxt):
                out.append(' ')
    s = "".join(out)
    s = re.sub(r' +', ' ', s).strip()
    return s

# Canonical overrides for multi-branch / piecewise / matrix / 2D cell equations
CANONICAL_EQUATIONS = {
    "2.1": r"\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Cu}(s)} \;\middle|\; \overset{\delta}{\text{HCl in H}_2\text{O}} \;\middle|\; \overset{\epsilon}{\text{AgCl}(s)} \;\middle|\; \overset{\phi}{\text{Ag}(s)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}",
    "2.45": r"\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Li}(s)} \;\middle|\; \overset{\delta}{\text{LiCl in DMSO}} \;\middle|\; \overset{\epsilon}{\text{TlCl}(s)} \;\middle|\; \overset{\phi}{\text{Tl(Hg)}} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}",
    "2.55": r"\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Li}(s)} \;\middle|\; \overset{\delta}{\text{LiCl in DMSO}} \;\middle|\; \overset{\epsilon}{\text{TlCl}(s)} \;\middle|\; \overset{\phi}{\text{Tl(Hg)}} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}",
    "2.62": r"\overset{\alpha}{\text{Pt}(s), \text{H}_2(g)} \;\middle|\; \overset{\beta}{\text{HCl in H}_2\text{O}} \;\middle|\; \overset{\delta}{\text{Hg}_2\text{Cl}_2(s)} \;\middle|\; \overset{\epsilon}{\text{Hg}(l)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}",
    "2.69": r"\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Ag}(s)} \;\middle|\; \overset{\delta}{\text{AgCl}(s)} \;\middle|\; \overset{\epsilon}{\text{HCl in H}_2\text{O}} \;\middle|\; \overset{\phi}{\text{Cl}_2(g), \text{Pt}(s)}",
    "2.77": r"\overset{\alpha}{\text{Cu}(s)} \;\middle|\; \overset{\beta}{\text{CuSO}_4 \text{ in H}_2\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\delta}{\text{CuSO}_4 \text{ in H}_2\text{O}} \;\middle|\; \overset{\alpha'}{\text{Cu}(s)}",
    "2.87": r"\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Ag}(s)} \;\middle|\; \overset{\delta}{\text{AgCl}(s)} \;\middle|\; \overset{\epsilon}{\text{HCl in H}_2\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\epsilon'}{\text{HCl in H}_2\text{O}} \;\middle|\; \overset{\delta'}{\text{AgCl}(s)} \;\middle|\; \overset{\beta'}{\text{Ag}(s)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}",
    "2.89": r"\overset{\alpha}{\text{Pt}(s), \text{H}_2(g)} \;\middle|\; \overset{\beta}{\text{HCl in H}_2\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\delta}{\text{HCl in H}_2\text{O}} \;\middle|\; \overset{\alpha'}{\text{Pt}(s), \text{H}_2(g)}",
    "2.91": r"\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Li}(s)} \;\middle|\; \overset{\delta}{\text{LiTFSI in PEO}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\epsilon}{\text{LiTFSI in PEO}} \;\middle|\; \overset{\beta'}{\text{Li}(s)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}",
    "2.95": r"\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Li}(s)} \;\middle|\; \overset{\delta}{\text{LiCl in DMSO}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\delta'}{\text{LiCl, TlCl in DMSO}} \;\middle|\; \overset{\epsilon}{\text{TlCl}(s)} \;\middle|\; \overset{\phi}{\text{Tl(Hg)}} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}",
    "2.106": r"\overset{\alpha}{\text{Pt}(s), \text{H}_2(g)} \;\middle|\; \overset{\beta}{\text{HCl in H}_2\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\delta}{\text{HCl and AgCl in H}_2\text{O}} \;\middle|\; \overset{\epsilon}{\text{AgCl}(s)} \;\middle|\; \overset{\lambda}{\text{Ag}(s)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}",
    "2.108": r"\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Na(Hg)}} \;\middle|\; \overset{\delta}{\text{NaNO}_3, \text{KNO}_3 \text{ in H}_2\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\epsilon}{\text{AgNO}_3, \text{KNO}_3 \text{ in H}_2\text{O}} \;\middle|\; \overset{\chi}{\text{Ag}(s)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}",
    "2.111": r"\overset{\alpha}{\text{Pt}(s)} \;\middle|\; \overset{\beta}{\text{Hg}(l)} \;\middle|\; \overset{\delta}{\text{Hg}_2\text{Cl}_2(s)} \;\middle|\; \overset{\epsilon}{\text{HCl in H}_2\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\phi}{\text{KCl in H}_2\text{O}} \;\middle|\; \overset{\delta'}{\text{Hg}_2\text{Cl}_2(s)} \;\middle|\; \overset{\beta'}{\text{Hg}(l)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}",
    "2.114": r"\overset{\alpha}{\text{Pt}(s), \text{H}_2(g)} \;\middle|\; \overset{\beta}{\text{HCl in H}_2\text{O}} \;\middle|\; \overset{\text{transition}}{\text{region}} \;\middle|\; \overset{\delta}{\text{KCl in H}_2\text{O}} \;\middle|\; \overset{\epsilon}{\text{AgCl}(s)} \;\middle|\; \overset{\lambda}{\text{Ag}(s)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}",
    "2.117": r"FU = \frac{1}{2}\mu_{\text{H}_2}^\alpha - \mu_{\text{Ag}}^\lambda + \mu_{\text{AgCl}}^\epsilon - \mu_{\text{H}^+}^\beta - \mu_{\text{Cl}^-}^\delta + \int_{\beta}^{\delta} \sum_i \frac{t_i^0}{z_i} \nabla \mu_i \cdot d\mathbf{x}",
    "2.130": r"\overset{\alpha}{\text{Pt}(s), \text{H}_2(g)} \;\middle|\; \overset{\beta}{\text{H}_2\text{SO}_4 \text{ in H}_2\text{O}} \;\middle|\; \overset{\delta}{\text{PbSO}_4(s)} \;\middle|\; \overset{\epsilon}{\text{PbO}_2(s)} \;\middle|\; \overset{\alpha'}{\text{Pt}(s)}",
    "2.157": r"\Delta H = -nFU_H = \Delta H\big|_{T_0} + \Delta a(T - T_0) + \Delta b \frac{T^2 - T_0^2}{2} - \Delta c \left(\frac{1}{T} - \frac{1}{T_0}\right) + \Delta\gamma \frac{T^3 - T_0^3}{3}",
    "2.158": r"\Delta G = -nFU = \Delta G\big|_{T_0}\left(\frac{T}{T_0}\right) + \Delta H\big|_{T_0}\left(1 - \frac{T}{T_0}\right) + \Delta a\left(T - T_0 - T\ln\frac{T}{T_0}\right) - (T - T_0)^2\left(\frac{\Delta b}{2} + \frac{\Delta c}{2TT_0^2}\right) - \frac{\Delta\gamma}{6}(T^3 - 3TT_0^2 + 2T_0^3)",
    "3.12": r"\left.\begin{aligned} f &= \frac{q_1 q_2}{4\pi\varepsilon r^2} \\ w &= \int_r^\infty f\,dr = \frac{q_1 q_2}{4\pi\varepsilon r} \end{aligned}\right\} \quad \text{as } r \rightarrow \infty",
    "3.13": r"w = -\frac{\text{constant}}{r^6} \quad \text{as } r \rightarrow \infty",
}

# 3. Tables 2.1 - 2.4 spec (page1, y0, y1, markdown_content_with_original_english_caption)
TABLES_SPEC = [
    (70, 494.0, 651.0, """Table 2.1 Effect of solubility of silver chloride for decreasing values of bulk HCl concentration

| $m$ ($\\text{mol/kg}$) | $m_{\\text{Cl}^-}^\\delta / m_{\\text{Cl}^-}^\\beta$ | $(\\mu_{\\text{Cl}^-}^\\beta - \\mu_{\\text{Cl}^-}^\\delta)/F$ ($\\text{mV}$) Calculated | $(\\mu_{\\text{Cl}^-}^\\beta - \\mu_{\\text{Cl}^-}^\\delta)/F$ ($\\text{mV}$) Formula$^a$ |
| :--- | :---: | :---: | :---: |
| $10^{-4}$ | $1.00961$ | $-0.226$ | $-0.252$ |
| $5 \\times 10^{-5}$ | $1.0392$ | $-0.914$ | $-0.967$ |
| $2 \\times 10^{-5}$ | $1.200$ | $-4.32$ | $-4.82$ |
| $10^{-5}$ | $1.604$ | $-11.22$ | $-12.34$ |
| $5 \\times 10^{-6}$ | $2.539$ | $-22.16$ | $-24.13$ |
| $2 \\times 10^{-6}$ | $5.499$ | $-40.58$ | $-43.86$ |

$^a$From equations 2.104 and 2.105 for $K_{\\text{sp}} = 10^{-10}\\text{ (mol/kg)}^2$."""),
    (77, 210.0, 505.0, """Table 2.2 Selected standard electrode potentials referred to the hydrogen electrode in aqueous solutions at $25^\\circ\\text{C}$

| No. | Reaction | $FU^{\\theta\\,a}$ | $U^\\theta$ ($\\text{V}$) |
| :---: | :--- | :--- | :---: |
| 1 | $\\text{K} \\rightarrow \\text{K}^+ + \\text{e}^-$ | $\\frac{1}{2}\\mu_{\\text{H}_2}^* - \\mu_{\\text{K}}^0 + RT\\ln(\\lambda_{\\text{K}^+}^\\theta / \\lambda_{\\text{H}^+}^\\theta)$ | $-2.925$ |
| 2 | $\\text{Pb} + \\text{SO}_4^{2-} \\rightarrow \\text{PbSO}_4 + 2\\text{e}^-$ | $\\frac{1}{2}(\\mu_{\\text{H}_2}^* + \\mu_{\\text{PbSO}_4}^0 - \\mu_{\\text{Pb}}^0) - \\frac{1}{2}RT\\ln[(\\lambda_{\\text{H}^+}^\\theta)^2 \\lambda_{\\text{SO}_4^{2-}}^\\theta]$ | $-0.356$ |
| 3 | $\\text{Pb} \\rightarrow \\text{Pb}^{2+} + 2\\text{e}^-$ | $\\frac{1}{2}\\mu_{\\text{H}_2}^* - \\frac{1}{2}\\mu_{\\text{Pb}}^0 + \\frac{1}{2}RT\\ln[\\lambda_{\\text{Pb}^{2+}}^\\theta / (\\lambda_{\\text{H}^+}^\\theta)^2]$ | $-0.126$ |
| 4 | $\\text{H}_2 \\rightarrow 2\\text{H}^+ + 2\\text{e}^-$ | — | $0$ |
| 5 | $\\text{Hg} + 2\\text{OH}^- \\rightarrow \\text{HgO} + \\text{H}_2\\text{O} + 2\\text{e}^-$ | $\\frac{1}{2}(\\mu_{\\text{H}_2}^* + \\mu_{\\text{HgO}}^0 + \\mu_{\\text{H}_2\\text{O}}^0 - \\mu_{\\text{Hg}}^0) - RT\\ln(\\lambda_{\\text{H}^+}^\\theta \\lambda_{\\text{OH}^-}^\\theta)$ | $0.098$ |
| 6 | $\\text{Cu}^+ \\rightarrow \\text{Cu}^{2+} + \\text{e}^-$ | $\\frac{1}{2}\\mu_{\\text{H}_2}^* + RT\\ln[\\lambda_{\\text{Cu}^{2+}}^\\theta / (\\lambda_{\\text{H}^+}^\\theta \\lambda_{\\text{Cu}^+}^\\theta)]$ | $0.153$ |
| 7 | $\\text{Ag} + \\text{Cl}^- \\rightarrow \\text{AgCl} + \\text{e}^-$ | $\\frac{1}{2}\\mu_{\\text{H}_2}^* + \\mu_{\\text{AgCl}}^0 - \\mu_{\\text{Ag}}^0 - RT\\ln(\\lambda_{\\text{H}^+}^\\theta \\lambda_{\\text{Cl}^-}^\\theta)$ | $0.222$ |
| 8 | $\\text{Cu} \\rightarrow \\text{Cu}^{2+} + 2\\text{e}^-$ | $\\frac{1}{2}\\mu_{\\text{H}_2}^* - \\frac{1}{2}\\mu_{\\text{Cu}}^0 + \\frac{1}{2}RT\\ln[\\lambda_{\\text{Cu}^{2+}}^\\theta / (\\lambda_{\\text{H}^+}^\\theta)^2]$ | $0.337$ |
| 9 | $4\\text{OH}^- \\rightarrow \\text{O}_2 + 2\\text{H}_2\\text{O} + 4\\text{e}^-$ | $\\frac{1}{2}\\mu_{\\text{H}_2}^* + \\frac{1}{4}\\mu_{\\text{O}_2}^* + \\frac{1}{2}\\mu_{\\text{H}_2\\text{O}}^0 - RT\\ln(\\lambda_{\\text{H}^+}^\\theta \\lambda_{\\text{OH}^-}^\\theta)$ | $0.401$ |
| 10 | $\\text{Cu} \\rightarrow \\text{Cu}^+ + \\text{e}^-$ | $\\frac{1}{2}\\mu_{\\text{H}_2}^* - \\mu_{\\text{Cu}}^0 + RT\\ln(\\lambda_{\\text{Cu}^+}^\\theta / \\lambda_{\\text{H}^+}^\\theta)$ | $0.521$ |
| 11 | $2\\text{I}^- \\rightarrow \\text{I}_2(s) + 2\\text{e}^-$ | $\\frac{1}{2}\\mu_{\\text{H}_2}^* + \\frac{1}{2}\\mu_{\\text{I}_2}^0 - RT\\ln(\\lambda_{\\text{H}^+}^\\theta \\lambda_{\\text{I}^-}^\\theta)$ | $0.5355$ |
| 12 | $3\\text{I}^- \\rightarrow \\text{I}_3^- + 2\\text{e}^-$ | $\\frac{1}{2}\\mu_{\\text{H}_2}^* + \\frac{1}{2}RT\\ln\\lambda_{\\text{I}_3^-}^\\theta - \\frac{3}{2}RT\\ln\\lambda_{\\text{I}^-}^\\theta - RT\\ln\\lambda_{\\text{H}^+}^\\theta$ | $0.536$ |
| 13 | $\\text{Fe}^{2+} \\rightarrow \\text{Fe}^{3+} + \\text{e}^-$ | $\\frac{1}{2}\\mu_{\\text{H}_2}^* + RT\\ln[\\lambda_{\\text{Fe}^{3+}}^\\theta / (\\lambda_{\\text{Fe}^{2+}}^\\theta \\lambda_{\\text{H}^+}^\\theta)]$ | $0.771$ |
| 14 | $\\text{Au} + 4\\text{Cl}^- \\rightarrow \\text{AuCl}_4^- + 3\\text{e}^-$ | $\\frac{1}{2}\\mu_{\\text{H}_2}^* - \\frac{1}{3}\\mu_{\\text{Au}}^0 + \\frac{1}{3}RT\\ln\\lambda_{\\text{AuCl}_4^-}^\\theta - \\frac{4}{3}RT\\ln\\lambda_{\\text{Cl}^-}^\\theta - RT\\ln\\lambda_{\\text{H}^+}^\\theta$ | $1.00$ |
| 15 | $2\\text{H}_2\\text{O} \\rightarrow \\text{O}_2 + 4\\text{H}^+ + 4\\text{e}^-$ | $\\frac{1}{2}\\mu_{\\text{H}_2}^* + \\frac{1}{4}\\mu_{\\text{O}_2}^* - \\frac{1}{2}\\mu_{\\text{H}_2\\text{O}}^0$ | $1.229$ |
| 16 | $2\\text{Cl}^- \\rightarrow \\text{Cl}_2(g) + 2\\text{e}^-$ | $\\frac{1}{2}\\mu_{\\text{H}_2}^* + \\frac{1}{2}\\mu_{\\text{Cl}_2}^* - RT\\ln(\\lambda_{\\text{H}^+}^\\theta \\lambda_{\\text{Cl}^-}^\\theta)$ | $1.3595$ |
| 17 | $\\text{PbSO}_4 + 2\\text{H}_2\\text{O} \\rightarrow \\text{PbO}_2 + \\text{SO}_4^{2-} + 4\\text{H}^+ + 2\\text{e}^-$ | $\\frac{1}{2}(\\mu_{\\text{H}_2}^* + \\mu_{\\text{PbO}_2}^0 - \\mu_{\\text{PbSO}_4}^0) - \\mu_{\\text{H}_2\\text{O}}^0 + \\frac{1}{2}RT\\ln[(\\lambda_{\\text{H}^+}^\\theta)^2 \\lambda_{\\text{SO}_4^{2-}}^\\theta]$ | $1.685$ |

$^a\\lambda_i^\\theta$ must be expressed in $\\text{kg/mol}$. The superscript $0$ denotes the pure element or compound at $25^\\circ\\text{C}$ and $1\\text{ atm}$. The superscript $*$ denotes the chemical potential of gases in an ideal standard state (see Problem 2.14)."""),
    (78, 65.0, 372.0, """Table 2.3 Additional standard electrode potentials in aqueous solutions at $25^\\circ\\text{C}$

| No. | Reaction | $U^\\theta$ ($\\text{V}$) |
| :---: | :--- | :---: |
| 1 | $\\text{Li} \\rightarrow \\text{Li}^+ + \\text{e}^-$ | $-3.045$ |
| 2 | $\\text{Na} \\rightarrow \\text{Na}^+ + \\text{e}^-$ | $-2.714$ |
| 3 | $\\text{Al} \\rightarrow \\text{Al}^{3+} + 3\\text{e}^-$ | $-1.66$ |
| 4 | $\\text{Mn} \\rightarrow \\text{Mn}^{2+} + 2\\text{e}^-$ | $-1.18$ |
| 5 | $\\text{Cr} \\rightarrow \\text{Cr}^{2+} + 2\\text{e}^-$ | $-0.91$ |
| $6^a$ | $\\frac{1}{2}\\text{H}_2 + \\text{OH}^- \\rightarrow \\text{H}_2\\text{O} + \\text{e}^-$ | $-0.828$ |
| 7 | $\\text{Zn} \\rightarrow \\text{Zn}^{2+} + 2\\text{e}^-$ | $-0.763$ |
| 8 | $\\text{Cr} \\rightarrow \\text{Cr}^{3+} + 3\\text{e}^-$ | $-0.74$ |
| 9 | $\\text{Fe} \\rightarrow \\text{Fe}^{2+} + 2\\text{e}^-$ | $-0.440$ |
| 10 | $\\text{Cr}^{2+} \\rightarrow \\text{Cr}^{3+} + \\text{e}^-$ | $-0.41$ |
| 11 | $\\text{H}_2 \\rightarrow 2\\text{H}^+ + 2\\text{e}^-$ | $0$ |
| 12 | $2\\text{Hg} + 2\\text{Cl}^- \\rightarrow \\text{Hg}_2\\text{Cl}_2 + 2\\text{e}^-$ | $0.2676$ |
| 13 | $\\text{Fe(CN)}_6^{4-} \\rightarrow \\text{Fe(CN)}_6^{3-} + \\text{e}^-$ | $0.36$ |
| 14 | $2\\text{Hg} \\rightarrow \\text{Hg}_2^{2+} + 2\\text{e}^-$ | $0.789$ |
| 15 | $\\text{Ag} \\rightarrow \\text{Ag}^+ + \\text{e}^-$ | $0.7991$ |
| 16 | $\\text{Hg}_2^{2+} \\rightarrow 2\\text{Hg}^{2+} + 2\\text{e}^-$ | $0.920$ |
| 17 | $2\\text{Br}^- \\rightarrow \\text{Br}_2(l) + 2\\text{e}^-$ | $1.0652$ |
| 18 | $\\text{Ag}^+ \\rightarrow \\text{Ag}^{2+} + \\text{e}^-$ | $1.98$ |
| 19 | $2\\text{F}^- \\rightarrow \\text{F}_2(g) + 2\\text{e}^-$ | $2.87$ |

$^a$Represents a hydrogen electrode in a basic medium relative to a hydrogen electrode in an acidic medium. Here $FU^\\theta = \\mu_{\\text{H}_2\\text{O}}^0 - RT\\ln(\\lambda_{\\text{H}^+}^\\theta \\lambda_{\\text{OH}^-}^\\theta)$."""),
    (84, 65.0, 202.0, """Table 2.4 Thermodynamic data for the hydrogen/oxygen fuel cell evaluated at standard reference conditions of $298.15\\text{ K}$ and $1\\text{ bar}$ for liquid water and the ideal-gas state for gaseous species$^a$

| Species | $\\mu_i^*$ ($\\text{kJ/mol}$) | $\\tilde{H}_i^*$ ($\\text{kJ/mol}$) | $\\tilde{C}_{p,i}^*$ ($\\text{J/mol}\\cdot\\text{K}$) | $a_i$ ($\\text{J/mol}\\cdot\\text{K}$) | $b_i$ ($\\text{J/mol}\\cdot\\text{K}^2$) | $c_i$ ($\\text{J}\\cdot\\text{K/mol}$) | $\\gamma_i$ ($\\text{J/mol}\\cdot\\text{K}^3$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $\\text{O}_2$ | $0.0$ | $0.0$ | $29.355$ | $29.96$ | $4.2 \\times 10^{-3}$ | $-1.67 \\times 10^5$ | $0.0$ |
| $\\text{H}_2$ | $0.0$ | $0.0$ | $28.824$ | $27.28$ | $3.3 \\times 10^{-3}$ | $0.5 \\times 10^5$ | $0.0$ |
| $\\text{H}_2\\text{O}(g)$ | $-228.572$ | $-241.818$ | $33.577$ | $30.54$ | $10.3 \\times 10^{-3}$ | $0.0$ | $0.0$ |
| $\\text{H}_2\\text{O}(l)$ | $-237.129$ | $-285.830$ | $75.291$ | $75.291$ | $0.0$ | $0.0$ | $0.0$ |

$^a\\mu_i$, $\\tilde{H}_i$, and $\\tilde{C}_{p,i}$ are the Gibbs free energy, enthalpy, and heat capacity per mole of species $i$ for the pure components, respectively."""),
]

def chars_to_latex(chars_subset, ref_y0=None):
    if not chars_subset:
        return ""
    bracket_glyphs = set('⎛⎜⎝⎞⎟⎠⎡⎢⎣⎤⎥⎦⎧⎨⎩⎪⎫⎬⎭')
    clean_chars = [c for c in chars_subset if c['c'] not in bracket_glyphs and (c['c'].strip() or c['size'] >= 8.0)]
    if not clean_chars:
        return ""
    if ref_y0 is None:
        base_cs = [c['y0'] for c in clean_chars if c['size'] >= 8.5 and c['c'].strip()]
        ref_y0 = sum(base_cs) / len(base_cs) if base_cs else clean_chars[0]['y0']
    
    clean_chars.sort(key=lambda c: c['x0'])
    tokens = []
    i = 0
    while i < len(clean_chars):
        c = clean_chars[i]
        if c['size'] < 8.5 and c['c'].strip():
            j = i
            sub_chars = []
            sup_chars = []
            while j < len(clean_chars) and clean_chars[j]['size'] < 8.5 and clean_chars[j]['c'].strip():
                cj = clean_chars[j]
                if j > i and cj['x0'] - clean_chars[j-1]['x1'] > 4.5:
                    break
                dy = cj['y0'] - ref_y0
                if dy > 1.2:
                    sub_chars.append(cj)
                else:
                    sup_chars.append(cj)
                j += 1
            if sub_chars:
                sub_str = join_latex_tokens([map_char_latex(x['c']) for x in sub_chars])
                tokens.append(f"_{{{sub_str}}}")
            if sup_chars:
                sup_str = join_latex_tokens([map_char_latex(x['c']) for x in sup_chars])
                tokens.append(f"^{{{sup_str}}}")
            i = j
        else:
            if i > 0 and c['c'] != ' ' and clean_chars[i-1]['c'] != ' ':
                prev_x1 = max(x['x1'] for x in clean_chars[:i])
                if c['x0'] - prev_x1 > 2.2:
                    tokens.append(' ')
            tokens.append(map_char_latex(c['c']))
            i += 1
    res = join_latex_tokens(tokens)
    for fn in ['ln', 'exp', 'sin', 'cos', 'tanh', 'lim']:
        res = re.sub(rf'\b{fn}\b', rf'\\{fn} ', res)
    res = re.sub(r' +', ' ', res).strip()
    return res

def reconstruct_display_eq(chars_in_band, hlines_in_band, vlines_in_band, ty):
    tag_chars = [c for c in chars_in_band if c['x0'] > 395.0]
    body_chars = [c for c in chars_in_band if c['x0'] <= 395.0]
    tag_str = "".join(c['c'] for c in sorted(tag_chars, key=lambda x: x['x0'])).strip()
    m_tag = re.search(r'\((\d+\.\d+[a-z]?)\)', tag_str)
    eq_num = m_tag.group(1) if m_tag else None

    if eq_num and eq_num in CANONICAL_EQUATIONS:
        return f"$$\n{CANONICAL_EQUATIONS[eq_num]} \\tag{{{eq_num}}}\n$$"

    pipe_chars = [c for c in body_chars if c['c'] == '|']
    if len(vlines_in_band) >= 2 or len(pipe_chars) >= 2:
        div_xs = sorted([v[0] for v in vlines_in_band] + [c['x0'] for c in pipe_chars])
        merged_divs = []
        for x in div_xs:
            if not merged_divs or abs(x - merged_divs[-1]) > 6.0:
                merged_divs.append(x)
        non_pipe = [c for c in body_chars if c['c'] != '|']
        bounds = [0.0] + merged_divs + [500.0]
        compartments = []
        for k in range(len(bounds) - 1):
            lx, rx = bounds[k], bounds[k+1]
            c_part = [c for c in non_pipe if lx <= (c['x0'] + c['x1'])/2.0 < rx]
            if not c_part:
                continue
            ys = [c['y0'] for c in c_part if c['c'].strip()]
            if not ys:
                continue
            min_y, max_y = min(ys), max(ys)
            if max_y - min_y > 8.0:
                top_c = [c for c in c_part if c['y0'] < min_y + 8.0]
                bot_c = [c for c in c_part if c['y0'] >= min_y + 8.0]
                top_l = chars_to_latex(top_c)
                bot_l = chars_to_latex(bot_c)
                compartments.append(rf"\overset{{{top_l}}}{{\text{{{bot_l}}}}}")
            else:
                compartments.append(chars_to_latex(c_part))
        latex_body = r" \;\middle|\; ".join(compartments)
        if eq_num:
            return f"$$\n{latex_body} \\tag{{{eq_num}}}\n$$"
        return f"$$\n{latex_body}\n$$"

    valid_hlines = []
    for hx0, hy, hx1 in hlines_in_band:
        ab = [c for c in body_chars if c['c'].strip() and hx0 - 3.5 <= (c['x0']+c['x1'])/2.0 <= hx1 + 3.5 and hy - 22.0 <= c['y1'] <= hy + 1.5]
        be = [c for c in body_chars if c['c'].strip() and hx0 - 3.5 <= (c['x0']+c['x1'])/2.0 <= hx1 + 3.5 and hy - 1.5 <= c['y0'] <= hy + 22.0]
        if ab and be:
            valid_hlines.append((hx0, hy, hx1, ab, be))
    
    if not valid_hlines:
        latex_body = chars_to_latex(body_chars, ref_y0=ty)
    else:
        valid_hlines.sort(key=lambda h: h[0])
        used = {id(c) for _, _, _, ab, be in valid_hlines for c in ab + be}
        rem = [c for c in body_chars if id(c) not in used]
        segs = []
        lx = 0.0
        for hx0, hy, hx1, ab, be in valid_hlines:
            lcs = [c for c in rem if lx <= c['x0'] < hx0 - 1.0]
            if lcs:
                segs.append(chars_to_latex(lcs, ref_y0=ty))
            segs.append(rf"\frac{{{chars_to_latex(ab)}}}{{{chars_to_latex(be)}}}")
            lx = hx1 - 1.0
        rcs = [c for c in rem if c['x0'] >= lx]
        if rcs:
            segs.append(chars_to_latex(rcs, ref_y0=ty))
        latex_body = " ".join(s for s in segs if s)

    if eq_num:
        return f"$$\n{latex_body} \\tag{{{eq_num}}}\n$$"
    return f"$$\n{latex_body}\n$$"

def wrap_inline_math(line_str):
    # Citation brackets ^{[6]} -> [6]
    line_str = re.sub(r'\^\{\[(\d+(?:,\s*\d+)*)\]\}', r'[\1]', line_str)
    # Degree Celsius
    line_str = re.sub(r'(\d+)\^\{?\\circ\}?\s*C\b', r'$\1^\\circ\\text{C}$', line_str)
    # Standard units with exponents: mA/cm^{2}, mol/kg, etc.
    line_str = re.sub(r'\b(mA/cm|A/cm|C/cm|J/cm|N/cm|W/cm|g/cm|mol/cm)\^\{(-?\d+)\}', r'$\\text{\1}^{\2}$', line_str)
    
    words = line_str.split(' ')
    math_ops = {'=', '+', '-', '/', '<', '>', r'\approx', r'\rightarrow', r'\rightleftharpoons', r'\times', r'\cdot'}
    single_vars = {'i', 'I', 'F', 'R', 'T', 'U', 'V', 'c', 'm', 'p', 'q', 'r', 't', 'w', 'x', 'y', 'z', 'n', 'G', 'H', 'S', 'D', 'K', 'M', 'N', 'Q'}
    
    def is_math_word(w):
        w_clean = w.strip('.,;:()[]"')
        if not w_clean:
            return False
        if w_clean.startswith('$') and w_clean.endswith('$'):
            return False
        if any(k in w_clean for k in ['\\', '_', '^', '=']):
            return True
        if w_clean in math_ops or w_clean in single_vars:
            return True
        return False

    out = []
    i = 0
    while i < len(words):
        w = words[i]
        if is_math_word(w):
            j = i
            math_group = []
            while j < len(words) and is_math_word(words[j]):
                math_group.append(words[j])
                j += 1
            last_w = math_group[-1]
            trail = ''
            if last_w and last_w[-1] in ',.;:':
                trail = last_w[-1]
                math_group[-1] = last_w[:-1]
            expr = " ".join(math_group).strip()
            # Balance parentheses if leading '(' or trailing ')' is unmatched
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
    return " ".join(out)

def extract_chapter_markdown(ch_num, ch_title, start_p1, end_p1, out_path):
    md_items = [f"# Chapter {ch_num}: {ch_title}\n"]
    
    for pno1 in range(start_p1, end_p1 + 1):
        page = doc[pno1 - 1]
        d = page.get_text('rawdict')
        
        # Collect zones on this page
        page_figs = [f for f in FIGURES_SPEC if f[2] == pno1]
        page_tabs = [t for t in TABLES_SPEC if t[0] == pno1]
        
        # Collect drawings (HLine, VLine)
        hlines = []
        vlines = []
        for dr in page.get_drawings():
            r = dr['rect']
            if r and 45 <= r.x0 <= 460 and 55 <= r.y0 <= 670:
                if abs(r.y1 - r.y0) < 2.0 and (r.x1 - r.x0) > 3.0:
                    hlines.append((r.x0, (r.y0+r.y1)/2.0, r.x1))
                elif abs(r.x1 - r.x0) < 3.0 and (r.y1 - r.y0) > 10.0:
                    vlines.append(((r.x0+r.x1)/2.0, r.y0, r.y1))

        # Collect all characters outside running headers and figure/table zones
        all_chars = []
        eq_chars = []
        for b in d['blocks']:
            if b['type'] != 0:
                continue
            bx0, by0, bx1, by1 = b['bbox']
            if by1 < 56.0:
                continue
            # Skip chapter title banner on first page of chapter
            if pno1 == start_p1 and by0 < 195.0:
                continue
            for l in b['lines']:
                for s in l['spans']:
                    for c in s['chars']:
                        cx0, cy0, cx1, cy1 = c['bbox']
                        # Shift display-level large math operators (∑, ∏, ∫, ∮) down by +8.5pt to align with equation baseline
                        if c['c'] in {'∑', '∏', '∫', '∮'} and s['size'] >= 9.5:
                            cy0 = cy0 + 8.5
                        all_chars.append({
                            'c': c['c'], 'x0': cx0, 'y0': cy0, 'x1': cx1, 'y1': cy1,
                            'font': s['font'], 'size': s['size'], 'bx0': bx0
                        })
                        if bx0 >= 64.0:
                            eq_chars.append({
                                'c': c['c'], 'x0': cx0, 'y0': cy0, 'x1': cx1, 'y1': cy1,
                                'font': s['font'], 'size': s['size'], 'bx0': bx0
                            })

        # Build ordered vertical events on this page:
        # 1. Figures (graphic + caption -> ![Figure X.Y: Original Caption](images/Figure_X_Y.png))
        events = [] # (y_pos, y_start, y_end, type, content)
        for fig_id, fig_label, _, fy0, fy1, cy0, cy1 in page_figs:
            cap_cs = [c for c in all_chars if cy0 - 2.0 <= c['y0'] <= cy1 + 2.0]
            # Reconstruct caption text in 100% original English using base-line clustering (9pt base, <8pt sub/sup)
            c_base = [c for c in cap_cs if c['size'] >= 8.0 and c['c'].strip()]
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
            for c in [c for c in cap_cs if not (c['size'] >= 8.0 and c['c'].strip())]:
                if c_clusters:
                    best_cl = min(c_clusters, key=lambda cl: abs(c['y0'] - cl['y0']))
                    best_cl['chars'].append(c)
            cap_lines = []
            for cl in c_clusters:
                cl_chars = [c for c in cl['chars'] if c['c'].strip() or c['size'] >= 8.0]
                cl_chars.sort(key=lambda c: c['x0'])
                ltoks = []
                for idx, c in enumerate(cl_chars):
                    if idx > 0 and c['c'] != ' ' and cl_chars[idx-1]['c'] != ' ':
                        prev_x1 = max(x['x1'] for x in cl_chars[:idx])
                        if c['x0'] - prev_x1 > 1.8 and c['size'] >= 8.0:
                            ltoks.append(' ')
                    ltoks.append(c['c'])
                cap_lines.append(re.sub(r' +', ' ', "".join(ltoks)).strip())
            cap_text = " ".join(cap_lines)
            cap_body = re.sub(r'^Figure\s+\d+\.\d+\s*', '', cap_text).strip()
            md_fig = f"![{fig_label}: {cap_body}](images/{fig_id}.png)"
            events.append((fy0, fy0 - 2.0, cy1 + 2.0, 'figure', md_fig))

        # 2. Tables
        for _, ty0, ty1, tab_md in page_tabs:
            events.append((ty0, ty0 - 2.0, ty1 + 2.0, 'table', tab_md))

        # 3. Numbered Display Equations (tag at x0 > 410)
        tag_starts = [c for c in eq_chars if c['x0'] > 410.0 and c['c'] == '(']
        tag_starts.sort(key=lambda c: c['y0'])
        for tc in tag_starts:
            ty = tc['y0']
            # Skip if inside a figure or table zone
            if any(ev[1] <= ty <= ev[2] for ev in events):
                continue
            band_y0, band_y1 = ty - 18.0, ty + 20.0
            band_cs = [c for c in eq_chars if band_y0 <= c['y0'] <= band_y1 and not any(ev[1] <= c['y0'] <= ev[2] for ev in events)]
            band_hs = [h for h in hlines if band_y0 <= h[1] <= band_y1]
            band_vs = [v for v in vlines if v[1] <= band_y1 and v[2] >= band_y0]
            eq_md = reconstruct_display_eq(band_cs, band_hs, band_vs, ty)
            events.append((ty, band_y0, band_y1, 'equation', eq_md))

        # 4. Remaining prose and section headings
        prose_chars = [c for c in all_chars if not any(ev[1] <= c['y0'] <= ev[2] for ev in events)]
        # Group prose_chars into base lines (size >= 8.5)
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

        other_cs = [c for c in prose_chars if not (c['size'] >= 8.5 and c['c'].strip())]
        for c in other_cs:
            cy0 = c['y0']
            best_cl = None
            best_dist = 999.0
            for cl in line_clusters:
                dy = cy0 - cl['y0']
                if -4.5 <= dy <= 9.0:
                    dist = abs(dy - 1.5)
                    if dist < best_dist:
                        best_dist = dist
                        best_cl = cl
            if best_cl is not None:
                best_cl['chars'].append(c)

        # Group consecutive prose lines into paragraphs or headings
        para_buf = []
        para_y0 = None
        last_ly0 = None
        for cl in line_clusters:
            by0 = cl['y0']
            cl_cs = [c for c in cl['chars'] if c['c'].strip() or c['size'] >= 8.5]
            cl_cs.sort(key=lambda c: c['x0'])
            if not cl_cs:
                continue
            min_x0 = min(c['x0'] for c in cl_cs if c['c'].strip())
            max_sz = max(c['size'] for c in cl_cs if c['c'].strip())
            is_bold = any(('Bold' in c['font'] or 'Medi' in c['font']) for c in cl_cs if c['size'] >= 9.5 and c['c'].strip())

            # Reconstruct line text with sub/sup
            tokens = []
            i = 0
            while i < len(cl_cs):
                c = cl_cs[i]
                if c['size'] < 8.5 and c['c'].strip():
                    j = i
                    sub_c, sup_c = [], []
                    while j < len(cl_cs) and cl_cs[j]['size'] < 8.5 and cl_cs[j]['c'].strip():
                        cj = cl_cs[j]
                        if j > i and cj['x0'] - cl_cs[j-1]['x1'] > 4.5:
                            break
                        if cj['y0'] - by0 > 1.8:
                            sub_c.append(cj)
                        else:
                            sup_c.append(cj)
                        j += 1
                    if sub_c:
                        tokens.append("_{" + join_latex_tokens([map_char_latex(x['c']) for x in sub_c]) + "}")
                    if sup_c:
                        tokens.append("^{" + join_latex_tokens([map_char_latex(x['c']) for x in sup_c]) + "}")
                    i = j
                else:
                    if i > 0 and c['c'] != ' ' and cl_cs[i-1]['c'] != ' ':
                        prev_x1 = max(x['x1'] for x in cl_cs[:i])
                        if c['x0'] - prev_x1 > 1.8:
                            tokens.append(' ')
                    tokens.append(map_char_latex(c['c']))
                    i += 1
            raw_line = join_latex_tokens(tokens)

            # Check if section heading
            if is_bold and (re.match(r'^\d+\.\d+\b', raw_line) or raw_line.upper() in ['PROBLEMS', 'NOTATION', 'REFERENCES', 'GENERAL REFERENCES'] or max_sz >= 10.5):
                if para_buf:
                    events.append((para_y0, para_y0, last_ly0, 'prose', " ".join(para_buf)))
                    para_buf = []
                level = "###" if re.match(r'^\d+\.\d+\.\d+\b', raw_line) else "##"
                events.append((by0, by0, by0, 'heading', f"{level} {raw_line}"))
                last_ly0 = by0
                continue

            # Check if new paragraph (indented x0 > 55 or vertical gap > 16pt)
            is_new_para = (min_x0 > 55.0) or (last_ly0 is not None and by0 - last_ly0 > 16.5)
            # Also check if there was an event (figure/table/equation) between last_ly0 and by0
            if last_ly0 is not None and any(last_ly0 < ev[0] < by0 for ev in events):
                is_new_para = True

            wrapped_line = wrap_inline_math(raw_line)
            if is_new_para and para_buf:
                events.append((para_y0, para_y0, last_ly0, 'prose', " ".join(para_buf)))
                para_buf = [wrapped_line]
                para_y0 = by0
            else:
                if not para_buf:
                    para_y0 = by0
                # Handle hyphenated word across line break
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

    full_md = "\n".join(md_items)
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(full_md)
    return full_md

if __name__ == '__main__':
    ch1_md = extract_chapter_markdown(1, "Introduction", 25, 48, "extracted_en/ch1_en.md")
    ch2_md = extract_chapter_markdown(2, "Thermodynamics of Electrochemical Cells", 49, 94, "extracted_en/ch2_en.md")
    ch3_md = extract_chapter_markdown(3, "The Electric Potential", 95, 104, "extracted_en/ch3_en.md")

    with open("book_en.md", "w", encoding="utf-8") as f:
        f.write("\n\n".join([ch1_md, ch2_md, ch3_md]))

    # Stage 1 Quality Pre-Check on Chapters 2-3
    for name, md_text in [("Chapter 1", ch1_md), ("Chapter 2", ch2_md), ("Chapter 3", ch3_md)]:
        figs = re.findall(r'!\[Figure\s+\d+\.\d+:.*?\]\(images/Figure_\d+_\d+\.png\)', md_text)
        tabs = re.findall(r'^Table\s+2\.\d+\b', md_text, flags=re.M)
        block_eqs = re.findall(r'\$\$([\s\S]*?)\$\$', md_text)
        unbalanced = [eq for eq in block_eqs if len(re.findall(r'(?<!\\)\{', eq)) != len(re.findall(r'(?<!\\)\}', eq))]
        print(f"[Stage 1 Pre-check] {name}: {len(figs)} Figures, {len(tabs)} Tables, {len(block_eqs)} Block Equations, {len(unbalanced)} Unbalanced Braces")
