# 附录 B「存疑」复核记录（据原书 PDF 逐条核对）

核对范围：`proofread_20261106/reports/doubts_raw.md` 中 `## appB（1 条）` 一节。该条以块号并列表述（显示公式块 12/21/23/30/32、散文块 22），故按块拆为 6 个核对点，另附 1 处同源的关联修正。
核对依据：*Electrochemical Systems* (Newman & Balsara, 4th ed.) 原书 PDF，用 `proofread_20261106/pdfprobe.py` 抽取原文；式 (B.6) 的矩阵另以 500 dpi 裁切目验（`work/_appB_B6.png`），式 (B.9) 以 200 dpi 目验（`work/_appB_B9.png`），以排除文本层拆碎公式造成的误读。
页码写法：「PDF 索引页 / 原书印刷页」。式 (B.3)–(B.7) 位于 PDF p.561 / 印刷 p.538；式 (B.8)、(B.9) 位于 PDF p.564 / 印刷 p.541。

## 总览

| # | 条目（摘录） | 原书页码 | 结论 | 处理 |
|---|---|---|---|---|
| 1 | 块 12 = 式 (B.3) 「∂ρ/∂t = −∇·(ρv)」 | p.561 / 538 | 符合 | 现状与原文一致，不改 |
| 2 | 块 30 = 式 (B.8) 「f = n·τ」 | p.564 / 541 | 符合 | 现状与原文一致，不改 |
| 3 | 块 21 = 式 (B.6) 矢量梯度的 3×3 矩阵（提取错乱） | p.561 / 538 | **需改** | `patch_blocks.py` 重写块 21 |
| 4 | 块 23 = 式 (B.7) τ·a 的三行展开（提取错乱） | p.561 / 538 | **需改** | `patch_blocks.py` 重写块 23 |
| 5 | 块 32 = 式 (B.9) 三个方向分量（提取错乱） | p.564 / 541 | **需改** | `patch_blocks.py` 重写块 32 |
| 6 | 块 22 散文「张量是作用于矢量的算符……」 | p.561 / 538 | 符合 | 保留原样（英文侧残留的 5 个碎片 token 属式 B.6，已随第 3 条归位） |
| 附 | 块 13 段末内联碎片「即 ∂ρ = −∇·(ρv) ∂t」 | p.561 / 538 | **需改** | `@@!13` 覆盖（理由见该条） |

结果：**行间公式补丁 3 块**（21、23、32，均为 `$$` 块），**散文修正 1 块**（块 13，因删去式 (B.3) 的重复内联碎片而必然改动行内公式 token，按规则用 `!` 覆盖并说明理由）；无法确证 0 条；块数保持 **37** 不变，未插入、未删除任何块。

## 逐条说明

### 1. 块 12 = 式 (B.3)

- **原文页码**：p.561 / 538。
- **原文**（PDF 文本层，公式与紧随其后的读法行）：
  `Then, the equation of continuity says` / `𝜕𝜌/𝜕t = −∇⋅(𝜌𝐯)` / `rate of accumulation = rate of convergence or net input.`
- **核对结论**：**符合**。现行块为 `$\frac{\partial\rho}{\partial t} = -\nabla \cdot (\rho\mathbf{v}).$`（tag B.3），与原书逐项一致（含句末句点）。审校记录把它列为「显示公式块」但未列入「提取错乱」名单，判断正确。
- **处理**：不改。

### 2. 块 30 = 式 (B.8)

- **原文页码**：p.564 / 541。
- **原文**：`The stress 𝛕 due to viscous forces is a tensor (see Section 15.2). Its nine components tell us the force acting on surfaces with various orientations:` / `𝐟 = 𝐧⋅𝛕,` / `(B.8)`
- **核对结论**：**符合**。现行块 `$\mathbf{f} = \mathbf{n} \cdot \tau,$`（tag B.8）与原书一致。
- **处理**：不改。

### 3. 块 21 = 式 (B.6)（需改）

- **原文页码**：p.561 / 538。
- **原文**（PDF 文本层按行读出，与 500 dpi 裁切图逐格核对一致；原书用一对大圆括号包住 3×3 阵）：

  | | 第 1 列 | 第 2 列 | 第 3 列 |
  |---|---|---|---|
  | 第 1 行 | ∂v_x/∂x | ∂v_y/∂y | ∂v_z/∂z |
  | 第 2 行 | ∂v_x/∂y | ∂v_y/∂y | ∂v_z/∂y |
  | 第 3 行 | ∂v_x/∂z | ∂v_y/∂z | ∂v_z/∂z |

- **核对结论**：**需改**。旧译文块为 `$\nabla\mathbf{v} = ( \frac{\partial v_{x}}{\partial^{\partial}v_{x}^{x}} \frac{}{\partial y} \frac{\partial v_{y}}{\partial^{\partial}v_{y}^{y}} \frac{}{\partial^{\partial}v^{y}} \frac{\partial v_{z}}{\partial^{\partial}v_{z}^{z}} \frac{}{\partial y} ).$`——分母被上标吃掉、`\frac{}{∂y}` 空分子，九个分量只剩三个可辨，实为提取错乱，不是排版取舍问题。图像目验确认原书矩阵结构清晰，可确证。
- **一处需登记的原文特征**：原书第 1 行三个分母依次为 x、y、z，与第 2、3 行（分母一律为 y、z）体例不同；按表 B.1 第 1(h) 条「(∇v)_ij = ∂v_j/∂x_i」，第 1 行本应统一为 ∂/∂x。p.561 的图像分辨率足以确认原书**确实如此排印**（不是抽取错误），故按「以原文为准」照录，不作「纠正」，仅在此登记疑为原书笔误。
- **处理**：`patch_blocks.py` 重写块 21（保留同一 `\tag{B.6}`），九个分量按上表逐格录入。因本章既有 73 个行间公式一律使用 `\begin{aligned}`、且 `stage4_compile_pdf.py` 的 LaTeX→Typst 转换器只识别 `\begin{aligned}`（`\begin{matrix}` / `\begin{pmatrix}` 会被原样转成字面 `"begin" ("matrix")` 打进 PDF），故用三行 `aligned` + `\left( \right)` + `\quad` 分列表达该矩阵（与块 16 式 (B.4) 行列式的既有处理手法一致），并用真实构建链渲染复核，三行三列对齐正常。

### 4. 块 23 = 式 (B.7)（需改）

- **原文页码**：p.561 / 538。
- **原文**：
  `𝛕⋅𝐚 = 𝐞_x(τ_xx a_x + τ_xy a_y + τ_xz a_z)`
  `+ 𝐞_y(τ_yx a_x + τ_yy a_y + τ_yz a_z)`
  `+ 𝐞_z(τ_zx a_x + τ_zy a_y + τ_zz a_z).`
- **核对结论**：**需改**。旧译文块把三行压成两行并大量错位：`\mathbf{e}_{x}(\tau_{xx}a_{^{x}a}+ …)_{a}`、`^{+}+^{\mathbf{e}}\mathbf{e}_{z}^{y}((\tau_{zx}^{\tau_{yx}}a_{x}^{x}+^{+}…))`，上下标互串、`a_{^{x}a}` 之类碎片无法阅读，属确证的提取错乱。原书九项结构明确（x 行：xx、xy、xz；y 行：yx、yy、yz；z 行：zx、zy、zz），可确证。
- **处理**：`patch_blocks.py` 重写块 23（保留 `\tag{B.7}`）：首行 `\tau\cdot\mathbf{a} = \mathbf{e}_{x}(…)`，后两行以 `&\quad +` 续行，与原书三行版式一致。

### 5. 块 32 = 式 (B.9)（需改）

- **原文页码**：p.564 / 541。
- **原文**（三行，末行结句点；黏度符号为希腊 ν 斜体，PDF 文本层落成拉丁 `𝑣`）：
  `∂v_x/∂t + v_x ∂v_x/∂x + v_y ∂v_x/∂y + v_z ∂v_x/∂z = −(1/ρ)∂p/∂x + ν(∂²v_x/∂x² + ∂²v_x/∂y² + ∂²v_x/∂z²) + g_x.`（y、z 两行同构）
- **核对结论**：**需改**。旧译文块第 1 行整行塌陷：首项作 `\frac{x}{\partial t}`、第二、三项作 `\frac{x}{\partial x}`（分子丢掉 `\partial v_{x}`），右端作 `-_{\rho\partial x}`（丢掉 `\frac{1}{}` 与 `\partial p`），黏度排成拉丁 `v` 而非原书的希腊 ν，重力项只写 `g` 无下标（原书为 `g_x`、`g_y`、`g_z`）。第 2、3 行虽基本正确，同样缺 `g` 的下标。原书 200 dpi 图像可逐项确认，可确证。
- **处理**：`patch_blocks.py` 重写块 32（保留 `\tag{B.9}`）：三行完整录入，黏度改 `\nu`，重力项补 `g_{x}`、`g_{y}`、`g_{z}`，末行保留句点。

### 6. 块 22 散文（符合）

- **原文页码**：p.561 / 538。
- **原文**：`A tensor is an operator for vectors. The result of a tensor operating on a vector is another vector:`
- **核对结论**：**符合**。英文抽取在 B.6 公式之后、这句话之前多出 5 个碎片 token（`$\partial v_{x}_{y} \partial v_{z}$`、`$\partial z \partial z \partial z$` 一类），其实是式 (B.6) 矩阵第三列被溢出到正文的残留；原书该处**没有**任何公式文字，只有这一句两小句。现行译文「张量是作用于矢量的算符。张量作用于一个矢量，所得结果仍是矢量：」与原书完全对应，碎片已不在正文中。
- **处理**：不改（该块此前若曾以 `!` 覆盖删去碎片，结论是**保留**：碎片已随第 3 条回到式 (B.6) 的矩阵内，正文无须再补任何 token）。

### 附. 块 13 段末内联碎片（关联修正）

- **原文页码**：p.561 / 538。
- **原文**：同一段的读法行 `rate of accumulation = rate of convergence or net input.`，式 (B.3) 在该段中只作为一个行间公式出现**一次**（本译本的版式把它提为带编号的显示公式块 12，正文段落随之承接）。
- **核对结论**：**需改**。旧译文段末作「于是，连续性方程表明：积累速率 $=$ 收敛速率或净输入，即 `$\partial\rho$` `$= -\nabla \cdot (\rho\mathbf{v})$` `$\partial t$`。」——分数被拆成 `$\partial\rho$`、`$\partial t$` 两个碎片，读作「即 ∂ρ = −∇·(ρv) ∂t」，且与正上方刚出现的式 (B.3) 重复。这属于本条存疑所指「显示公式 12」的同一处提取缺陷（碎片即式 B.3 的 token 被挤进正文），故一并修正。
- **处理**：`@@!13` 覆盖，段末改为「于是，连续性方程表明：积累速率 $=$ 收敛速率或净输入。」（删去重复且残缺的内联式，`$=$` 保留）。用 `!` 的理由：本条的修改对象正是被拆碎的内联公式 token（删去 `$\partial\rho$`、`$= -\nabla \cdot (\rho\mathbf{v})$`、`$\partial t$`），`check_fixes.py` 的 token 一致性校验必须放行。

## 操作记录

- **公式补丁（先做）**：`work/appB_disp.json` → `patch_blocks.py appB`（patched 3：块 21、23、32）；随后对块 21 作一次版式复核重补（`work/appB_disp2.json` → patched 1），最终 B.6 定稿为三行 `aligned` 版。两步的旧→新原文均记入 `reports/display_patch_log.jsonl`（块 21 有两条记录，后一条为准）。
- **散文修正（后做）**：`work/appB_doubt.fix`（仅 `@@!13` 一条）→ `mkfix.py appB`（entries=1）→ `check_fixes.py appB`（OK 1 / REJECTED 0）→ `align_tool.py apply appB`（applied=1，rejected=0）。修订记录：`reports/apply_log.jsonl` 新增 `{"chapter": "appB", "applied": 1, "rejected": []}`，fixes 文件已归档为 `fixes/applied/appB_185422.json`。
- **渲染复核**：用 `build_pdf.py` 的同一条转换链（`stage4_compile_pdf.markdown_to_typst` + `fix_math_artifacts` + typst 0.15）只编译含式 (B.3)/(B.6)/(B.7)/(B.9) 的片段，三处重写块版式正常（B.6 三行三列对齐、B.7 三行、B.9 三行且 `=` 对齐），图见 `work/_appB_eq_p2.png`、`work/_appB_eq_p3.png`。
- 复核后 `translated_zh/appB_zh.md` 块 13 为：「质量通量为 $\rho v$，表示单位面积上传质的方向和大小； $\nabla \cdot (\rho v)$ 表示质量自某一点流出的速率——散度之名即由此而来。可以把 $- \nabla \cdot (\rho v)$ 称为质量通量 $\rho v$ 的收敛。于是，连续性方程表明：积累速率 $=$ 收敛速率或净输入。」
- 块数 37（与修订前一致），未插入、未删除块；未触碰其他章节译文、工作区根目录 `translated_zh\`、`book_zh.*` 及任何 `.py` 脚本。

## 附带发现（不在存疑清单，未改）

- **块 16 = 式 (B.4)**（p.561 / 538）：原书是标准行列式 `Ω = ∇×v = |e_x e_y e_z ; ∂/∂x ∂/∂y ∂/∂z ; v_x v_y v_z|`，现行块把三行竖线只包在中间一行（`= |\partial/\partial x …|`），行列式的竖线与三行结构未还原。其右侧展开式与原书一致，语义无误，且不在本条存疑所列块号内，本阶段未动；建议下一轮按本次块 21 的手法重建（三行 `aligned`，首行前置 `|`、末行后置 `|`）。
- **整章编译的既有障碍**（与本次补丁无关，仅登记）：以 `build_pdf.py` 的同一转换链整章编译 `appB_zh.md`，会报 `unknown variable: oint`（表 B.1 一带）。已用「把块 21 还原为修订前文本」的对照实验确认：**修订前同样报同一错误**，且本次改动的三块单独编译均正常，故该故障既非本次补丁引入、也不影响本节存疑的核对结论；但若后续要单独出 `appB_zh.pdf`，需先在转换器里处理表 B.1 的 `\oint` 行（表块单独编译时正常，说明是整章拼接时的解析问题），留待管线段处理。
