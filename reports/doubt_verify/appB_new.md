# 附录 B「上一轮复核新发现、未改」存疑项处理记录

处理范围：`reports/new_doubts.md` 的 `## appB（1 段）` 一节（该段仅登记 1 条「附带发现」），细节取自 `reports/doubt_verify/appB.md` 的「附带发现（不在存疑清单，未改）」节。
核对依据：*Electrochemical Systems* (Newman & Balsara, 4th ed.) 原书 PDF；用 `pdfprobe.py` 抽取文字层（p.561），并以 200 dpi 裁切图 `work/_appB_B4.png` 目视确认行列式的三行结构与竖线包络。
页码写法：「PDF 索引页 / 原书印刷页」；式 (B.4) 位于 PDF p.561 / 印刷 p.538。
块号：以现行 `proofread_20261106/translated_zh/appB_zh.md` 为准（**37 块**；本次操作后仍为 37 块，无插入、无删除）。

## 一、清单条目与本轮处理

| 条目 | 内容 | 页码 | 结论与处理 |
|---|---|---|---|
| 1 | 块 16 = 式 (B.4)：行列式 `|e_x e_y e_z ; ∂/∂x ∂/∂y ∂/∂z ; v_x v_y v_z|` 的三行结构与竖线未还原（三行竖线只包在中间一行） | p.561 / 538 | **需改**。`$$` 补丁 1 块（块 16，`\tag{B.4}` 不变），三行逐项重建 |

- 清单条目：**1 条**，可独立判定的校对点 **1 处**。
- 散文修正：**0 块**（本条纯属行间公式，不涉散文/行内公式）。
- `$$` 行间公式补丁：**1 块**（块 16）。
- 无法确证：**0 条**；块总数 37 → 37。
- 附带发现第 2 条（整章编译报 `unknown variable: oint`）经复核**不复现**，非译文缺陷，见第三节第 1 条。

## 二、逐项说明

### 条目 1：式 (B.4) 行列式 — 块 16 · p.561 / 538

- **原文**（PDF 文字层，与 200 dpi 裁切图 `work/_appB_B4.png` 逐项核对一致）：

  ```
  𝛀 = ∇× 𝐯 = | e_x  e_y  e_z |
              | ∂/∂x ∂/∂y ∂/∂z |
              | v_x  v_y  v_z |
            = 𝐞_x(∂v_z/∂y − ∂v_y/∂z) + 𝐞_y(∂v_x/∂z − ∂v_z/∂x) + 𝐞_z(∂v_y/∂x − ∂v_x/∂y).   (B.4)
  ```

  即：一对竖线包住**三行三列**的整块行列式（文字层里竖线呈十余个重复的 `|` 字形，正是跨三行的长竖线），首行 `e_x e_y e_z`、次行 `∂/∂x ∂/∂y ∂/∂z`、末行 `v_x v_y v_z`；右端展开三项与本块原有内容一致，**原书无笔误**。

- **改前**（块 16）：

  ```
  $$
  \begin{aligned}
  &\quad \mathbf{e}_{x} \mathbf{e}_{y} \mathbf{e}_{z} \\
  \Omega &= \nabla \times \mathbf{v} = |\partial/\partial x \partial/\partial y \partial/\partial z| \\
  &\quad v_{x} v_{y} v_{z} \\
  &= \mathbf{e}_{x}( … ) + \mathbf{e}_{y}( … ) + \mathbf{e}_{z}( … ).
  \end{aligned} \tag{B.4}
  $$
  ```

  缺陷正是清单所指：`e_x e_y e_z` 与 `v_x v_y v_z` 两行被挤到 `=` 之外、竖线只包住中间一行，读起来不成行列式；三列之间也无任何间隔。

- **改后**（块 16，`\tag{B.4}`、右端展开式、末句点逐字未动）：

  ```
  $$
  \begin{aligned}
  \Omega &= \nabla \times \mathbf{v} = | \mathbf{e}_{x} \quad \mathbf{e}_{y} \quad \mathbf{e}_{z} | \\
  &\quad \quad \quad | \partial/\partial x \quad \partial/\partial y \quad \partial/\partial z | \\
  &\quad \quad \quad | v_{x} \quad v_{y} \quad v_{z} | \\
  &= \mathbf{e}_{x}\left( \frac{\partial v_{z}}{\partial y} - \frac{\partial v_{y}}{\partial z} \right) + \mathbf{e}_{y}\left( \frac{\partial v_{x}}{\partial z} - \frac{\partial v_{z}}{\partial x} \right) + \mathbf{e}_{z}\left( \frac{\partial v_{y}}{\partial x} - \frac{\partial v_{x}}{\partial y} \right).
  \end{aligned} \tag{B.4}
  $$
  ```

- **为何是这个写法（转换链约束）**：本项目的 `stage4_compile_pdf.markdown_to_typst` 只识别 `\begin{aligned}`，`\begin{matrix}` / `\begin{pmatrix}` 会被原样打成字面 `"begin" ("matrix")`；`\left| … \right|` 亦无对应处理（会落成 `"left" |`）。aligned 的每一行是独立的数学组，竖线只能按本行高度缩放，无法跨行给出原书那种整块等高的长竖线。故按本次块 21、23、32 的同一手法，用三行 `aligned` 逐行录满九项，每行各以 `| … |` 包裹，列间用 `\quad` 分隔；第 2、3 行行首补 `\quad \quad \quad`，使三行竖线落在同一列（缩进量按首行 `Ω = ∇ × v = ` 的宽度实测取定）。这样既保留原书的三行三列结构与竖线包络，右端展开式也仍从行首 `=` 起排（与原书版式一致）。

- **渲染验证**：
  - 单块最小样例 `work/_cq3.typ/.png`（三行竖线对齐）；
  - 现行文件块 15–17 的片段编译 `work/_appB_chk2.typ/.png`（上下文正常，段落与式 (B.4) 衔接无断行异常）；
  - **整章编译** `work/_appB_full.typ/.pdf`（7 页，含封面与目录）第 3 页 `work/_appB_full_p2.png`：式 (B.4) 呈三行行列式，`Ω = ∇ × v = |e_x e_y e_z|`、以下两行竖线与首行同列对齐，右侧标号 (B.4) 位置正常，其后散文段落无位移。

- **范围说明**：本条只动行间公式块 16；块 17 散文中同一符号 `$\Omega$`、块 16 的 `\Omega` 均保持原有（非粗体）写法未动，理由见第三节第 2 条。

## 三、未改项与遗留（均已确证，但不属本次清单点名范围或属全书统一事项）

1. **`appB.md` 附带发现第 2 条「整章编译报 `unknown variable: oint`」已不复现**：用 `build_pdf.chapter_typ` 的同一条转换链（`markdown_to_typst` + `fix_math_artifacts` + typst 0.15）整章编译现行 `appB_zh.md`，**成功出 7 页 PDF**（`work/_appB_full.pdf`），表 B.1 的 `\oint` 行未再报错。该条属管线注记、非译文缺陷，本轮无译文可改；建议原记录作废或注明已随 `fix_math_artifacts` 的 `oint → integral.cont` 修复而消解。
2. **`Ω` 的粗体**：原书 p.561 的 `𝛀` 为**粗正体**（涡度按向量处理），译文块 16 与块 17 散文均作非粗 `\Omega`。改粗仅需 `\mathbf{\Omega}`（转换链支持），但块 17 同符号一并改动才不致章内不一致，且全书其余各章的 `\Omega` 亦为非粗——属全书记号统一事项，本轮未动（本次清单只点名「行列式的竖线与三行结构」）。
3. **三条竖线的右端未对齐**：原书行列式的两条竖线是整块等高、右端齐平；现写法每行独立取高，右竖线随各列实际宽度略有错位（首行 `e_x e_y e_z` 较窄）。这是转换链不支持跨行定界符的直接结果，三行左竖线已对齐、行列式读法无损；若后续 `stage4_compile_pdf` 支持 `\begin{matrix}` 或 `\left| \right|`，可按原样一体重建（届时用 `{{"16": "$$ \\Omega = \\nabla \\times \\mathbf{v} = \\left| \\begin{matrix} … \\end{matrix} \\right| = … \\tag{B.4} $$"}}` 回改即可）。
4. **未触及的内容**：正文与图注/表题未动（表 B.1 仍为英文原表）；参考文献区（块 35、36）未动；块 13 上一轮已定的段末改法保持原样。

## 四、操作记录

- **补丁文件**：`work/appB_disp_new.json`（首版，行首 1 个 `\quad`）→ `patch_blocks.py appB …`：`display changes 1`（替换块 16，`\tag{B.4}` 校验通过）；随后为对齐三行竖线作一次版式重补：`work/appB_disp_new2.json` → `patch_blocks.py appB …`：`display changes 1`。两步的旧→新原文均记入 `reports/display_patch_log.jsonl`（块 16 有第 105、111 两行记录，**后一条（newlen=605）为准**）。
- **完整性校验**：块数 **37 → 37**；与 `reviewed_20261106/translated_zh/appB_zh.md` 逐块比对，**仅块 16 不同**，其余 36 块逐字未变；`\tag` 序列 B.1–B.9 共 9 个，无重复、无缺号。
- **编译验证**：整章 7 页编译通过（`work/_appB_full.pdf`），式 (B.4) 见第 3 页 `work/_appB_full_p2.png`；另作块 15–17 片段编译 `work/_appB_chk2.png` 复核上下文。
- **边界**：仅改动 `proofread_20261106/translated_zh/appB_zh.md`；未触碰其他章节、工作区根目录 `translated_zh/`、`book_zh.*`、`reviewed_20261106/` 下的任何文件，未改动任何 `.py` 脚本；未翻译任何英文图注/表题。
