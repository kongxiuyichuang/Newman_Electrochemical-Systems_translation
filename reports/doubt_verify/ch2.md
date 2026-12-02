# 第 2 章「存疑」复核记录（据原书 PDF 逐条核对）

核对范围：`proofread_20261106/reports/doubts_raw.md` 中 `## ch2（8 条）` 一节，拆为 16 个核对点。
核对依据：*Electrochemical Systems* (Newman & Balsara, 4th ed.) 原书 PDF，用 `proofread_20261106/pdfprobe.py` 抽取原文；公式碎裂或字形可疑处再渲染页面、8× 局部放大后用 `read_image` 目视判定（主要用于区分拉丁 *v* 与希腊 𝜈）；逐条比对 `translated_zh/ch2_zh.md` 与 `extracted_en/ch2_en.md`。
页码写法：「PDF 索引页 / 原书印刷页」（第 2 章 PDF 索引 = 印刷页 + 23，已在 p.49/55/61/65/69/73/75/77/81/83/87 逐页核对页眉、页脚确认）。
基线：本章 535 块，其中 176 个 `$$` 行间公式块、4 个表块、4 个图块；本阶段不插删块，改动后仍为 535 块。

## 总览

| # | 条目（摘录） | 原书页码 | 结论 | 处理 |
|---|---|---|---|---|
| 1 | 19 块「…系数 $\nu_{i}^{A}$ 须满足」（英文止于 the） | p.49 / 26 | 需改 | 补「下述限制：」，`@@19` |
| 2 | 70 块「在无限稀释时趋近于 1」（英文止于 in infinitely） | p.54 / 31 | 需改（轻微） | 补「溶液」「即」，`@@70` |
| 3 | 82 块行内公式碎为「→ 1」「as m→0」 | p.55 / 32 | 符合 | 仅语序调整，token 未动，不改 |
| 4 | 100/102 块「因子 ν」「当 ν > 1 时」 | p.56 / 33 | 符合（记录更正） | 原书确印拉丁 *v*，非抽取误识；保留 ν，不改 |
| 5 | 172 块「液接界（即过渡区）」 | p.61 / 38 | 符合 | 不改 |
| 6 | 235 块「…使我们能够关联」（英文止于 chemical potential of the） | p.65 / 42 | 需改 | 补全宾语，`@@235` |
| 7 | 189 块「相对于物种 0 的速度」 | p.62 / 39 | 符合 | 不改 |
| 8 | 363/369 块分页拆句、363 尾混入表 2.2 脚注 | p.75–77 / 52–54 | 符合 | 不改；脚注归属待排版阶段处理 |
| 9 | 297 块表 2.1 脚注 a 的位置 | p.69 / 46 | 符合 | 不改（表块受保护，脚注只能就近） |
| 10 | 330 块末句「…应用于单价盐给出」无标点 | p.73 / 50 | 符合 | 原书此处无标点，不改 |
| 11 | 408 块「ZnO 的固体覆盖层」 | p.80 / 57 | 符合 | solid coating；全库无「涂层」可统一，不改 |
| 12 | 446 块段末「：」承接公式 | p.83 / 60 | 符合 | of the form；不改 |
| 13 | 417/426 块「（$v_{+} = v_{-} =$ 1）」 | p.81 / 58 | 符合 | 原书印拉丁 *v*，照录，不改 |
| 14 | 501 块「其中 $T$ 为绝对温度（K）」 | p.87 / 64 | 符合 | 原文 the temperature (K)，加词不违原义，不改 |
| 15 | 502 块「析氢副反应的干扰」 | p.88 / 65 | 符合 | hydrogen evolution；「副」为语境补足，不改 |
| 16 | 518 块 $t_{i}^{0}$ 与 $\tau_{i}^{0}$ 同译「迁移数」 | p.92 / 69 | 符合 | 术语表两条均作「迁移数」，不改 |

结果：散文修正 3 条（19、70、235 块，`@@`），`$$` 行间公式补丁 0 条，无法确证 0 条。

## 逐条说明

### 1. 19 块「…因此系数 $\nu_{i}^{A}$ 须满足」

- **原文页码**：p.49 / 26（2.1 节，式 2.4 之前）。
- **原文**：`Since species A is electrically neutral, the coefficients 𝜈iA are subject to the restriction`（紧接式 2.4 $\sum_i z_i\nu_i^{A}=0$）。
- **核对结论**：需改。英文抽取（`extracted_en/ch2_en.md`）与译文都止于「the / 须满足」，但原书该句宾語是 **restriction**（限制/约束），PDF 明确可读。
- **处理**：`@@19` 改为「…因此系数 $\nu_{i}^{A}$ 须满足**下述限制**：」；三个行内 token（$\mu_{+}$、$\mu_{-}$、$\nu_{i}^{A}$）逐一保留，校验通过。

### 2. 70 块「…某些活度系数的组合在无限稀释时趋近于 1」

- **原文页码**：p.54 / 31（2.3 节，式 2.18、2.19 之前）。
- **原文**：`the statement that certain combinations of activity coefficients should approach unity in infinitely dilute solutions; namely,`（下接式 2.18、2.19）。
- **核对结论**：需改（轻微）。原译按截断处猜作「在无限稀释时」，方向正确，但漏掉 solutions 与 namely；此处两句公式紧随，用「，即」领起更贴合原文。
- **处理**：`@@70` 改为「…在**无限稀释溶液中**趋近于 1**，即**」；token（$\lambda_{i}^{\theta}$、$a_{i}^{\theta}$）未动。

### 3. 82 块行内公式碎裂

- **原文页码**：p.55 / 32（式 2.23 之后）。
- **原文**：`Since A is neutral, equation 2.18 requires that $\gamma_{+}^{\nu_{+}}\gamma_{-}^{\nu_{-}}\rightarrow 1$ as $m\rightarrow 0$.`
- **核对结论**：符合。抽取把行内式碎成「→ 1」与「as $m \rightarrow0$」两截，译文「当 $m \rightarrow0$ 时 $\gamma_{+}^{\nu_{+}} \gamma_{-}^{\nu_{-}} \rightarrow$ 1」只是语序重排，两段 token 与原英文逐一相同，语义无损。
- **处理**：不改。

### 4. 100/102 块「v」与 ν

- **原文页码**：p.56 / 33（式 2.29、2.30 前后）。
- **原文**：`This differs from equation 2.28 principally in the absence of the factor v.` / `Consequently, γA →0 as m →0 for v > 1`。
- **核对结论**：符合，但原审校记录的理由需更正。原文此两处的字形经 8× 放大目视为**拉丁斜体 v**（无 ν 的圆弧与下伸收笔），并非「英文抽取对 ν 的误识」；同页式 (2.142) 等处则排希腊 𝜈，属**原书自身排印不统一**。译文把散文里的该因子写作 ν，物理上指一摩尔电解质解离出的离子数，与式 2.28/2.29 的差别（少一个 ν 因子）相符，不构成误译。
- **处理**：不改（散文为非公式文本，保留 ν 更利于理解；如全章要严格照录字形，可统一回 v，但会与本章 $v_{+}$ 等处再次混用）。

### 5. 172 块 junction 的译名

- **原文页码**：p.61 / 38（2.4 节，电池 2.62 之后）。
- **原文**：`these are connected by a junction, or transition region, in which the concentration of thallous chloride varies with position.`
- **核对结论**：符合。2.5 节标题 `TRANSPORT PROCESSES IN JUNCTION REGIONS` 已译「液接区中的输运过程」，术语表另有 `Liquid-junction potential → 液接电位`、`Junction potential → 接界电位`，「液接界（即过渡区）」与二者同族，读者不会误解。
- **处理**：不改。

### 6. 235 块「…使我们能够关联」

- **原文页码**：p.65 / 42（式 2.83 之前）。
- **原文**：`The Gibbs–Duhem equation 2.36 allows us to relate the variation of the chemical potential of the solvent to that of the electrolyte:`（紧接式 2.83 $\nabla\mu_{0}+M_{0}m\nabla\mu_{A}=0$）。
- **核对结论**：需改。英文抽取止于 `chemical potential of the`，译文只能保留半句，缺「溶剂…与电解质…」这层宾语；PDF 该句完整。
- **处理**：`@@235` 改为「吉布斯-杜安方程 2.36 使我们能够**把溶剂化学势的变化与电解质化学势的变化关联起来**：」。该块原无 `$...$`，新句亦无。

### 7. 189 块「物种 0」

- **原文页码**：p.62 / 39（式 2.66 之后）。
- **原文**：`t0i is the transference number of species i relative to the velocity of species 0`。
- **核对结论**：符合。原文即作 `species 0`，下一段才用 `the reference species`（参考物种）说明它通常取溶剂；译作「物种 0」与式 2.66 的符号体例一致，且不与「参考物种」混淆。
- **处理**：不改。

### 8. 363/369 块的分页拆句与表 2.2 脚注

- **原文页码**：p.75 / 52 末行止于 `The values of λθi depend on the extrapolation to`；p.76 / 53 为整页 TABLE 2.2，页脚注 a 为 `aλθi must be expressed in kg/mol. The superscript 0 denotes the pure element or compound at 25°C and 1 atm. The superscript * denotes the chemical potential of gases in an ideal standard state (see Problem 2.14).`；p.77 / 54 首行接 `infinite dilution and therefore depend on the particular solvent involved. Consequently, the table of electrode potentials would be different in a different solvent.`
- **核对结论**：符合。363 末句（取决于向无限稀释的外推）与 369 首句（因此取决于所涉及的具体溶剂）确为同一句被跨页表 2.2 切断的上下半，两块「各按语义补足、互不重复」的做法与原书事实一致；混入 363 尾部的脚注确属表 2.2（其脚注以 λθi 起首，对应表中 `Formula a` 列）。
- **处理**：不改（本阶段禁止插删块，脚注无法移入表块）。遗留建议：排版阶段把该脚注移到表 2.2 下方，并把 363 末句与 369 首句接回一句。

### 9. 297 块表 2.1 脚注的位置

- **原文页码**：p.69 / 46。
- **原文**：`we could logically include cells with an inert electrolyte of nearly uniform concentration, where`（其下即 TABLE 2.1，脚注 a 为 `From equations 2.104 and 2.105 for Ksp = 10−10 (mol/kg)2.`）。
- **核对结论**：符合。原书该段被表 2.1 拦腰截断，句子在表后（p.70）以 `the species that react at the electrodes are present at much smaller concentrations.` 续完；译文表体为受保护块（`Table 2.1 …`），脚注只能落在散文块 297 末尾，且译文「该列数值由方程 2.104 与 2.105 在 $K_{\text{sp}}=10^{-10}$ 下算得」与脚注内容一致（对应表中 Formula^a 列）。
- **处理**：不改。

### 10. 330 块末句不加句末标点

- **原文页码**：p.73 / 50（式 2.118 之前）。
- **原文**：`Under these conditions, the cell potential is given by equation 2.75 applied to univalent salts`（**无标点**，直接接式 2.118）。
- **核对结论**：符合。原书此处即为「公式前不点断」的排版，译文同样不加标点，与下游 `$$` 块衔接正确。
- **处理**：不改。

### 11. 408 块「固体覆盖层」

- **原文页码**：p.80 / 57（图 2.3 讨论段）。
- **原文**：`at pH 10, zinc will react to form a solid coating of ZnO.`
- **核对结论**：符合。「固体覆盖层」对 solid coating 是准确译法；全库检索未发现以「涂层」译 coating 的成例（仅 ch22 有一处「覆盖层的形成」，指膜层），本条不存在需要统一的对照项。
- **处理**：不改。

### 12. 446 块段末「：」

- **原文页码**：p.83 / 60（式 2.156 之前）。
- **原文**：`The temperature dependence of the heat capacity can often be described by an empirical equation of the form`（紧接式 2.156 $\tilde{C}_{p,i}=a_{i}+b_{i}T+c_{i}/T^{2}+\gamma_{i}T^{2}$）。
- **核对结论**：符合。译文「通常可用下述形式的经验方程描述：」已把 of the form 译出，冒号承接公式符合中文体例。
- **处理**：不改（若下游统一要求句末用句号，可回改，但会与原文「无标点直接接公式」的写法相左）。

### 13. 417/426 块「$v_{+} = v_{-} =$ 1」

- **原文页码**：p.81 / 58（式 2.144、2.148 前后）。
- **原文**：`For VA = 27 cm3∕mol and a 1–1 electrolyte (v+ = v−= 1), the pressure variation of γ+− at 25°C is`；426 块同段「…a 1–1 electrolyte at 25°C」。
- **核对结论**：符合。原书这两处确印**拉丁斜体 v**（放大目视：直笔斜体，与同页式 2.142 的 𝜈 字形明显不同），故 $v_{+}=v_{-}=1$ 是照录原书，并非误抄；若改作 ν 需 `@@!` 覆盖，且会与 21、43、77 块既有的 $v_{+}$ 再生成新的不一致。
- **处理**：不改。

### 14. 501 块「$T$ 为绝对温度」

- **原文页码**：p.87 / 64（习题 2.14）。
- **原文**：`where T is the temperature (K).`
- **核对结论**：符合。原文只说 the temperature，译文加「绝对」属补足；但 T 以 K 计即热力学温度，本章 NOTATION 亦明载 `T absolute temperature, K`，故不算误译，也不与符号表冲突。
- **处理**：不改（如终审要求严格直译，可作「其中 $T$ 为温度（K）」）。

### 15. 502 块「析氢副反应」

- **原文页码**：p.88 / 65（习题 2.15 末句）。
- **原文**：`Should interference from hydrogen evolution be expected to be more or less of a problem when plating silver from a thiosulfate solution instead of a nitrate solution?`
- **核对结论**：符合。原文只有 hydrogen evolution；译文「析氢副反应的干扰」多出「副反应」三字，但此处析氢确为与镀银竞争的副反应，属语境补足，未改变命题（若严格直译可作「析氢的干扰」）。
- **处理**：不改。

### 16. 518 块 $t_{i}^{0}$ 与 $\tau_{i}^{0}$ 同译「迁移数」

- **原文页码**：p.92 / 69（NOTATION 表）。
- **原文**：`t0i  transference number of species i with respect to the velocity of species 0`；`τ0i  transport number of neutral species i with respect to the velocity of the species 0.`
- **核对结论**：符合。`electrochemistry_glossary.json` 中 `Transference number` 与 `Transport number` 均收作「迁移数」，译文与术语表、与 2.5 节正文（块 191「迁移数 $\tau_{i}^{0}$」）一致。
- **处理**：不改。

## 补充核查

- 存疑 `EN 373 起属下一分片，未处理`：已确认 ch2 译文无遗漏段落——逐块扫描 535 块，除 `$$` 公式块、`![Figure …]`、`Table …` 表块与文末 REFERENCES（文献条目原样保留外文）外，不存在未译英文散文块；正文、习题 2.1–2.23、NOTATION、REFERENCES 齐备。
- 未发现需 `patch_blocks.py` 修补的 `$$` 块：本章存疑全部落在散文块或行内公式。
- 复核：`align_tool.py check` → ch2 blocks=535（未增删）；`qa_check.py` 未见新增问题（ch2 可疑词仅「恒等式 」一处，系 `等式\s` 规则对「恒等式 $…$」的误报，改动前即存在）。
- 应用记录：`mkfix.py ch2` → `check_fixes.py ch2` OK 3 / REJECTED 0 → `align_tool.py apply ch2` applied=3 rejected=0（fix JSON 已归档至 `fixes/applied/ch2_180932.json`）。
