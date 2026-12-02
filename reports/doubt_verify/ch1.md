# 第 1 章「存疑」复核记录（据原书 PDF 逐条核对）

核对范围：`proofread_20261106/reports/doubts_raw.md` 中 `## ch1（3 条）` 一节，拆为 7 个核对点。
核对依据：*Electrochemical Systems* (Newman & Balsara, 4th ed.) 原书 PDF，用 `proofread_20261106/pdfprobe.py` 抽取原文；对个别单词再用 PyMuPDF 读 span 字体信息（NimbusRomNo9L-Regu = 正体正文，NimbusRomNo9L-Medi = 粗体）判断是否为数学/矢量符号。
页码写法：「PDF 索引页 / 原书印刷页」。

## 总览

| # | 条目（摘录） | 原书页码 | 结论 | 处理 |
|---|---|---|---|---|
| 1 | 33 块「通用气体常数 (8.3143 $J/mol\cdot K$ )」 | p.27 / 4 | 需改 | 去多余空格、括号改全角，`@@33` |
| 2 | 15 块「等效重量」 | p.26 / 3 | 需改 | 改「当量重量」，`@@15` |
| 3 | 23 块「电势/电位」混用 | p.26 / 3 | 符合 | 现文已统一为「电位」，不改 |
| 4 | 84 块「较小电极上的电流分布更大」 | p.33 / 10 | 符合 | 原文即 current distribution，不改 |
| 5 | 103、150 块行间公式前的引导句 | p.35 / 12；p.41 / 18 | 符合 | 不改，未触碰其后 `$$` 块 |
| 6 | 108 块「v」、144 块「bulk」未加公式标记 | p.35 / 12；p.40 / 17 | [108] 需改；[144] 符合 | `@@!108` 补 `$\mathbf{v}$`；144 不改 |
| 7 | 148 块「可逆电位」后原译的 $U$ | p.41 / 18 | 符合 | 原文此处无 U，不改 |

结果：散文修正 3 条（其中 1 条用 `!` 覆盖补矢量符号），公式（`$$`）块补丁 0 条，无法确证 0 条。

## 逐条说明

### 1. 33 块「通用气体常数 (8.3143 $J/mol\cdot K$ )」

- **原文页码**：p.27 / 4。
- **原文**：`where μθ is independent of concentration, R is the universal gas constant (8.3143 J/mol⋅K), and T is temperature in kelvin.`
- **核对结论**：需改。数值 8.3143 与单位 J/(mol·K) 与原文一致，公式内容无误；但译文作 `(8.3143 $J/mol\cdot K$ )`，在行内公式之后多出一个空格，且括号紧贴公式处为半角（原文 `)` 紧接 `K`，无空格）。
- **处理**：`@@33` 覆盖，改为「通用气体常数（8.3143 $J/mol\cdot K$），$T$ 是热力学温度（K）。」——删去行内公式后的多余空格，括号由半角改全角；语句其余文字与 `$...$` token 均未动。

### 2. 15 块「等效重量」

- **原文页码**：p.26 / 3。
- **原文**：`the total mass produced is proportional to the amount of charge passed multiplied by the equivalent weight of the species:`
- **核对结论**：需改（术语）。英文确为 equivalent weight，其通行译名为「当量重量」；本章第 12 块已把 the same number of equivalents 译作「当量数」，术语表亦收 `Equivalent conductance → 当量电导`，故此处沿用「当量」前缀才与章内、表内自洽。「等效重量」不是该术语的规范译法。
- **处理**：`@@15` 覆盖，仅将「等效重量」改为「当量重量」，其余逐字未动（该块无行内公式）。

### 3. 23 块「电势/电位」混用

- **原文页码**：p.26 / 3（1.1 节末段）。
- **原文**：`Polarization refers to the departure of the potential from equilibrium conditions caused by the passage of current. Overpotential refers to the magnitude of this potential drop caused by resistance to the passage of current.`
- **核对结论**：符合（已统一）。英文两处均只作 potential，本无「电位/电势」之别；指南术语表（cell potential → 电池电位）统一作「电位」，本阶段全章亦只保留「电位」。现文该段作「…导致的电位偏离平衡条件」「…产生的电位下降的幅度」，全章「电位」158 处、「电势」0 处。
- **处理**：不改。附注：proofread 前的原译（工作区根目录 `translated_zh/ch1_zh.md`）该段确有 2 处「电势」，前一阶段已改为「电位」，本次复核确认无残留，故本条无需再动。
- **附带观察（未改）**：原文 `caused by resistance to the passage of current` 的 resistance 一词在译文中被压缩为「由于电流通过而产生」，下句「导致过电位的不同类型的电阻」已把该层意思补出，属可接受的紧缩，未在本次擅改。

### 4. 84 块「较小电极上的电流分布更大」

- **原文页码**：p.33 / 10。
- **原文**：`As mentioned above, the current distribution on each electrode is uniform (although it is different on the two electrodes, being larger on the smaller electrode). Infinite parallel plates and concentric spheres are two other geometries that have uniform current distributions.`
- **核对结论**：符合。原书两处均作 current distribution（而非 current density），且明言「being larger on the smaller electrode」；译文「较小电极上的电流分布更大」是忠实直译。原书此处用词在物理上宜理解为电流密度，但那是作者行文，改译「电流密度」反而偏离原文。
- **处理**：保留原样，不改。

### 5. 103、150 块行间公式前的引导句

- **原文页码**：p.35 / 12（式 1.30 前）；p.41 / 18（式 1.37 前）。
- **原文**：[103] `For a binary electrolyte, the transference number is related to the mobilities by`；[150] `The cell potential is given by`。
- **核对结论**：符合。译文「对于二元电解质，迁移数与迁移率之间的关系为」「电池电位由下式给出」与原文句式、术语一致，属正常的中文承接句，无须改译；两处 `$$` 块（式 1.30、式 1.37）本次未触碰。
- **处理**：保留原样。

### 6. 108 块「v」、144 块「bulk」未加公式标记

- **原文页码**：p.35 / 12；p.40 / 17。
- **原文**：[108] `where v is the velocity of the bulk fluid.`；[144] `where y is the distance from the electrode and bulk represents the solution properties in the uniform region of the annulus.`
- **核对结论**：
  - **[108] 需改。** 原书该处 v 的 span 字体为 NimbusRomNo9L-**Medi**（同句 where 为 Regu），即排作粗体矢量符号，与式 1.31 的 `ci𝐯`、符号说明的 `$\mathbf{v}$ 流体速度` 一致；它不是普通正文小写字母。原译「其中 v 是本体流体的速度」丢失了矢量标记，读者会误认为标量。
  - **[144] 符合。** 原书 bulk 的 span 字体为 NimbusRomNo9L-**Regu**（正体普通单词），并非数学斜体符号，故译文中作普通英文词「bulk 表示…」是照原文处理，不加 `$...$`。
- **处理**：[108] 用 `@@!108` 覆盖，改为「其中 $\mathbf{v}$ 是本体流体的速度。」——因该条存疑正是「v 是否应计入公式」，按规则用 `!` 覆盖并在本记录说明；新增的 `$\mathbf{v}$` 与式 1.31、符号表写法一致，句内其余文字一字未动。[144] 不改。

### 7. 148 块「可逆电位」后原译的 $U$

- **原文页码**：p.41 / 18。
- **原文**：`The cell potential will approach the reversible potential as the current becomes infinitesimally small.`
- **核对结论**：符合。原文句末确无 U（该段仅三处 $U$：open-circuit potential $U$、than $U$、open-circuit potential $U$），前一阶段删去原译多出的 $U$ 是正确的。
- **处理**：保留现文「当电流趋于无限小时，电池电位趋近于可逆电位。」，不再加符号。

## 操作记录

- 公式（`$$`）块：本章无需修补，未调用 `patch_blocks.py`；块数保持 173 不变（未插入/删除任何块）。
- 散文修正：`.fix` → `mkfix.py ch1`（entries=3）→ `check_fixes.py ch1`（OK 3 / REJECTED 0）→ `align_tool.py apply ch1`（applied=3），修订记录见 `reports/apply_log.jsonl`。
- 未触碰其他章节译文、工作区根目录 `translated_zh\`、`book_zh.*` 及任何 `.py` 脚本。
