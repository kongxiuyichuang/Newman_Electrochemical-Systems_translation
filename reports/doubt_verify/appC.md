# 附录 C「存疑」复核记录（据原书 PDF 逐条核对）

核对范围：`proofread_20261106/reports/doubts_raw.md` 中 `## appC（4 条）` 一节。该节 4 条以块号并列表述（块 60/78/43、132/137/113、[164]、[159]），故拆为 8 个核对点。

核对依据：*Electrochemical Systems* (Newman & Balsara, 4th ed.) 原书 PDF，用 `proofread_20261106/pdfprobe.py` 抽取原文；公式结构另以 300 dpi 裁切渲染目验（`work/_appC_c31b.png`、`work/_appC_pg570.png`、`work/_appC_pg583.png`）。PDF 文本层清晰可读，未出现需要纯图像识别的乱码段落，故全部条目均以原文文本层为主、以渲染图复核公式排版。

页码写法：「PDF 索引页 / 原书印刷页」。

## 总览

| # | 条目（摘录） | 块号 | 原书页码 | 结论 | 处理 |
|---|---|---|---|---|---|
| 1 | 「A、B、C 三对角矩阵」（疑原书应为 A、B、D） | 60 | p.570 / 547 | 符合（原书即印作 A、B、C） | 不改，记录原书笔误 |
| 2 | 「除 $j =$ nj外」表述 | 78 | p.571 / 548 | 符合 | 不改 |
| 3 | 「试求」承接方程 C.8 | 43 | p.569 / 546 | 符合 | 不改 |
| 4 | 原文 "where $y$"（疑为 $\eta$ 之误）照录为「其中 $y$ 为」 | 132（+ 公式块 133） | p.583 / 560 | 需改（英文抽取把 C.31 分子 y 并入了正文） | 公式块 133 补丁 + 散文 `@@!132` 覆盖 |
| 5 | "particle fractions $c_{k}/c_{T}$" 译作「摩尔分数」 | 137 | p.583 / 560 | 符合（术语等效，原文用词为 particle fractions） | 不改，记录用词差异 |
| 6 | "quasi-potential problems" 作「准电位问题」 | 113 | p.578 / 555 | 符合 | 不改 |
| 7 | `## 参考文献`（REFERENCES） | 164 | p.588 / 565 | 符合（标题译名正确） | 不改 |
| 8 | `## C.7 讨论与结论`（DISCUSSION AND CONCLUSIONS） | 159 | p.588 / 565 | 符合（标题译名正确） | 不改 |

结果：散文修正 1 条（`@@!132`，因改动内联公式 token，按规则用 `!` 覆盖并说明理由），公式（`$$`）块补丁 1 条（块 133，式 C.31），无法确证 0 条。块数保持 168 不变（未插入/删除任何块）。

## 逐条说明

### 1. 块 60「A、$B$、C 三对角矩阵」

- **原文页码**：p.570 / 547。
- **原文**（PDF 文本层，页内该段）：`where Gi = g∘i, j; A, B, and D represent (n × n) submatrices embedded in an otherwise zero matrix; G and ΔC are n × nj matrices. The A, B, C tridiagonal matrix shown above is (n × nj) × (n × nj) if we count all the subarrays as n × n.`
- **图像目验**：300 dpi 裁切（`work/_appC_pg570.png`）显示排作 "The A, B, C tridiagonal matrix shown above is (n × nj) × (n × nj) if we count all the subarrays as n × n."，其中 A、B、C 三个字母均为斜体加下划线（与同段 "A, B, and D represent" 的排版一致）。
- **核对结论**：符合。原书此处自身前后不一致：同一段先写 "A, B, and D represent …submatrices"，紧接着又写 "The A, B, C tridiagonal matrix"。按式 C.13 的矩阵结构（B、D、A 三对角），"C" 应为 "D"，属原书笔误。但译文「上式所示的 A、$B$、C 三对角矩阵」与原文逐字对应，并非误译。
- **处理**：保留原样，不改。若把译文改成「A、B、D」，等于替作者校改原书，超出译文审校范围；此处仅记录原书笔误，供作者/编辑复核（同理，块 60 前半句「A、$B$ 和 $D$ 表示」亦忠实于原文）。

### 2. 块 78「对于中间点，除 $j =$ nj外，未知量 $C_{k}$ 的表达式为」

- **原文页码**：p.571 / 548。
- **原文**：`For the intermediate points, except j = nj, the unknowns Ck assume the form`（下接式 C.22）。
- **核对结论**：符合。"except j = nj" 即「除 $j =$ nj 外」；`nj` 在原文中为正体排印（非斜体变量，故不在 `$...$` 内），译文写作 "除 $j =$ nj外"，与英文抽取的 token 形态一致。语义清楚，无歧义。
- **处理**：不改。

### 3. 块 43「Newton-Raphson 法常用于…试求」

- **原文页码**：p.569 / 546（C.2 节首段）。
- **原文**：`The Newton–Raphson method is frequently applied to a nonlinear governing equation with one unknown, c. Seek the solution of`（下接式 C.8 `g(c) = 0`）。
- **核对结论**：符合。"Seek the solution of" 译为「试求」简洁对应，且其后即为方程 C.8，句意承接正确；"frequently applied" 译「常用于」、句末「试求」单独成句引出公式，符合中文公式叙述习惯。
- **处理**：不改。

### 4. 块 132「其中 $y$ 为」＋公式块 133（式 C.31）

- **原文页码**：p.583 / 560。
- **原文**（PDF 文本层，逐行按排版顺序）：`where` → 公式 (C.31) `η = y /(2√(𝒟0R t))` → `and` → 公式 (C.32)。
- **图像目验**：300 dpi 裁切（`work/_appC_c31b.png`）确认式 C.31 为分式
  $$\eta=\frac{y}{2\sqrt{\mathcal{D}_{0R}t}},$$
  分子是 $y$，分母是 $2\sqrt{\mathcal{D}_{0R}t}$；式前正文只有一个词 "where"，式后为 "and" 引出式 C.32。
- **核对结论**：需改。该 "y" 本是式 C.31 的**分子**，英文抽取时被从分式中剥离、并入了前一行正文，于是 `where` 变成 `where $y$`；译文照录成「其中 $y$ 为」，而紧随其后的公式块又缺分子、只剩 `\eta =_{2}\sqrt{\mathcal{D}_{0R}t}`。结果句法不通（「其中 y 为 η = …」），公式也不完整。审校记录疑其为 $\eta$ 之误，实际是分式结构被拆碎，既非 $\eta$ 也非正文变量。
- **处理**：
  - 公式块 133 用 `patch_blocks.py` 补丁（保留同一 `\tag{C.31}`）：`$$\n\eta = \frac{y}{2\sqrt{\mathcal{D}_{0R}t}} \tag{C.31}\n$$`。
  - 散文块 132 用 `@@!132` 覆盖为「其中」。按规则本应保持行内 `$...$` token 逐一相同，但本条的存疑正是行内公式 `$y$` 与行间公式的边界（`$y$` 必须移入式 C.31），删除 `$y$` 必然改变 token 集合，故用 `!` 强制覆盖，理由记录于此。
  - 改后上下文读作：「……在不含任何均相化学反应的情况下，该式化为〔C.30〕，**其中**〔C.31〕和〔C.32〕。其中 $c_{T}^{0}$ 是……」，与原书 "transforms to … where (C.30) …" 的结构一致。

### 5. 块 137「particle fractions $c_{k}/c_{T}$」译作「摩尔分数」

- **原文页码**：p.583 / 560。
- **原文**：`The next five variables are the particle fractions ck/cT, numbered from k = nm + 1 to k = 2nm (or k = 6 to 10).`
- **图像目验**：裁切图（`work/_appC_pg583.png`）确认为 "particle fractions ck/cT"，非 "mole fractions"。
- **核对结论**：属意译，术语等效，不算误译。$c_{k}/c_{T}$ 的定义就是摩尔分数；本章 C.6 的程序段（p.585 / 562）中，该变量 $c_{n m+i}=c_{k}/c_{T}$ 的注释原文即作 `! mole fractions`（`c(nm+i,j)=cin(i)/ctot/1000. ! mole fractions`），可见作者自己也把这一比值称作 mole fraction。全书其他章节（第 2、12、22 章等）把同一浓度比译作「摩尔分数」，此处沿用可保持跨章一致。
- **处理**：保留「摩尔分数」，不改。记录用词差异：若全书要求与 ch4「mole fractions, particle fractions, volume fractions → 摩尔分数、粒子分数、体积分数」的逐词对应体例统一，可另行把本处改为「粒子分数」；这属全书术语取舍，宜统稿时一次性决定，不宜在本分片单独改。

### 6. 块 113「quasi-potential problems」作「准电位问题」

- **原文页码**：p.578 / 555。
- **原文**：`…or 19.12 for the Nernst stagnant diffusion layer and other quasi-potential problems`。
- **核对结论**：符合。"quasi-" 译「准」，"potential" 全章统一作「电位」（非「电势」），第 19 章同一术语亦作「准电位」。附注：审校记录写作「准电势问题」，而现译文实为「准电位问题」，两者只是记录笔误，正文无需改动。
- **处理**：不改。

### 7. 块 164「## 参考文献」（REFERENCES）

- **原文页码**：p.588 / 565（页末标题，其下为 3 条文献；PDF 第 589 页为空白页，无正文）。
- **原文**：`REFERENCES`。
- **核对结论**：符合。标题译名「参考文献」规范；文献条目本身按规范保持英文原文、未翻译，与第 1—3 条内容逐字对应。
- **处理**：不改。

### 8. 块 159「## C.7 讨论与结论」

- **原文页码**：p.588 / 565。
- **原文**：`C.7 DISCUSSION AND CONCLUSIONS`。
- **核对结论**：符合。"DISCUSSION AND CONCLUSIONS" 译「讨论与结论」准确，节号 C.7 与标题层级（`##`）均保留。
- **处理**：不改。

## 操作记录

- 公式（`$$`）块补丁：`work/appC_display.json`（`{"133": "$$\n\\eta = \\frac{y}{2\\sqrt{\\mathcal{D}_{0R}t}} \\tag{C.31}\n$$"}`）→ `patch_blocks.py appC`（patched 1），记录见 `reports/display_patch_log.jsonl`（`{"chapter":"appC","idx":133,"tag":"C.31", old: `\eta =_{2}\sqrt{\mathcal{D}_{0R}t}` → new: `\eta = \frac{y}{2\sqrt{\mathcal{D}_{0R}t}}`}）。
- 散文修正：`work/appC_doubt.fix`（仅 `@@!132` 一条，正文「其中」）→ `mkfix.py appC`（entries=1）→ `check_fixes.py appC`（OK 1 / REJECTED 0）→ `align_tool.py apply appC`（applied=1，rejected=0），记录见 `reports/apply_log.jsonl`。
- 复核后 `translated_zh/appC_zh.md`：块 132 为「其中」；块 133 为 `$$\n\eta = \frac{y}{2\sqrt{\mathcal{D}_{0R}t}} \tag{C.31}\n$$`；块 60、78、43、113、137、159、164 均未改动。
- 块数：改动前后均为 168 块（文件仍 410 行，块间仅单个空行分隔），未插入或删除任何块。
- 未触碰其他章节译文、工作区根目录 `translated_zh\`、`book_zh.*` 及任何 `.py` 脚本；`extracted_en\` 只读未改。
