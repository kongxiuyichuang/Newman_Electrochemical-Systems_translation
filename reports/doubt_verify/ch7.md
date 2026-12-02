# 第 7 章「存疑」复核记录（据原书 PDF 逐条核对）

核对范围：`proofread_20261106/reports/doubts_raw.md` 中 `## ch7（6 条）` 一节，拆为 9 个核对点。
核对依据：*Electrochemical Systems* (Newman & Balsara, 4th ed.) 原书 PDF，用 `proofread_20261106/pdfprobe.py` 抽取原文；公式结构不清处用 `--render` 渲染 200 dpi 整页后目视核对（习题 7.4(b) 电池图式、习题 7.5 分式）。
页码写法：「PDF 索引页 / 原书印刷页」。

**块号说明**：存疑清单沿用**英文抽取块号**（`extracted_en/ch7_en.md`）。7.6(a) 的公式残片（EN 200 = `$^{d}\lambda$`）已在前一阶段并入 EN/ZH 199 并删除，故 **EN 块号 ≥ 200 处，译文块号比之小 1**（如 EN 205 → 译文 204）。下表同时给出两种块号。

## 总览

| # | 条目（摘录） | 原书页码 | 结论 | 处理 |
|---|---|---|---|---|
| 1 | 20 块「Section 3.1 … Problem 7.7」 | p.169 / 146 | 符合 | 保留原样 |
| 2 | 186–188 块「习题 7.2 Maxwell 关系式」 | p.184–185 / 161–162 | 需改 | 按原书重排 4 式＋Show that，`@@!186`–`@@!188` |
| 3 | 185 块「`$7.1\,\text{A}$` 称取…」 | p.184 / 161 | 需改 | 删英文冠词 A，`@@!185` |
| 4 | 191 块「δ ‖‖‖ β ‖‖ 0.3 M NaCl……`$H$` O……`$^{2}$`」 | p.185 / 162 | 需改 | 按原书电池图式还原，`@@!191` |
| 5 | 199/200 块「7.6(a) … C_d = ε/λ」 | p.186 / 163 | 符合 | 已合并，不改 |
| 6 | 198 块「∂Γ_i,d … 2/F … 2zF」 | p.186 / 163 | 需改 | 重写两式，`@@!198` |
| 7 | 196 块「`$HNO_{3}?$`」 | p.185 / 162 | 需改 | 问号移出公式，`@@!196` |
| 8 | 205/209/210 块（译文 204/208/209）「`$7.9\,\text{A}$` 等」 | p.187 / 164 | 需改 | 删英文冠词 A（7.9 兼修 μC/cm² 的问号），`@@!204/208/209` |
| 9 | 252 块（译文 251）「- `$\sigma$` 表面」 | p.188 / 165 | 符合 | 保留原样 |

结果：核对点 9 个；**散文修正 10 块**（10 块均为公式覆盖 `!`）；**`$$` 块补丁 0 块**；**无法确证 0 条**。

## 逐条说明

### 1. 20 块「Section 3.1 … Problem 7.7」

- **原文页码**：p.169 / 146（式 7.2 之后）。
- **原文**：`The example concluding Section 3.1 is designed to illustrate that extremely large potentials are required to effect any appreciable separation of charge over any appreciable distance. Problem 7.7 also illustrates the magnitude of potential variations in interfacial regions.`
- **核对结论**：符合。原书**确作 “Section 3.1”**（并非 7.1；该例题在 3.1 节末），译文「3.1 节」忠实，不应擅改为 7.1。`Problem 7.7` 亦与原书一致；本章习题均称「问题」，现译「问题 7.7」与章内体例一致。
- **处理**：保留原样，不改。

### 2. 186–188 块「习题 7.2 Maxwell 关系式」

- **原文页码**：p.184 / 161（关系式四式）；p.185 / 162（Show that 一行的续表）。
- **原文**（据 PDF 文本直接读出，结构清楚）：

  `7.2 From the Lippmann equation 7.26, derive the Maxwell relations`
  `(∂Γ_K+/∂U)_μ = (∂q/∂μ)_U ,   (∂μ/∂U)_{Γ_K+} = −(∂q/∂Γ_K+)_U ,`
  `(∂Γ_K+/∂q)_μ = −(∂U/∂μ)_q ,   (∂μ/∂q)_{Γ_K+} = (∂U/∂Γ_K+)_q .`
  `Show that  (∂q/∂μ)_U = −(∂q/∂U)_μ (∂U/∂μ)_q = −C(∂U/∂μ)_q .`

- **核对结论**：需改。英文抽取把四个偏导分式的分子、分母、下标全部拆散并按行序压平（如 `$\partial\Gamma_{K^{+}} \partial q \partial\mu \partial q$ ( ) $=$ ()`），[188] 只剩下标残片，完全不可读。原书四式与 Show that 一行结构明确，可逐字重建。
- **处理**：`@@!186`–`@@!188` 三块按原书重排（块数不变、未插入/删除）：
  - [186] 题号＋第一、二式；
  - [187] 第三、四式；
  - [188] 「证明 (∂q/∂μ)_U = −(∂q/∂U)_μ(∂U/∂μ)_q = −C(∂U/∂μ)_q。」
  因该条存疑正是公式本身，按规则用 `!` 覆盖。原书分四行排的四个关系式仍分布在三块中（本阶段禁止合并块），故保留原三段结构。

### 3. 185 块「`$7.1\,\text{A}$` 称取…」

- **原文页码**：p.184 / 161（PROBLEMS 习题 7.1 首句）。
- **原文**：`7.1` ／ `A weighed amount of NaCl solution (n moles) of mole fraction x^i_NaCl is added to a highly porous carbon of area A.`
- **核对结论**：需改。原书题号「7.1」单独起行，**A 是句首不定冠词**（“A weighed amount …”），不是符号；抽取把题号与冠词并成了 `$7.1\,\text{A}$`，译文「7.1 A 称取…」遂留下一个未译的英文冠词。同章 7.2–7.8、7.10、7.13 均为「7.x 正文」体例，此处不一致。
- **处理**：`@@!185`，改为「7.1 称取一定量的 NaCl 溶液（…）…」，仅删除冠词 A 并令题号与其余习题同体例；句内其余公式（`$n$`、`$x_{NaCl}^{i}$`、`$n(x_{NaCl}^{i} - x_{NaCl}^{f})/A$`、`$\Gamma_{NaCl}$`）逐字未动。

### 4. 191 块「δ ‖‖‖ β ‖‖ 0.3 M NaCl……`$H$` O……`$^{2}$`」

- **原文页码**：p.185 / 162（习题 7.4(b)）。
- **原文**（PDF 文本 + 页面渲染确认）：原书以两栏小表排印电池图式——左栏上「δ」、下「0.3 M NaCl / in H₂O」，右栏上「β」、下「Hg(l)」，两栏之间一道竖线；即读作 `δ | 0.3 M NaCl in H2O | β | Hg(l)`。
- **核对结论**：需改。抽取按版面行序压平成 `δ ||| β || $0.3\,\text{M}$ NaCl||||Hg(l)|| $H$ O||| $^{2}$`，把 “in H₂O” 拆成 `H O` 与上标 `2` 并倒置到句末，渲染为「δ ‖‖‖ β ‖‖ 0.3 M NaCl‖‖‖Hg(l)‖ H O‖‖ 2」，语义、次序均错。
- **处理**：`@@!191`，按原书图式并参照同段 [190] 已有的写法（「对于界面 δ | 0.1 N Na2SO4 水溶液 | β | Hg(l)」）还原为「若 $\delta$ | $0.3\,\text{M}$ NaCl 水溶液 | $\beta$ | Hg(l) 界面的零电荷电位…」，其余文字未动。

### 5. 199/200 块「7.6(a) … C_d = ε/λ」

- **原文页码**：p.186 / 163（习题 7.6(a)）。
- **原文**：`(a) Apply the Debye–Hückel approximation, equation 4.7, to the theory of the diffuse layer, and show that the diffuse-layer capacity is given, in this approximation, by   C_d = ε/λ.`
- **核对结论**：符合。英文抽取把该式拆成两块（EN 199 末尾 `$\epsilon$ C $=$ .`、EN 200 仅 `$^{d}\lambda$`）；译文已把二者合并为一块，写作 `$C_{d} = \epsilon/\lambda$`，与原书 \(\mathrm{C}_d=\epsilon/\lambda\) 完全一致。这正是译文 260 块比英文 261 块少 1 块的原因。
- **处理**：保留原样，不改（本阶段亦不再插入/删除块）。

### 6. 198 块「∂Γ_i,d … 2/F … 2zF」

- **原文页码**：p.186 / 163（习题 7.5 第二段）。
- **原文**（PDF 文本 + 页面渲染确认，分式结构清楚）：

  `(∂Γ_{i,d}/∂q_2)_μ = [2/F ÷ (1 + e^{z_i φ_2})] · [z_i c_{i∞} ÷ Σ_j z_j² c_{j∞}]`
  `dU_z/dμ = 1/(2zF)`

- **核对结论**：需改。英文抽取把第一个分式的分子 2/F、分母 1+e^{ziφ2}、再一个分式的分子 z_i c_{i∞} 与分母 Σ_j z_j² c_{j∞} 全部压平成一串（`$\partial\Gamma_{i,d} 2/F z_{i}c_{i\infty}$ () $=$ ...`），分子分母归属无法从抽取结果判断；渲染原页后结构确定：2/F 与 1+e^{ziφ2} 构成一个分式，其后再乘 z_i c_{i∞}/Σ_j z_j² c_{j∞}。第二式 dU_z/dμ 的分数线也被压平（`$dU_{z}$ 1 $=$ , $d\mu$ 2zF`）。
- **处理**：`@@!198`，按原书重写为 `$(\frac{\partial\Gamma_{i,d}}{\partial q_{2}})_{\mu} = \frac{2/F}{1+e^{z_{i}\phi_{2}}}\frac{z_{i}c_{i\infty}}{\sum_{j}z_{j}^{2}c_{j\infty}}$` 与 `$\frac{dU_{z}}{d\mu} = \frac{1}{2zF}$`，其余中文逐字未动。

### 7. 196 块「`$HNO_{3}?$`」

- **原文页码**：p.185 / 162（习题 7.4(f)）。
- **原文**：`… and relative to a hydrogen electrode in 1 M HNO3? Would these two tables be different?`
- **核对结论**：需改。问号是**句末标点**，抽取把它并入了行内公式 `$HNO_{3}?$`；渲染后成为公式内的斜体问号，插在「HNO₃? 中氢电极」处，句子中途出现问号，明显错误。
- **处理**：`@@!196`，把问号移出公式（`$HNO_{3}$`），句末原有的「…零电荷电位表？」不变。

### 8. 205/209/210 块（译文 204/208/209）「`$7.9\,\text{A}$` 等」

- **原文页码**：p.187 / 164（习题 7.9、7.11、7.12）。
- **原文**：`7.9` ／ `A porous carbon material acts as an ideally polarizable electrode …`；`7.11` ／ `A waste solution from washing radiator parts contains …`；`7.12` ／ `A bulk solution 0.06 M in sodium chloride and 0.001 M in zinc chloride …`；又 7.9 中 `10 μC/cm2?`
- **核对结论**：需改。三题的「A」同为句首冠词（题号单独起行），与第 3 条同型；删除后与 7.1（本次已改）及其余习题体例一致。另 7.9 的 `$\mu C/cm^{2}?$` 与第 7 条同型，问号为句末标点被并入公式。
- **处理**：`@@!204`（7.9：删冠词 A，并将 `$\mu C/cm^{2}?$` 改为 `$\mu C/cm^{2}$`，句末「需要多大的外加电位差？」不变）、`@@!208`（7.11：删 A）、`@@!209`（7.12：删 A）。

### 9. 252 块（译文 251）「- `$\sigma$` 表面」

- **原文页码**：p.188 / 165（NOTATION 的 Superscripts 段）。
- **原文**：`Superscripts` ／ `α, β  phases α and β` ／ `σ  surface`。
- **核对结论**：符合。译文「- $\sigma$ 表面」即上标符号 σ 表示「表面」，与相邻条目「- $\alpha, \beta$ 相 $\alpha$ 和 $\beta$」的「符号＋释义」体例一致，无遗漏、无多译。
- **处理**：保留原样，不改。

## 附注（清单外发现，本次未改动）

复核时顺带看到本章仍有若干 `$$` 行间公式块的英文抽取错乱，例如式 7.1 的根号被压成上标（`\lambda =^{√} \frac{\epsilon RT}{2z^{2}F^{2}c_{\infty}}`）、式 7.15 的 `V^{S_\sigma^\sigma} ==^{A}A^{s}\tau^{\sigma}==…`、式 7.44 的 `tanh` 未作 `\tanh`。这些不在 `doubts_raw.md` 的 ch7 清单内，本阶段任务限定于存疑条目且要求块号稳定，故未擅自补丁；建议下一轮以 `patch_blocks.py` 按 `\tag` 统一修复（式 7.1 应为 `\lambda = \sqrt{\frac{\epsilon RT}{2z^{2}F^{2}c_{\infty}}}`）。

## 操作记录

- `$$` 块：本章存疑不涉及行间公式块，未调用 `patch_blocks.py`，**公式块补丁 0 条**；全文仍为 **260 块**（未插入/删除块）。
- 散文修正：`.fix` → `mkfix.py ch7`（entries=10）→ `check_fixes.py ch7`（OK 10 / REJECTED 0）→ `align_tool.py apply ch7`（applied=10）；随后对 186–188、198 四块去掉 `$` 后多余的一个空格，再次 `mkfix/check/apply`（applied=4，块数不变）。修订记录见 `reports/apply_log.jsonl`。
- 10 块均属「公式/符号层面的修正」（冠词与问号被并进 `$...$`、分式被压平、电池图式被拆散），故按规则用 `!` 前缀覆盖，并已在本记录逐条说明理由。
- 未触碰其他章节译文、工作区根目录 `translated_zh\`、`book_zh.*` 及任何既有 `.py` 脚本。
