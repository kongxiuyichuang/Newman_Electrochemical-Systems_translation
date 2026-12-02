# 第 5 章「存疑」复核记录（据原书 PDF 逐条核对）

核对范围：`proofread_20261106/reports/doubts_raw.md` 中 `## ch5（2 条）` 一节，拆为 3 个核对点（第 1 条含 137、102 两处，第 2 条为 157）。
核对依据：*Electrochemical Systems* (Newman & Balsara, 4th ed.) 原书 PDF，用 `proofread_20261106/pdfprobe.py` 抽取原文；对疑似 OCR 讹误处以 PyMuPDF 裁剪页面并按 500 dpi 渲染后目视核对。
页码写法：「PDF 索引页 / 原书印刷页」。

## 总览

| # | 条目（摘录） | 原书页码 | 结论 | 处理 |
|---|---|---|---|---|
| 1 | 137 块「对于甘汞电极 (表 2.3)」 | p.141 / 118 | 符合 | 保留原样（省略 and 不构成误译） |
| 2 | 102 块引号内句号 | p.139 / 116 | 符合 | 保留原样（中文局部引用，句号在引号外） |
| 3 | 157 块「0.l $N$ NaCl」 | p.142 / 119 | 需改 | 公式环境外 `0.l` → `0.1`，`@@157` |

结果：散文修正 1 条，公式（`$$`）块补丁 0 条，无法确证 0 条。

## 逐条说明

### 1. 137 块「对于甘汞电极 (表 2.3)」

- **原文页码**：p.141 / 118（5.7 节，式 5.21–5.24 之间）。
- **原文**：`For standard electrode potentials referred to the hydrogen electrode, we have for the lead sulfate electrode (Table 2.2) … and for the calomel electrode (Table 2.3)`（整页渲染确认：`and for the calomel electrode (Table 2.3)` 在式 5.22 之后单独起行，与前面的 `for the lead sulfate electrode` 并列，共用 `we have`）。
- **核对结论**：符合。英文的 `and` 把「硫酸铅电极（表 2.2）」与「甘汞电极（表 2.3）」两个并列项连接起来；译文将后者处理为公式之后另起一段的「对于甘汞电极 (表 2.3)」，省略了连接词。中文在行间公式把长句切断后，常在后续引导句省略并列连词，读者仍能由「(表 2.2)／(表 2.3)」的对应关系读出并列，句意完整，不构成误译。
- **处理**：保留原样，不改。补「而」写成「而对于甘汞电极 (表 2.3)」只是可选的润色；按「宁少勿滥、避免无谓变更」的原则不动。该块无行内公式，块号未变。

### 2. 102 块引号内句号

- **原文页码**：p.139 / 116（5.7 节开头）。
- **原文**：`Let U′ be “the potential of a given electrode relative to a normal calomel electrode in KCl, corrected for liquid-junction potentials.” The half-cell of interest is`（原书按美式排印，句号在闭引号之内）。
- **核对结论**：符合。现文为「设 `$U'$` 为 “给定电极相对于 KCl 中当量甘汞电极的电位，经液接电位校正”。感兴趣的半电池是」；逐字符核对为 `U+201D`（”）在前、`U+3002`（。）在后，即句号在引号**外**。被引内容是给 `$U'$` 下定义的名词性短语，引用它充当句子成分，属“局部引用”，按 GB/T 15834 句末点号应置于引号外；译文既保留了原文引号，又符合中文标点规范，语义与原文一致。
- **处理**：保留原样，不改。说明：`doubts_raw.md` 原记录括注的「（”。）」与现文实际字符不符——现文实际是 `”。`（句号在引号外），并非把句号关进引号。

### 3. 157 块「0.l $N$ NaCl」

- **原文页码**：p.142 / 119（式 5.31 之后）。
- **原文**：`… but we would instead have to estimate Φδ − Φκ for the junction between 1 N KCl and 0.1 N NaCl.` 印刷页在 500 dpi 局部渲染下清楚显示为 **0.1 N**（数字 1 带左上起笔与底部衬线，不是小写字母 l）；同一页上文亦印作 `0.1 N`、`0.1 N Na2SO4`。但 PDF 文字层（以及据其生成的 `extracted_en/ch5_en.md` 第 389 行）把该数字识别成小写 `l`，作 `0.l N NaCl`，译文遂沿用为「0.l `$N$` NaCl」。
- **核对结论**：需改。原书为 0.1 N，`0.l` 是 PDF 文字层的 OCR 讹误，不是原书排印，也不是有意的符号写法；译文的 `0.l` 会被读者误读为「0 点 l」。
- **处理**：用 `@@157`（未用 `!`，因该字符位于 `$...$` 之外，无需触碰公式）覆盖整段，仅把「0.l」改为「0.1」，保留 `$N$` 及该块全部行内公式 token（`$\kappa$`、`$1\,\text{N}$`、`$N$`、`$\Phi^{\delta} - \Phi^{\kappa}$`）。写盘前用程序校验 `new.replace('0.1','0.l') == old` 且长度同为 171，确认除该字符外逐字未动；`check_fixes.py ch5` 为 OK 1 / REJECTED 0，`align_tool.py apply ch5` 为 applied=1。

## 附注（未改动）

- `extracted_en/ch5_en.md` 第 389 行的 `0.l` 属英文抽取档案，不在本次译文修订范围，未改动；若后续重跑英文抽取，建议一并按原书改为 `0.1`。
- 137 块与 102 块所在段落的其余文字、术语与公式 token 均与原书一致，未发现清单外的确定性错误；按本次任务范围未作额外改动。

## 操作记录

- 公式（`$$`）块：本章无需修补，未调用 `patch_blocks.py`；未插入或删除任何块，块数与块号保持稳定。
- 散文修正：`work/ch5_doubt.fix` → `mkfix.py ch5`（entries=1）→ `check_fixes.py ch5`（OK 1 / REJECTED 0）→ `align_tool.py apply ch5`（applied=1），修订记录见 `reports/apply_log.jsonl`。
- 核对用渲染图：`work/_ch5_pg118.png`（p.141/118 整页）、`work/_ch5_01N_zoom.png`（p.142 的 0.1 N 局部 500 dpi）。
- 未触碰其他章节译文、工作区根目录 `translated_zh\`、`book_zh.*` 及任何 `.py` 脚本。
