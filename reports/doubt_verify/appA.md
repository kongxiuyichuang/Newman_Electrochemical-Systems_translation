# 附录 A「存疑」复核记录（据原书 PDF 逐条核对）

核对范围：`proofread_20261106/reports/doubts_raw.md` 中 `## appA（1 条）` 一节。该条以 `[11]`、`[18]` 两个块号并列表述，故拆为 2 个核对点。
核对依据：*Electrochemical Systems* (Newman & Balsara, 4th ed.) 原书 PDF，用 `proofread_20261106/pdfprobe.py` 抽取原文；`[18]` 另以 300 dpi 裁切渲染（`_appA_pg.png`）目验公式与正文的边界。
页码写法：「PDF 索引页 / 原书印刷页」。两处均位于 PDF p.559 / 原书 p.536（附录 A 第 1 页）。

## 总览

| # | 条目（摘录） | 原书页码 | 结论 | 处理 |
|---|---|---|---|---|
| 1 | [11]「根据密度关联式 A.1，我们得到」可润色为「由密度关联式 A.1 可得」 | p.559 / 536 | 符合 | 现文忠实于原文，属同义润色，不改 |
| 2 | [18] 内联公式 `$\rho = \rho(c), c$` 把逗号与 c 吞进公式 | p.559 / 536 | 需改 | `@@!18` 覆盖，公式改回 `$\rho = \rho(c)$`，`c` 作行内变量移出 |

结果：散文修正 1 条（因改动内联公式 token，按规则用 `!` 覆盖并说明理由），公式（`$$`）块补丁 0 条，无法确证 0 条。块数保持 23 不变。

## 逐条说明

### 1. [11]「根据密度关联式 A.1，我们得到」

- **原文页码**：p.559 / 536。
- **原文**：`From the density correlation A.1 we obtain`
- **核对结论**：符合。原文是普通的承接句，`the density correlation A.1` 即译文「密度关联式 A.1」，`we obtain` 即「我们得到」。审校记录提出的「由密度关联式 A.1 可得」与原句信息完全等价，只是更书面化的措辞偏好，并非原译有误；且后文 [9]、[14] 分别作「由方程 A.2 和 A.3 可得」「将方程 A.5 代入方程 A.4，可得」，本章「由…可得 / 根据…得到」两种句式并存，不构成术语或体例冲突。
- **处理**：保留原样，不改。润色建议留待全书统稿时按行文体例取舍。

### 2. [18] 内联公式 `$\rho = \rho(c), c$` 内含逗号与 c

- **原文页码**：p.559 / 536。
- **原文**（PDF 文本层）：`In particular, for a single salt solution where the density is given by 𝜌= 𝜌(c), c being the concentration of the salt, the partial molar volume of the electrolyte is`
- **图像目验**：300 dpi 裁切图显示排作 `ρ = ρ(c), c being the concentration of the salt`，其中公式止于 `ρ(c)` 的右括号；逗号是句读，其后的 `c` 是斜体变量，与 `being the concentration of the salt` 组成独立主格结构（"c 为盐的浓度"）。
- **核对结论**：需改。原译「其密度由 `$\rho = \rho(c), c$` 给出，其中 c 即盐的浓度」把句读逗号和主格中的 `c` 一并圈进了行内公式（英文抽取时 `$...$` 边界划错所致），结果公式读作「ρ = ρ(c), c」，紧接着又用正文字符复述「其中 c 即盐的浓度」，同一个 c 出现两次，公式边界也不符合原书。原书公式本身只有 `ρ = ρ(c)`，`c` 是随后的说明性变量。
- **处理**：用 `@@!18` 覆盖，改为「具体来说，对于单一盐溶液，其密度由 $\rho = \rho(c)$ 给出，其中 $c$ 即盐的浓度，此时电解质的偏摩尔体积为」。改动仅限该句的公式边界与 `c` 的标记：公式 token 由 `$\rho = \rho(c), c$` 变为 `$\rho = \rho(c)$`，说明文字中的 `c` 按原书斜体补作 `$c$`；句义、术语与其他文字未动。因该条存疑正是行内公式的边界问题，按规则以 `!` 强制覆盖（`check_fixes.py` 的 token 一致性校验对此类覆盖放行，理由记录于此）。

## 操作记录

- 公式（`$$`）块：附录 A 的 9 个 `$$` 块（A.1–A.9）本次核对未发现与存疑相关的错误，`patch_blocks.py` 未调用，patched = 0；块数保持 23 不变（未插入/删除任何块）。
- 散文修正：`.fix`（`work/appA_doubt.fix`，仅 `@@!18` 一条）→ `mkfix.py appA`（entries=1）→ `check_fixes.py appA`（OK 1 / REJECTED 0）→ `align_tool.py apply appA`（applied=1，rejected=0），修订记录见 `reports/apply_log.jsonl`。
- 复核后 `translated_zh/appA_zh.md` 第 18 块为：「具体来说，对于单一盐溶液，其密度由 $\rho = \rho(c)$ 给出，其中 $c$ 即盐的浓度，此时电解质的偏摩尔体积为」。
- 未触碰其他章节译文、工作区根目录 `translated_zh\`、`book_zh.*` 及任何 `.py` 脚本。
