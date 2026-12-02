# 第 14 章「上一轮复核新发现、当时未改」存疑项处理记录

- **清单来源**：`reports/new_doubts.md` 的 `## ch14` 一节（即 `reports/doubt_verify/ch14.md`「附注（本轮未改动的邻接问题）」所列 4 项）。
- **核对依据**：原书 PDF *Electrochemical Systems* (Newman & Balsara, 4th ed.)，用 `pdfprobe.py` 取文字层；图注、表题、表注另按 PyMuPDF 300 dpi 裁切渲染目视确认（`work/_ch14_fig1411.png`、`work/_ch14_tab141.png`、`work/_ch14_tabnote.png`、`work/_ch14_pg316.png`）。
- **页码写法**：「PDF 索引页 / 原书印刷页」，本章偏移 23。
- **块号**：以现行文件为准（**141 块**，与核对前一致，未插入/删除任何块）。四条的块号经逐块打印核对，与清单所记 48 / 69 / 67 / 37 完全一致。

## 总览

| # | 清单条目 | 原书页码 | 结论 | 处理 |
|---|---|---|---|---|
| 1 | 块 48：图 14.11 图注为空 | 316 / 293 | **需补** | `patch_fixed.py` 补入英文原图注（图径不变） |
| 2 | 块 69：表 14.1 脚注被抽取压平（词间空格全失，且尾部截断） | 319 / 296 | **需改** | `apply_special.py` 以 `!69` 重排：恢复空格、补全被截断的尾段 |
| 3 | 块 67：表题尾缀 `numbera` 的 `a` 为脚注上标 | 319 / 296 | **需改** | `patch_fixed.py`：`numbera` → `number$^a$` |
| 4 | 块 37：「（图 14.9b 和 `$c$`）」的 `c` 被抽成行内公式 | 313 / 290 | **需改** | `@@!37`：`$c$` → `c` |

结果：清单 **4 项全部为可确证项并已改**（未改 0 项）；散文修正 **1 块**（37，`!` 覆盖，因该条要修的正是行内公式）；受保护块修改 **3 块**（图注 48、表题 67、表注 69）；`$$` 行间公式补丁 **0 块**；块数 141 → 141。

## 逐项说明

### 1. 块 48：图 14.11 图注为空

- **清单条目**：附注第 1 条——`![Figure 14.11: ](images/Figure_14_11.png)` 图注为空，原书 p.316 / 293 有注，图注块受保护，建议排版阶段补入。
- **原文**（PDF p.316 文字层，渲染图 `work/_ch14_fig1411.png` 目视核对）：
  > Figure 14.11  Potential profiles in PEO/LiTFSI electrolytes predicted using characterization data shown in Figure 14.8. Curves depend on the product of steady-state current density (iss) and electrode separation (L), given at the top of parts a–c. Same scale applies to all figures. The inset in (a) shows curves on an expanded scale for clarity.
- **核对结论**：**需补**。现块 48 与英文抽取块 `ch14_en.md` 第 49 块同为 `![Figure 14.11: ]`，即抽取阶段整条图注丢失（并非译文删略），原书文字层完整可读；同一图组中图 14.10 的图注（块 43）已完整，且与本条共用「Curves depend on the product … Same scale applies to all figures.」一句，可互相印证。
- **处理**：`patch_fixed.py`（`{"48": "..."}`），把图注补入 `images/Figure_14_11.png` 同一路径：
  > `![Figure 14.11: Potential profiles in PEO/LiTFSI electrolytes predicted using characterization data shown in Figure 14.8. Curves depend on the product of steady-state current density (iss) and electrode separation (L), given at the top of parts a-c. Same scale applies to all figures. The inset in (a) shows curves on an expanded scale for clarity.](images/Figure_14_11.png)`
- **体例说明**：图注保留英文（未译），与全书图注体例一致；`(iss)`、`(L)` 作纯文本、`a-c` 用半角连字符，均与紧邻的图 14.10 图注（块 43）逐字同式（原书此处为 en dash「a–c」，块 43 已作「a-c」，本条从之，章内统一）。

### 2. 块 69：表 14.1 脚注被抽取压平

- **清单条目**：附注第 2 条——`^a$aM= 1/2n(n-1),masstransport;MD=$ 1/2n $(n -1),chemicaldiffusion;…`，词间空格全部丢失；原书 p.319 / 296 的脚注全文见附注引文。
- **原文**（PDF p.319 文字层 + 300 dpi 渲染图 `work/_ch14_tabnote.png` 目视核对）：
  > ^a M = ½n(n−1), mass transport; MD = ½nC(nC −1), chemical diffusion; ME = nC if n > nC, electrolytic transport; T = 1, thermal conductivity; TS = nC −1, Soret-type coefficient; TE = 1 if n > nC, thermoelectric coefficient. Source: Newman.[18]
- **核对结论**：**需改**。除清单所指「空格全失」外，逐字比对还发现：现块 69 止于 `…electrolytictransport;T=1$,`（**尾部整段截断**），原书其后尚有「thermal conductivity; TS = nC − 1, Soret-type coefficient; TE = 1 if n > nC, thermoelectric coefficient. Source: Newman.[18]」。该尾段在英文抽取块（`ch14_en.md` 第 70 块）与译文中同样缺失，属同一处抽取截断，故一并补齐。
- **处理**：`apply_special.py`，`!69` 强制覆盖（理由见下），改为：
  > `^a M = 1/2n(n-1), mass transport; MD = 1/2nC(nC-1), chemical diffusion; ME = nC if n > nC, electrolytic transport; T = 1, thermal conductivity; TS = nC - 1, Soret-type coefficient; TE = 1 if n > nC, thermoelectric coefficient. Source: Newman.[18]`
- **为何用 `!`**：原块内的 `$aM= 1/2n(n-1),masstransport;MD=$`、`$(n -1),chemicaldiffusion;ME=n$`、`$,electrolytictransport;T=1$` 三处 `$…$` 是抽取把「公式化」误套在普通文字上所致（渲染后正文被切成三段数学体）。修复的正是这三处行内 token，故 `apply_special.py` 的非强制模式以 `inline math differs` 拒绝，按规范以 `!` 覆盖并在本记录说明。`^a` 前缀保留（`stage4_compile_pdf.markdown_to_typst` 会把行首 `^a` 转成 `#super[a]`，渲染为脚注上标 a，见 `work` 中转换试跑）。
- **未作的处理（保留原样）**：脚注内 `nC`、`MD` 等按**纯文本**照录（原书为 n 带下标 C、M_D 等斜体上下标）。理由：本条要修的是空格与截断；整条脚注若逐符号数学化，等于重排全条表注，且本章其余表注/表题均为英文纯文本，宜留待全书表注统一处理（已在附注登记）。

### 3. 块 67：表题尾缀 `numbera`

- **清单条目**：附注第 3 条——`Table 14.1 Transport properties and their numbera` 的 `a` 是脚注上标（原书 `number^a`），属抽取粘连。
- **原文**（PDF p.319，渲染图 `work/_ch14_tab141.png` 目视确认）：
  > TABLE 14.1  Transport properties and their number^a
- **核对结论**：**需改**。图注/表题渲染图中 `number` 之后确为上标 *a*，与块 69 脚注的 `^a` 对应；现译文把上标压成正文 `a`，会被读成单词的一部分。
- **处理**：`patch_fixed.py`，改为 `Table 14.1 Transport properties and their number$^a$`（表题仍保留英文，仅恢复脚注上标）。体例依据：`ch2_zh.md` 表 2.4 表题即作 `… for gaseous species$^a$`，为全书既有写法；转换试跑得 `number$""^(a)$`，可正常排为上标。

### 4. 块 37：「（图 14.9b 和 `$c$`）」

- **清单条目**：附注第 4 条——`c` 系「(Figure 14.9b and c)」的 c 被抽成行内公式，属抽取残留。
- **原文**（PDF p.313 / 290，`pdfprobe.py` 文字层 + `work/_ch14_pg316.png` 渲染对照）：
  > These plots are significantly simpler than plots of 𝒟0− and 𝒟+− versus m (Figure 14.9b and c).
- **核对结论**：**需改**。原书 `c` 是图的分幅标号（与 `14.9b` 并列），不是变量，原书未排为公式；译文作 `（图 14.9b 和 $c$）` 会把它渲染成数学斜体 c，与前文的「b」不一致。
- **处理**：`@@!37`（行内公式需变，按规范用 `!`）。改 `（图 14.9b 和 $c$）` → `（图 14.9b 和 c）`；程序化校验：段长 1201 → 1199，`difflib` 逐字比对差异**恰为** `'$c$'` → `'c'` 一处，其余字符逐字未动。

## 校验与统计

- **改动范围**：仅 `proofread_20261106/translated_zh/ch14_zh.md` 的 4 个块（37、48、67、69）。与改动前的同一快照 `reviewed_20261106/translated_zh/ch14_zh.md` 逐块比对：141 块 → 141 块，**差异块恰为 37、48、67、69 四个**，其余 137 块逐字节相同。
- **执行顺序**：先受保护块，后散文——
  1. `patch_fixed.py ch14 work/ch14_fixed.json` → `figure/table replacements 2`（块 48、67，图径 `images/Figure_14_11.png` 未变，已由脚本校验；日志 `reports/display_patch_log.jsonl`）；
  2. `apply_special.py ch14 work/ch14_special.json` → `replaced=1`（块 69，`mode=forced`；日志 `reports/special_apply.jsonl`）；
  3. `mkfix.py ch14 work/ch14_new_doubt.fix`（`entries=1`）→ `check_fixes.py ch14`（`OK 1  REJECTED 0`）→ `align_tool.py apply ch14`（`applied=1  rejected=0`，归档 `fixes/applied/ch14_100550.json`，日志 `reports/apply_log.jsonl`）。
- **未插入/未删除块**：四条均落在既有块位，块数 141 不变；未动任何 `$$` 行间公式（本章 14.1–14.15 的 `\tag` 一字未动）。
- **对齐复核**：`align_tool.py check` 得 `ch14 en=144 zh=141 pairs=139 unpaired_zh_prose=2`，与本章改动前的既有状态一致（两处未配对为表 14.1 段与参考文献 14 的既有 EN/ZH 块数差），本轮未新增未配对。
- **QA 复核**：`qa_check.py`（输出 `work/_qa_ch14_new.md`）：ch14「未译英文段 0、未配对 `$` 0、可疑词 0」。
- **未触碰**：其他章节译文、工作区根目录 `translated_zh/`、`book_zh.*`、`extracted_en/` 及任何 `.py` 脚本；表体（块 68）与参考文献区未改，英文图注/表题未译为中文。

## 附注（登记备查，未改）

1. **块 69 表注的符号排印**：`nC`（原书 n_C）、`MD/ME/TS/TE`（原书 M_D 等）现为纯文本。若要按原书排成斜体上下标，需把整条表注数学化；本章表注/表题为英文纯文本，建议随全书表注统一处理，不宜单点改动。
2. **块 67 表题的 `$^a$`**：与块 69 的 `^a` 脚注已形成「表题上标 a ↔ 表注 ^a」的对应；若日后统一表注体例（如改用 `$^{a}$` 或 `<sup>a</sup>`），两块需同批处理。
3. **图 14.11 图注与本轮无关的邻接残留**：图 14.12 图注（块 49）仍含 `\mum`、`\phiss` 等抽取残留（`L =500 \mum`、`\phiss, normalized`），原书分别为 `L = 500 μm`、`Φss`；该块不在本次清单内，未动，建议并入下一轮图注清理。
4. **块 37 其余内容**：该段（含 `$\mathcal{D}_{+-}$` 句末标点）已在上轮按原书修正，本轮只改 `$c$` 一处，段内其余 token、术语与原书一致，未再改动。
