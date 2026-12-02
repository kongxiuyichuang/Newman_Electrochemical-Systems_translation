# 第 3 章「存疑」复核记录（据原书 PDF 逐条核对）

核对范围：`proofread_20261106/reports/doubts_raw.md` 中 `## ch3（4 条）` 一节，拆为 6 个核对点。
核对依据：*Electrochemical Systems* (Newman & Balsara, 4th ed.) 原书 PDF，用 `proofread_20261106/pdfprobe.py` 抽取原文（必要时 `--render` 渲染整页）逐条比对。
页码写法：「PDF 索引页 / 原书印刷页」（本章 PDF 索引 = 印刷页 + 23）。
基线：本章 99 块、20 个 `$$` 行间公式块。

## 总览

| # | 条目（摘录） | 原书页码 | 结论 | 处理 |
|---|---|---|---|---|
| 1 | 26 块「…对表面积和对体积的积分形式」 | p.96 / 73 | 需改 | 补「任意区域」，`@@26` |
| 2 | 63 块「…与氯离子的电化学势差有关」 | p.100 / 77 | 需改 | 补「α、β 两点之间」，`@@63` |
| 3 | 0 块标题「第 3 章：电位（电位）」 | p.94 / 71 | 需改 | 去掉重复括注，`@@0` |
| 4 | 91/52 块 Debye–Hückel 体例不一 | p.99 / 76；p.102 / 79 | 需改（体例） | 52 块统一为 `Debye–Hückel`，`@@52` |
| 5 | 88 块「（方程 2.19）」 | p.102 / 79 | 符合 | 保留原样 |
| 6 | 92 块 NOTATION 被并成一段 | p.102–103 / 79–80 | 需改（排版） | 本阶段不改（禁止增删块），记待人工拆分 |

结果：散文修正 4 条（对应存疑 1–4），公式块补丁 0 条，无法确证 0 条；另有 1 条同类截断的附带修正（见文末），故实际写入 5 段。

## 逐条说明

### 1. 26 块「…可以写成对表面积和对体积的积分形式。」

- **原文页码**：p.96 / 73（3.1 节，式 3.10 之前）。
- **原文**：`By means of the divergence theorem, equation 3.6 can be written in terms of integrals over the surface and the volume of an arbitrary region:`
- **核对结论**：需改。英文抽取（`extracted_en/ch3_en.md` 第 71 行）确实止于 `the volume of an`，但原书 PDF 该句完整，末尾是 **of an arbitrary region:**，以冒号引出式 3.10。现译「写成对表面积和对体积的积分形式」漏掉「任意区域」，且句末用句号，与原文以冒号领起公式的写法不符。
- **处理**：`@@26` 改为「…利用高斯散度定理，方程 3.6 可以写成对任意区域的表面积分和体积分：」，本段其余文字逐字未动。

### 2. 63 块「…所测得的电位差与氯离子的电化学势差有关。」

- **原文页码**：p.100 / 77（3.4 节，式 3.15 之前）。
- **原文**：`Equation 2.112 indicates that the measured potential difference is related to the difference in electrochemical potential of chloride ions between the two points 𝛼 and 𝛽:`
- **核对结论**：需改。英文抽取止于 `chloride ions between`；原书 PDF 续作 **the two points α and β**，并非存疑条目猜测的「两溶液间」。现译止于「氯离子的电化学势差」，把原文的限定成分（α、β 两点之间）整段丢了，读者无法与紧随的式 3.15（`-F(Φ^α-Φ^β) = μ^α_{Cl-} - μ^β_{Cl-}`）对应。
- **处理**：`@@63` 改为「…所测得的电位差与 α、β 两点之间氯离子的电化学势差有关。」（α、β 按原书排作正文希腊字母，与原段 `Ag-AgCl` 等同为公式外的符号；未新增 `$...$`，行内公式集合不变。）

### 3. 0 块标题「第 3 章：电位（电位）」

- **原文页码**：p.94 / 71（章首页）。
- **原文**：`CHAPTER 3` / `THE ELECTRIC POTENTIAL`（目录同，见 p.9：「3  THE ELECTRIC POTENTIAL  71」）。
- **核对结论**：需改。原书章题只有「THE ELECTRIC POTENTIAL」一个名称，没有括注异名；本分片既已把全章「电势」统一为「电位」（复核结果：现 `ch3_zh.md` 中「电势」出现 0 次），原译者所加的括注（电势）就退化成了「电位（电位）」这种自我重复，属硬伤而不再是「可接受的异名提示」。
- **处理**：`@@0` 改为 `# 第 3 章：电位`，与其余 24 章标题体例（`# 第 N 章：译名`，均无括注）一致。

### 4. 91 块 Debye–Hückel 与本章前文不一致（存疑条目 ①）

- **原文页码**：p.99 / 76（52 块）；p.102 / 79（91 块）。
- **原文**：52 块处 `is applied fruitfully in the theory of Debye and Hückel for the activity coefficients of extremely dilute electrolytic solutions`；91 块处 `such as the Debye–Hückel theory alluded to earlier and developed in the next chapter`。
- **核对结论**：需改（体例）。存疑条目称前文作「德拜和胡克尔」，实际现文已是 `Debye 和 Hückel`（音译已在前序修订中改掉），残留问题只是同一人名在本章出现两种写法（`Debye 和 Hückel` / `Debye–Hückel`）。规范第 2 节要求人名保持英文原文，本章 52/91 两处应同一写法。
- **处理**：`@@52` 中 `Debye 和 Hückel` → `Debye–Hückel`（本段其余文字逐字未动）；91 块原本即 `Debye–Hückel`，不动。

### 5. 88 块「…由于选取了二级参考态（方程 2.19）…」

- **原文页码**：p.102 / 79（3.5 节末段）。
- **原文**：`In the limit of infinitely dilute solutions, the activity-coefficient terms in equations 3.19 and 3.20 disappear due to the choice of the secondary reference state 2.19.`
- **核对结论**：符合。原书此处只写 `secondary reference state 2.19`，未带 “equation” 一词；但该编号确指第 2 章的式 2.19（`∏(f_i)^{ν_i} → 1 as Σc_i → 0`），而第 2 章译文在式 2.20 前正以「由二级参考态的定义 2.18 和 2.19 可知」表述同一条款，可见「2.19」就是二级参考态的定义式。补注「（方程 2.19）」属准确的编号规范化，删去反而损失信息，不构成误译。
- **处理**：保留原样，不改。

### 6. 92 块 NOTATION 整节被并成一段（存疑「疑似应拆分」）

- **原文页码**：p.102–103 / 79–80（NOTATION，跨页两栏）。
- **原文**：`NOTATION` 之下逐条为「符号 + 释义」两栏，如 `B magnetic induction, V⋅s/cm²`、`F Faraday's constant, 96,487 C/mol`、`R universal gas constant, 8.3143 J/mol⋅K`、`ε₀ permittivity of free space, 8.8542 × 10⁻¹⁴ F/cm`。
- **核对结论**：需改（排版），非译文错误。原书确为逐项列表；英文抽取已把 30 余项压成一段（`extracted_en/ch3_en.md` 第 225 行），译文逐项对应、顺序与数值均正确（96,487 C/mol、8.3143 J/mol·K、8.8542×10⁻¹⁴ F/cm 等已逐条核对无误），只是行首的 `- ` 列表标记无法恢复。
- **处理**：本阶段不改。`@@` 记录只能承载「一整段」散文，恢复逐项列表必须把 1 块拆成 30 余块，而本阶段明令「不要插入或删除块」（保持块号稳定），故按规则原样保留，仅在此登记为待人工拆分项。内容层面无需修正。

## 附带发现（不在存疑清单，属同类截断，已一并修正）

- **71 块「通常，一个离子物种的电化学势被分解为一个电项和一个」**：p.101 / 78，原文 `Frequently, the electrochemical potential of an ionic species is split into an electrical term and a “chemical” term,`。英文抽取与译文都在 `and a` 处断掉（正落在整页换页处），中文停在「一个」这个量词上，明显是残句；且 26、63 两条存疑同属换页截断，故按同一标准补齐为「…被分解为一个电项和一个“化学”项：」，与式 3.16 及后文「其中 Φ 是…」衔接。此行不在 4 条存疑之内，特此声明。

## 操作记录与校验

- 公式（`$$`）块：本章 20 个行间公式块与英文逐字一致，无需修补，未调用 `patch_blocks.py`（patched = 0），块号保持稳定（前后均为 99 块）。
- 散文修正：`.fix` → `mkfix.py ch3` → `check_fixes.py ch3`（**OK 5 / REJECTED 0**）→ `align_tool.py apply ch3`（**applied=5 / rejected=0**），修订内容已归档至 `fixes/applied/ch3_180729.json`，日志见 `reports/apply_log.jsonl`。
- 事后校验：`$$` 块 20 = 20 且逐字相同；行内公式 101 = 101（仅存两处**前序既有**差异：英文把脚注符号包在公式内 `$zero:^{*}$`、`$developed,^{[1-3]}$`，中文作 `$^{*}$`、`$^{[1-3]}$`，与本次改动无关）；「电势」0 处。
- 未触碰其他章节译文、工作区根目录 `translated_zh\`、`book_zh.*` 及任何 `.py` 脚本；未用 `patch_blocks.py` 改非 `$$` 块。
