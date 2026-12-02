# 第 6 章「存疑」逐条核对（原书 PDF 复核）

核对对象：`proofread_20261106/reports/doubts_raw.md` 中 `## ch6（4 条）` 的 4 条记录。
核对方法：先用 `proofread_20261106/pdfprobe.py "<英文片段>"` 在 PDF 中定位并打印原文；图式、分式或抽取碎片无法只凭文本判断时，用 `--render` 渲染 200 dpi 整页后目视核对。下文页码为 PyMuPDF 页索引，括注书页页码。

**块号说明**：审校记录使用的是前序稿块号。前序整理在块 12 处插入过一段（`@@+12`），故现行稿块号在块 12 之后整体后移 1 位。对应关系为：49→50、58→59、80→81、84→85、88→89、147→148、149→150、159→160、186→187、203→204。以下按审校记录条目叙述，并注明现行块号。

---

## 条目 1：块 49 / 58（“Table 6.1 gives values of $\Delta\Phi$…”）

- **原文定位**：PDF p.148（书页 125）起。原文为：
  > Table 6.1 gives values of ΔΦ for the continuous-mixture, restricted-diffusion, and free-diffusion junctions. Table 6.2 gives values of ΔΦ for an electrode of the second kind, where AgCl, with a solubility product\* of 10⁻¹⁰ (mol/liter)², diffuses into hydrochloric acid solutions of various concentrations. For solutions of zero ionic strength, the values of ΔΦ for the continuous-mixture and restricted-diffusion
  该句因表 6.1 插入而截断，续文在 PDF p.149（书页 126）：
  > junctions agree with the values calculated from the formulas of Henderson and Planck, respectively (see Section 6.3).
- **核对结论**：**需改（原“未译”问题已由前序稿解决，但仍有重复残留）**。现行块 50 已把“Table 6.1 gives…”整段译出，现行块 59 已把“块 58”的残句补全；两条所述“未译/残句”状态在当前稿中不再存在。但块 50 末尾仍保留“对于离子强度为零的溶液，连续混合接界与受限扩散接界的 $\Delta\Phi$ 值……”这一截断半句，与块 59 首句“对于零离子强度的溶液，连续混合结与受限扩散结的值……”重复；且同一段内“接界/结”混用。
- **处理**：块 50 删去重复的截断半句，止于“它向各种浓度的盐酸溶液中扩散。”；模型名统一为“连续混合结、受限扩散结、自由扩散结”。因删句使 `$...$` token 由 3 个 `$\Delta\Phi$` 减为 2 个，使用 `@@!50` 覆盖，并在本记录说明理由（纯属删去与块 59 重复的残句，不涉及公式内容改动）。块 59、块 51 表题未动。

---

## 条目 2：块 80、84、88（电池图式被压成一行）

- **原文定位**：PDF p.152（书页 129）与 p.153（书页 130）。渲染 `proofread_20261106/work/_ch6_pg152.png`、`_ch6_pg153.png` 后可见原书为两列图式：
  - ε（左）｜0.1 N KCl　　δ（右）｜0.1 N HCl（式 6.16、6.17 前）
  - ε（左）｜0.2 N KCl　　δ（右）｜0.1 N HCl（式 6.18、6.19 前）
  - ε（左）｜0.1 N KCl　　δ（右）｜0.05 N KNO₃、0.05 N KCl（式 6.20、6.21 前）
  中间为表示液接界的波浪竖线。
- **核对结论**：**需改（可确证左右归属，但不宜强行插入竖线）**。抽取文本把两列压成“$\epsilon \delta$ 0.1 N KCl 0.1 N HCl”一行，竖线丢失属实；但渲染图确认 ε 始终在左、δ 始终在右，原译“对于结 $\epsilon \delta$ …”虽不算错，却未说明哪一溶液在左、哪一溶液在右。
- **处理**：块 81、85、89 分别改为“对于 $\epsilon \delta$ 结（左为……，右为……），我们有”。行内 `$...$` token 与原文逐一相同（仅调整中文语序、增加括注），未插入竖线字符，也不改动任何公式。

---

## 条目 3：块 159 碎片行；块 147、149

### 3a. 块 159（现行块 160）

- **原文定位**：PDF p.158（书页 135），渲染 `proofread_20261106/work/_ch6_pg158.png`。原书 6.1 题下是一个两行电池图式：
  - 第一行：α｜β‖δ｜ε｜α′，即 Pt(s)、HCl in H₂O、transition region、KNO₃ in H₂O、K(Hg)、Pt(s)；
  - 第二行：H₂(g)（在 α 下）、H₂O（在 β 下）、region（在 transition 下）、in H₂O（在 δ 下）。
- **核对结论**：**需改**。英文抽取的 `$H_{2}(g) H_{2}O$ region in $H_{2}O$` 只是图式第二行的标签碎片，不是句子；原译“$H_{2}O$ 中的 $H_{2}(g) H_{2}O$ 区域”逐词拼接后语义不成立。
- **处理**：块 160 改写为完整的图式说明：“该电池图式各列依次为 $\alpha$：Pt(s)、$H_{2}(g)$；$\beta$：HCl 的 $H_{2}O$ 溶液；过渡区；$\delta$：$KNO_{3}$ 的 $H_{2}O$ 溶液；$\epsilon$：K(Hg)；$\alpha'$：Pt(s)。” 因原碎片 token 无法组成通顺句，使用 `@@!160` 重组 token，理由即本条“图式碎片按版式复原”。

### 3b. 块 147、149（现行块 148、150）

- **原文定位**：PDF p.157（书页 134）：
  > W is the ratio of the coion concentration in the membrane and in the electrolytic solution,
  > and Q is the ratio of charge densities in the membrane and in the electrolytic solution concentration.
- **核对结论**：**符合，保持原样**。原文第二个“electrolytic solution concentration”确有多余的“concentration”，属原书行文冗余；现行译文“$W$ 是同离子在膜中与在电解质溶液中的浓度之比”“$Q$ 是膜中电荷密度与电解质溶液中电荷密度之比”已按式 6.44、6.45 的实际含义处理，未误译。
- **处理**：不改。

---

## 条目 4：块 203 / 186（96,487；6.11 A）

- **原文定位**：
  - PDF p.161（书页 138）NOTATION：“F　Faraday’s constant, 96,487 C/mol”。
  - PDF p.160（书页 137）：“6.11　A 0.1 mol/kg KOH solution is used to absorb carbon dioxide…”。
- **核对结论**：**需改**。原译“96, $487\,\text{C}$ /mol”是抽取把千位分隔符 96,487 截成两段；`$6.11\,\text{A}$` 则是题号 6.11 与冠词 A 被并进同一个行内公式，并非公式内容。另同块 `$KHCO_{3}?$` 把句末问号并入了公式。
- **处理**：
  - 块 204 改为“- $F$ 法拉第常数，96,487 $\text{C}$/mol”（`@@!204`；把 `$487\,\text{C}$` 还原为 `$\text{C}$`，因该条存疑正是千位分隔符截断）。
  - 块 187 改为“6.11 用 $0.1\,\text{mol/kg}$ KOH 溶液在填充柱中吸收空气流中的二氧化碳。……$KHCO_{3}$ 中的 $H$ 从何而来？……”（`@@!187`；删除题号+冠词的伪公式 token，问号移出公式）。

---

## 汇总

| 条目 | 原文页码（PDF/书页） | 核对结论 | 处理 |
|---|---|---|---|
| 1. 块 49/58（Table 6.1 段） | p.148–149 / 125–126 | 需改（已译，仍有重复残句） | 块 50 删重复半句、统一“结” |
| 2. 块 80/84/88（电池图式） | p.152–153 / 129–130 | 需改（左右可确证） | 块 81/85/89 补“左为…右为…” |
| 3a. 块 159（图式碎片） | p.158 / 135 | 需改（碎片非句子） | 块 160 按图式重写 |
| 3b. 块 147/149（W、Q 定义） | p.157 / 134 | 符合（原文冗余） | 不改 |
| 4. 块 203/186（96,487；6.11 A） | p.161/138；p.160/137 | 需改（抽取截断） | 块 204、187 修正 |

- 存疑条目：**4 条**。
- 散文修正：**7 块**（现行块 50、81、85、89、160、187、204）。
- `$$` 行间公式补丁：**0 块**。
- 无法确证：**0 条**。
- 块总数保持 **246**，本阶段未插入或删除任何块；未改动其他章节及工作区根目录文件。
