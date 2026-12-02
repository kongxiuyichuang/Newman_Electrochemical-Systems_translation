# 第 4 章「存疑」复核记录（据原书 PDF 逐条核对）

核对范围：`proofread_20261106/reports/doubts_raw.md` 中 `## ch4（4 条）` 一节，拆为 9 个核对点。
核对依据：*Electrochemical Systems* (Newman & Balsara, 4th ed.) 原书 PDF，用 `proofread_20261106/pdfprobe.py` 抽取原文/渲染页面。
页码写法：「PDF 索引页 / 原书印刷页」。

## 总览

| # | 条目（摘录） | 原书页码 | 结论 | 处理 |
|---|---|---|---|---|
| 1 | 93 块「…4πε RTa 应当很小」 | p.110 / 87 | 需改 | 公式断口合并，`@@!93` |
| 2 | 96 块「对小参数 … RTa 得到了级数展开」 | p.111 / 88 | 需改 | 公式断口合并，`@@!96` |
| 3 | 36 块「Φ(r = a) dq」 | p.107 / 84 | 符合 | 保留原样 |
| 4 | 122 块「ln(γ₊₋/γCaCl₂」 | p.113 / 90 | 需改 | 补右括号，`@@!122` |
| 5 | 139 块「Ba√I 趋近于 a/λ」 | p.116 / 93 | 符合 | 保留原样 |
| 6 | 上一分片 193 块 bisulfate 误译 | p.119 / 96 | 符合 | 不改（现译已正确） |
| 7 | 275 块「阿伏伽德罗数」 | p.126 / 103 | 符合 | 保留原样 |
| 8 | 262/263 块单位 nm | p.126 / 103 | 符合 | 保留原样 |
| 9 | 312/314 块「el / *」下标标签 | p.126 / 103 | 符合 | 保留原样 |

结果：散文修正 3 条，公式块补丁 0 条，无法确证 0 条。

## 逐条说明

### 1. 93 块「…zᵢz_c eF/4πε RTa 应当很小」

- **原文页码**：p.110 / 87（4.3 节首段）。
- **原文**：`Its validity depends on the magnitude of ziFΦ/RT being small compared to unity, and this means that zizceF/4𝜋𝜖RTa should be small.`（原书整式排作一个行内分式，`RTa` 与分子同属该式，R、T 均为斜体变量。）
- **核对结论**：需改。英文抽取把该式截成 `$z_{i}z_{c}eF/4\pi\epsilon$` + 纯文本 `RTa`，译文沿用断口后，R、T 变为正体正文，且 `/4πε` 与 `RTa` 之间语义断裂。
- **处理**：用 `@@!93` 覆盖，将断口合并为单一公式 `$z_{i}z_{c}eF/4\pi\epsilon RTa$`（其余文字逐字未动）。因该条存疑正是公式本身，按规则用 `!` 前缀；公式外文字与原段完全一致。

### 2. 96 块「对小参数 …zᵢz_c eF/4πε RTa 得到了级数展开」

- **原文页码**：p.111 / 88。
- **原文**：`Gronwall et al.[2] and La Mer et al.[3] obtained series expansions for small values of parameter zizceF/4𝜋𝜖RTa.`
- **核对结论**：需改，理由同第 1 条，属同一断口的第二次出现。
- **处理**：`@@!96`，合并为 `$z_{i}z_{c}eF/4\pi\epsilon RTa$`，其余文字未动。

### 3. 36 块「Φ(r = a) dq」

- **原文页码**：p.107 / 84。
- **原文**：`The work required to bring an element of charge dq from infinity to a distance r = a from a central ion is Φ(r = a) dq.`（页面渲染确认：`a` 在原书中为斜体参数。）
- **核对结论**：符合。译文作 `$\Phi(r =$ a) $dq$`，把参数 a 留在数学环境之外，渲染结果仍为 “Φ(r = a) dq”，与原文句义、符号次序一致；本章他处（如「$r =$ a 处」）一律按正体参数 a 处理，此处保持同一体例，故不改。
- **处理**：保留原样。

### 4. 122 块「ln(γ₊₋/γCaCl₂」

- **原文页码**：p.113 / 90。
- **原文**：`Pitzer and Brewer[13] use one electrolyte as a reference and treat ln (γ₊₋/γ_KCl) or ln(γ₊₋/γ_CaCl₂).`
- **核对结论**：需改。原书该式有右括号；英文抽取把它甩到数学环境外（`$...$ )`），译文则整个丢失，成为 `$ln(\gamma_{+-}/\gamma_{CaCl_{2}}$ 。`，句子在括号未闭合处断掉。
- **处理**：`@@!122`，改为 `$ln(\gamma_{+-}/\gamma_{CaCl_{2}})$。`（补右括号、去掉句号前空格；同段 `$ln (\gamma_{+-}/\gamma_{KCl})$` 未动）。

### 5. 139 块「Ba√I 趋近于 a/λ」

- **原文页码**：p.116 / 93。
- **原文**：`The third term on the right in equation 4.43 represents the electrical contribution expressed by equation 4.14, Ba√I approaching a/λ as the ionic strength approaches zero.`
- **核对结论**：符合。原文确实以 `Ba√I approaching a/λ as the ionic strength approaches zero` 表述，译文逐字对应。按 B 的定义，`Ba√I` 与 `a/λ` 在稀极限下本就相对应，原书用 “approaching” 属其自身措辞，不构成翻译错误（此前怀疑的“应指 κa 类量”不成立）。
- **处理**：保留原样（原文如此，不擅改）。

### 6. 上一分片 193 块 bisulfate

- **原文页码**：p.119 / 96（4.7 节开头）。
- **原文**：`Aqueous solutions of sulfuric acid involve the equilibrium between sulfate and bisulfate ions.`
- **核对结论**：符合。现译文为「硫酸的水溶液涉及硫酸根离子与硫酸氢根离子之间的平衡」，“bisulfate = 硫酸氢根”正确，未残留「亚硫酸盐」。该处已由前序修订改正，本章 198/204/249 等处的「硫酸氢根」也一致。
- **处理**：不改。

### 7. 275 块「阿伏伽德罗数」

- **原文页码**：p.126 / 103（NOTATION）。
- **原文**：`L Avogadro's number, 6.0225 × 10²³/mol`。
- **核对结论**：符合。原文即 “Avogadro's number”，译「阿伏伽德罗数」忠实；数值与单位亦一致。
- **处理**：保留原样。附注：同章 41 块译作「阿伏伽德罗常数」，若全书统稿要求术语完全统一，可另行统一为「阿伏伽德罗常数」，本阶段按原文不动。

### 8. 262/263 块单位 nm

- **原文页码**：p.126 / 103（NOTATION）。
- **原文**：`B Debye–Hückel parameter, (kg/mol)^{1/2}/nm`；`B′ Debye–Hückel parameter, (liter/mol)^{1/2}/nm`。
- **核对结论**：符合。原书确为 **nm**（不是 cm）；译文 `$(kg/mol)^{1/2}/nm$`、`$(liter/mol)^{1/2}/nm$` 与之一致（且与正文第 119 块「Ba = 1 (kg/mol)^{1/2} 相当于 a = 0.304 nm」自洽）。
- **处理**：保留原样。

### 9. 312/314 块「el / *」下标标签

- **原文页码**：p.126 / 103（NOTATION 的 Subscripts 段）。
- **原文**：`el electrical`；`* from a microscopic point of view`。
- **核对结论**：符合。译文「el 电的」「* 从微观角度看」保留拉丁下标标签，与原书一致。
- **处理**：保留原样。另抽查同段 281（q charge）、286–288（U、U^θ、U′）、313（0 solvent）、316（REFERENCES）均与原书一致，未改动。

## 附注（清单外发现，本次未改动）

复核过程中顺带发现，习题 4.2 的 **221 块**（p.122 / 印刷 99）存在与第 1、2 条同型的抽取断口：`$S = - z_{+}z_{-}Fe/4\pi\epsilon$ RTa`（原书为 `S = −z₊z₋Fe/4πεRTa`，同一整式）；此外该块末句「…$d\phi_{+}$ $\delta = S$」疑有脱漏——原书为 `δ dφ₊/dx = S at x = δ`，译文中 `/dx` 未出现。此二处均不在 `doubts_raw.md` 的 ch4 清单内，为保持本次修订严格限于存疑条目，未擅自改动，建议列入下一轮修订清单（可一并按 `@@!221` 处理）。

## 操作记录

- 公式（`$$`）块：本章无需修补，未调用 `patch_blocks.py`，块号保持稳定（全文仍 347 块）。
- 散文修正：`.fix` → `mkfix.py ch4` → `check_fixes.py ch4`（OK 3 / REJECTED 0）→ `align_tool.py apply ch4`（applied=3），修订记录见 `reports/apply_log.jsonl`。
- 未触碰其他章节译文、工作区根目录 `translated_zh\`、`book_zh.*` 及任何 `.py` 脚本。
