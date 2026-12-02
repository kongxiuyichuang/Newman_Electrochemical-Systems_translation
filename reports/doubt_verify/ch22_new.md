# 第 22 章：本轮「新发现、当时未改」存疑项处理记录

## 0. 清单来源说明（先记：现行 `new_doubts.md` 无 `## ch22` 段）

- 现行 `reports/new_doubts.md`（2026-11-07 10:01，21645 字节）**没有 `## ch22` 段**：全文只有 ch3、ch4、ch5、ch7、ch8、ch10、ch12、ch13、ch14、ch15、ch17、ch19、ch20、ch21、ch23、ch24、appB 共 17 段。
- `reports/doubt_verify/ch22.md`（2026-11-06 18:47）同样**没有「附注」节**，其末节为「处理清单（按块）」。
- 成因（已核对 `collect_new_doubts.py`）：该脚本只收取「标题含 `附注/清单外/遗留/后续/另见/待办/未处理`」的节，以及正文含「不在存疑 / 清单外 / 另见但未改 / 一并处理 / 尚未处理」的段落。ch22.md 的两条「新发现、当时未改」记录以**加粗小标题**（「附带发现（未改）」「待办（未改）」）形式写在正文中，既不在标题里，也不含上述任一关键词，故两条都未被收入 → 无 `## ch22` 段。
- 因此本章清单按 `doubt_verify/ch22.md` 自身记录的两条「未改」项重建（同 ch9 的处理办法），并据同型缺陷（行内式内残留英文、符号表缺符号、图注截断/丢字）在本章范围内补做一遍扫描；凡不能由原书确证的概不擅改。

译文文件：`proofread_20261106/translated_zh/ch22_zh.md`（本轮开始 442 块，结束 **441 块**；块号按文字定位，均以现行文件为准）。
原书：*Electrochemical Systems*（4th ed.）PDF；本章印刷页 = PDF 索引 − 23（如 PDF 507 = 书页 484）。

## 1. 本轮清单与处理（9 项）

| # | 条目 | 块号（现行） | 原文页码（PDF/书页） | 结论 | 方式 |
|---|---|---|---|---|---|
| 1 | 符号表首条缺符号：`- 比界面积，$cm^{-1}$`（原书 `a  specific interfacial area, cm⁻¹`） | 330（改前 331） | 507 / 484 | **需改** | 散文 `@@!330`：补 `$a$` |
| 2 | 块内残留英文连词：`$OH^{-}or Li^{+}$`（原书 `OH⁻ or Li⁺`） | 161 | 490 / 467 | **需改** | 散文 `@@!161`：`$OH^{-}$ 或 $Li^{+}$` |
| 3 | 图 22.17 图注在 `Source: Bernardi` 处被截断，续尾「和 Newman 1987。[35] 经……许可复制。」单独成段（中文） | 225、226 | 499 / 476 | **需改** | `patch_fixed.py` 补全英文图注；散文 `@@226` 删除该中文残尾块 |
| 4 | 图 22.9 图注词间空格整体丢失：`Optimumelectrodethicknessasitdependsontheparameterdeterminedbydischargetime,…` | 192 | 492 / 469 | **需改** | `patch_fixed.py` |
| 5 | 图 22.4 图注 `\alphaaF/RT`、`-\alphacF/RT` 丢下标（原书 `αaF/RT`、`−αcF/RT`） | 114 | 483 / 460 | **需改** | `patch_fixed.py` |
| 6 | 图 22.5 图注同上（`\alphaaF/RT`、`-\alphacF/RT`） | 120 | 484 / 461 | **需改** | `patch_fixed.py` |
| 7 | 图 22.11 图注 `\rho+/\rhos = b = 1` 丢下标（原书 `ρ+/ρs = b = 1`） | 201 | 494 / 471 | **需改** | `patch_fixed.py` |
| 8 | `ch22.md` 记录项①：习题 22.7 缺 `Sketch the results… See Figure 22.20b.` 三句 | 328、329 | 507 / 484 | **已无需改**（前一轮已补，现块 329 与原文逐句对应） | — |
| 9 | `ch22.md` 记录项②：符号表 `ν` 一条被拆成两块（380/381，需删 381 合并） | 379（改前 380） | 508 / 485 | **已无需改**（前一轮 18:58 已以 `work/fix_ch22_380.fix` 合并为一块，块数由 443 → 442，故本章起始为 442 块） | — |

## 2. 逐条依据（均由原书 PDF 文本层确证）

1. **符号表 `a`**（PDF 507 = 书页 484，NOTATION 首条）：`a / specific interfacial area, cm−1`。译文该条只剩「比界面积，cm⁻¹」，符号丢失（符号表其余各条如 `A0`、`ci` 均带符号）。改为 `- $a$ 比界面积，$cm^{-1}$`；同条中文与单位未动。
2. **`OH− or Li+`**（PDF 490 = 书页 467）：`However, it does apply to many alkaline cells and lithium batteries where the main reacting ion, OH−or Li+, is produced at one electrode at the same rate that it is consumed at the other, leaving the average concentration of the solution unchanged.`
   原书此处的 `or` 是英文连词（本句其余词已全部中译）；译文把 `or` 关进了行内式（`$OH^{-}or Li^{+}$`），编译后渲染为斜体 `or`，且中文句中出现英文连词。改为「主要反应离子 $OH^{-}$ 或 $Li^{+}$」，句子其余字符逐字未动。
   - 用 `!` 的理由：本条要修的正是行内式内部（把 `or` 移出 `$…$`），属规范允许的覆盖情形。
3. **图 22.17 图注**（PDF 499 = 书页 476）：全文为
   `Figure 22.17 Comparison of model and experimental results for the potential of the FeS2 electrode in a LiAl–FeS2 cell, relative to a LiAl (α−β) reference electrode (450∘C, 50 mA/cm2, x⁰LiCl = 0.68). The reversible, thermodynamic potential is also shown in order to display more clearly the losses of the system. Source: Bernardi and Newman 1987.[35] Reproduced with permission of The Electrochemical Society, Inc.`
   译文块 225 在 `Source: Bernardi` 处**断在词中**（"Bernardi" 之后即 `](images/…)`），块 226 则是「和 Newman 1987。[35] 经 The Electrochemical Society, Inc. 许可复制。」——即同一条图注的译尾被切成独立的中文段落。按「图注保持英文、图注不译」的规范，块 225 补全为完整英文图注（并把抽取残形 `xL0iCl` 还原为 `x⁰LiCl`），块 226 删除（块数 442 → 441）。
   - 说明：`450^\circC`、`50mA/cm2` 与相邻各图注（如 22.13 的 `450^\circC`）保持同一抽取形态，未作记号改写；`x⁰` 用 Unicode 上标，因图注不经数学排版（见「遗留」第 1 条）。
4. **图 22.9 图注**（PDF 492 = 书页 469）：`Figure 22.9 Optimum electrode thickness as it depends on the parameter determined by discharge time, electrode capacity density, open-circuit potential, and separator parameters. Source: Newman 1995.[27] Reproduced with permission of The Electrochemical Society, Inc.`
   译文块 192 前半段（"Optimum" 至 "discharge time,"）词间空格全部丢失，已按原文逐词复原；`Source:` 之后原已正确，未动。
5. **图 22.4 图注**（PDF 483 = 书页 460）：`…with σ = κ. Here β = αaF/RT (or −αcF/RT for cathodic currents). Source: Newman and Tiedemann 1975.[1] …`
   译文作 `\alphaaF/RT`、`-\alphacF/RT`（下标 `a`/`c` 被抽成并列字母），改为 `\alpha_{a}F/RT`、`-\alpha_{c}F/RT`；其余（含 `\beta =` 后的空格形态）照录。
6. **图 22.5 图注**（PDF 484 = 书页 461）：`…as it depends on δ. Here β = αaF/RT (or −αcF/RT for cathodic currents). Source: Newman and Tobias 1962.[11] …`，处理同第 5 条。
7. **图 22.11 图注**（PDF 494 = 书页 471）：`…For the envelope curve, the electrode thickness and porosity are optimized for each point on the curve. Here ρ+/ρs = b = 1. Source: Newman 1995.[27] …`
   译文作 `\rho+/\rhos`，改为 `\rho_{+}/\rho_{s}`。
8. **习题 22.7 补译（记录项①）复核**：PDF 507 = 书页 484 原书为 `…derive equations for ci, i2, Φ2, and Φ1 as functions of x, the distance through the porous electrode. Sketch the results, or use a spreadsheet to obtain more quantitative results. Include the cases of σ ≫ κ and σ = 2κ. See Figure 22.20b.`
   现块 328 收于「…随 $x$（贯穿多孔电极的距离）变化的方程。」，块 329 为「绘制结果草图，或使用电子表格获得更定量的结果。应包括 $\sigma \gg \kappa$ 和 $\sigma = 2\kappa$ 的情况。参见图 22.20b。」——三句均已译出且内容对应，故不再改动（块序：习题正文与作图要求分成两块，与原书换段一致）。
9. **符号表 `ν` 条（记录项②）复核**：PDF 508 = 书页 485 为 `ν / square root of dimensionless exchange current (see equation 22.25) or kinematic viscosity, cm2/s`（原书同一行内换行）。现行块 379 已是**一块**：`- $\nu$ 无量纲交换电流的平方根（见方程 22.25），或运动黏度， $cm^{2}/s$`；即前一轮 18:58 已用 `work/fix_ch22_380.fix`（`@@!380` 重写 + `@@!381` 删除）合并完毕，块数 443 → 442。本轮复核无需再动。

## 3. 统计

- 清单条目：**9 项**；实际改动 **7 项**，另 **2 项**（记录项 8、9）复核后确认前一轮已修、本轮未动。
- 散文修正：**3 块** —— 161、330（`!` 覆盖改写），226（整块删除）；均经 `mkfix.py` → `check_fixes.py`（OK 3 / REJECTED 0）→ `align_tool.py apply ch22`（applied=3 rejected=0）写入。
- 图注补丁：**5 块**（114、120、192、201、225），经 `patch_fixed.py`（replaced 5 + 1，图像路径均未变，全部记入 `reports/display_patch_log.jsonl`）。
- `$$` 行间公式补丁：**0 块**（本章本轮未涉及行间式；式 22.33、22.38 等已在前一轮修定）。
- 块总数：442 → **441**（唯一变动为删除图注中文残尾块 226）。
- 编译校验：按现行文件整章经 `stage4_compile_pdf.markdown_to_typst` + `typst` 重编译（42 页，`work/_ch22_check.pdf`），无报错、页数与上一轮一致；并渲染核对改动处——符号表 `a 比界面积，cm⁻¹`（p.36）、`主要反应离子 OH⁻ 或 Li⁺`（p.18）、图 22.17 完整图注与 `x⁰LiCl`（p.28）均正常。
- 结构自检：441 块；无 3 连以上空行；散文块 `$` 配对正常；未插入任何块。
- 未触碰其他章节、根目录 `translated_zh/`、`book_zh.*`、任何既有 `.py` 脚本（仅新增并删除 `work/_ch22_*.py` 临时脚本，见下）。

## 4. 遗留（本轮未动，供后续统一处理）

1. **图注内数学标记整体泄漏**：图注块不经数学排版，`\sigma = \kappa`、`\beta`、`\DeltaV`、`L/\kappa`、`450^\circC`、`241cm2` 等一律按字面排出（本章 16 条图注几乎均如此，属全书级抽取/排版问题）。本轮只补「被截断 / 丢词间空格 / 丢下标」的 5 条，未改动其余记号形态，以免与排版阶段的批量处理冲突。
2. **表 22.1 表体与 `^a` 脚注**：仍为英文抽取态（`|` 行与 `^a` 块受保护），且脚注把四列数字压平为一行（块 291）。属表注排版事项。
3. **行间式内的英文 `at`**：式 22.52（块 277）作 `i_{2} = I at x = 0, i_{2} = 0 at x = L.`，与原书排版一致（原书即把 `at` 排在行间式内），照录未改；与第 19 章已改、第 24 章照录的两种处理并存，建议全书统一。
4. **「问题 / 习题」并存**：块 326「讨论在问题 22.4 中……」、块 281／286「另见习题 22.7」、节标题「## 习题」，与第 8 章同型问题，未改。
5. **图注中的跨行连字符**：图 22.1、22.7 的 `Repro- duced`、图 22.20 的 `counterelec- trode` 系原书换行连字符，抽取时保留，按「照录」未动。
6. **符号表个别条目未排为数学式**：`- C 微分双电层电容`（块 334）、`- Sc 施密特数`（块 355）的符号为纯文本，与同表其余 `$…$` 条目体例不一；因不属本轮清单且无理解障碍，未改。
7. **块 328/329 一题两块**：习题 22.7 的「作图要求」独立成块（与原书换段对应），若要求「一题一段」需合并，属版式取舍，本轮未动。
