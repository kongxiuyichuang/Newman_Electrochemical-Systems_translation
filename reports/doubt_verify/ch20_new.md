# 第 20 章「上轮新发现存疑项」终审处理记录（本轮新增）

处理范围：`reports/new_doubts.md` 中 `## ch20（2 段）` 一节。
该节实含 1 个可执行条目（习题 20.4 的速率方程残片）；第二段是收集脚本切分留下的空标题残行
（`- ## 附注（清单外，未改动）`，其下无正文），无对应待办。

依据：原书 PDF 文字层（`pdfprobe.py`，p.455 / 书页 432）+ 300 dpi 裁切渲染（`work/_ch20_n.png`）目视确认。
块号以现行 `translated_zh/ch20_zh.md` 为准（96 块，与上轮一致）。

## 总览

| # | 条目 | 记录的块号 | 现行块号 | 原书页码 | 结论 | 处理 |
|---|---|---|---|---|---|---|
| 1 | 习题 20.4 速率方程被抽取拆成行内残片 | @@64（按文字定位） | 64 | p.455 / 432 | 需改（可确证） | 散文块 64 用 `@@!` 覆盖，重排为完整行内公式 |

结果：散文修正 1 块；`$$` 行间公式补丁 0 条；图注补丁 0 条；无法确证 0 条；判定「符合」未改 0 条。
块数 96 → 96，未插入/删除块，块号未变（与 `reviewed_20261106/translated_zh/ch20_zh.md` 逐块比对，仅 64 块不同）。

## 逐条说明

### 1. 习题 20.4 的速率方程（现行块 64）

- **原文页码**：p.455 / 432。
- **原文（PDF 文字层）**：
  `20.4 Using the ferrous–ferric redox reaction Fe2+ ⇌ Fe3+ + e− in an excess of supporting electrolyte as an example, show that equations 8.23 and 8.24 can be rearranged to yield the rate equation`
  `i = i∞0 { c10/c1∞ exp [ (1 −β)nF/RT η ] − c20/c2∞ exp [ −βnF/RT η ] } ,`
  `where species 1 is the ferrous ion, species 2 is the ferric ion, η is the total overpotential ηs + ηc, and i∞0 is the exchange current density at the bulk composition, having the composition dependence i∞0 = nFk^{1−β}_c k^β_a c^β_1∞ c^{1−β}_2∞ if the rules for reaction orders after equation 8.28 are followed.`
- **300 dpi 渲染目视确认**（`work/_ch20_n.png`）：外层为**花括号** `{ }`；两个 exp 的方括号内为**分式**（分子 `(1−β)nF` 或 `−βnF`，分母 `RT`），其后紧跟 `η`；
  第一项系数 `c₁₀/c₁∞`、第二项系数 `c₂₀/c₂∞`；式末有逗号。交换电流密度写作 `i₀^∞`（上标 ∞、下标 0）。
- **修订前译文（块 64 残片段）**：
  `…可给出速率方程 $c_{10} (1 - \beta)nF c_{20} \beta nF$ $i = i^{\infty}$ { $exp$ [ $\eta] - exp [- \eta]}$ , $^{0} c_{1\infty} RT c_{2\infty} RT$，其中…`
  式中 `c₁₀/c₁∞`、`c₂₀/c₂∞`、两个 exp 的指数分式、`i` 与 `i₀^∞` 的对应关系全部错位，读者无法复原。
- **核对结论**：需改，且修复对象正是行内公式 token 本身，故只能用 `@@!64` 强制覆盖。
- **处理**（块 64 整块重写，散文文字逐字保留，仅替换公式残片段）：
  `$i = i_{0}^{\infty}\{ \frac{c_{10}}{c_{1\infty}}\exp[ \frac{(1 - \beta)nF}{RT}\eta ] - \frac{c_{20}}{c_{2\infty}}\exp[ -\frac{\beta nF}{RT}\eta ] \}$`
  - 后文 `$i_{0}^{\infty} = nFk_{c}^{1-\beta} k_{a}^{\beta} c_{1\infty}^{\beta}c_{2\infty}^{1-\beta}$` 与原书一致，逐字未动。
  - 句读：公式后的逗号保留为中文「，」（与原书 `,` 对应），其余「其中物种 1 为亚铁离子…」一字未改。
- **排印限制说明（重要）**：外层花括号在 `stage4_compile_pdf.latex_to_typst_math` 中被统一映射为圆括号
  （该转换器第 384 行 `s.replace('{','(')`；`\left\{` 更会退化成 `"left" \(`，见第 19 章 19.32/19.33 的既有残迹）。
  故成书渲染为 `i = i₀^∞( … )`。这与第 9 章 9.32/9.33 等以 `{…}` 书写、实际渲染为 `(…)` 的既有体例一致；
  若要真正输出花括号需改转换器（属禁止改动的 `.py` 脚本），本轮不做，登记备查。
- **渲染验证**：用 `stage4_compile_pdf.markdown_to_typst` + `build_pdf.fix_math_artifacts` 将修订后的
  `ch20_zh.md` 编译为 `work/_ch20_check.pdf`（9 页），第 7 页（索引 6）渲染图 `work/_ch20_chk_final.png` 显示
  `i = i₀^∞( (c₁₀/c₁∞) exp[((1−β)nF/RT)η] − (c₂₀/c₂∞) exp[(−βnF/RT)η] )`，与原书结构一致，无溢出、无乱码、无 `"left"` 类残字。

## 未改动项（清单外，登记备查）

1. **表 20.1 / 表 20.2 的题注与脚注仍为英文抽取残形**：如 `Table 20.2 Values of concentration overpotential etac (in mV)…`
   （原书 p.454 / 431 为 `…concentration overpotential ηc (in mV)…`），脚注 `a ar = c∞H+ /2c∞ SO2-. bEquation20.154. cEquation20.17.`
   亦被压平（原书为 `a r = c∞_H+/2c∞_SO4²⁻.`、`b Equation 20.15.`、`c Equation 20.17.`）。
   表题属受保护块（`Table ` 前缀），且「图注/表题保持英文」为既定规范，`patch_fixed.py` 只处理 `![Figure …]` 图注块；
   上轮记录亦明确「属既有排版问题，不在本次范围」。本轮未动。
2. 其余散文段落（20.1–20.17 的文字部分）本轮未逐句重审，抽查与原文一致，无新发现。

## 操作记录

- 散文修正：`work/ch20_new.fix`（1 条，带 `!`）→ `mkfix.py ch20`（entries=1，empty(delete)=0）
  → `check_fixes.py ch20`（OK 1 / REJECTED 0）→ `align_tool.py apply ch20`（applied=1，rejected=0），记录见 `reports/apply_log.jsonl`。
- `$$` 行间公式：本章本轮无补丁，未调用 `patch_blocks.py`（`patched = 0`）；图注：未调用 `patch_fixed.py`。
- 块数稳定：96 → 96；与 `reviewed_20261106/translated_zh/ch20_zh.md` 逐块比对，仅第 64 块不同。
- 核对用图：`work/_ch20_n.png`（原书 p.455 裁切，300 dpi）、`work/_ch20_chk_final.png`（修订后编译稿渲染）。
- 未触碰其他章节译文、工作区根目录 `translated_zh\`、`book_zh.*` 及任何 `.py` 脚本。
