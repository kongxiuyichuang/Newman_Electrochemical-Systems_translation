# 流水线技术规范：提取、翻译与 Typst 出版级排版

> **适用项目**：*Electrochemical Systems* (4th Edition, John Newman & Nitash P. Balsara) 及同类高公式密度理工科英文专著中译与出版级 PDF 自动化构建。
> **核心目标**：实现从原生矢量/文本 PDF 到「结构化英文 Markdown $\rightarrow$ 专业术语受控中文 Markdown $\rightarrow$ 分章独立 PDF 与全书合订本 PDF」的 100% 自动化、可断点续传、零公式篡改与零排版重叠的端到端工程管线。

---

## 一、 可直接复用的总控 Prompt（Master System & Task Prompt）

在新建 Agent 会话或迁移至同类理工科专著翻译项目时，可直接复制以下完整 Prompt 指令：

```markdown
# Role & Objective
你是一名精通计算化学/电化学与出版级文档工程的 AI 专家。请将英文学术专著 PDF（如《Electrochemical Systems》）按章节完整提取、翻译为符合中国化学会（CCS）与 IUPAC 规范的学术中文，并编译生成每一章的独立 PDF（`chapters_pdf/chXX_zh.pdf`）以及全书合订本 PDF（`book_zh.pdf`）。

# 一、 强边界约束条件（Hard Boundary Constraints）

## 1. 图表与题注原样保留约束（100% Untranslated Figures & Captions）
- **插图提取**：以 300 DPI 提取 PDF 中所有插图至 `./images/Figure_<Ch>_<Num>.png`，严禁截断坐标轴标签、图例或子图编号 `(a)`, `(b)`。
- **题注与表头保留英文**：所有图片题注（`Figure X.Y: ...`）、表格标题（`Table X.Y ...`）及表格内部表头/数据行必须 **100% 保持英文原文与原始物理量符号**，严禁翻译或删改。
- **图文混排定位**：插图与表格必须紧跟在正文中首次引用该图表的自然段之后插入，禁止跨节漂移。

## 2. 数学公式与物理单位零篡改约束（Zero Formula & Unit Tampering）
- **行间公式（Block Math `$$ ... \tag{X.Y} $$`）**：
  1. **单行分式防误切**：含分式（`\frac`）、积分号（`\int`）、求和号（`\sum`）的单行公式行高较大，必须通过水平分式线矢量矩形（`page.get_drawings()` 中高度 `< 2pt`、宽度 `> 5pt` 的水平线段）聚类分子与分母，严禁将分子、分母拆分为多行独立公式（如公式 4.23, 4.24, 4.27, 4.35, 4.38, 4.39）。
  2. **多行公式防截断与错位**：对跨行对齐公式（`&=`, `\begin{aligned} ... \end{aligned}`）或共享右侧居中编号 `(X.Y)` 的方程组（`\begin{gathered} ... \end{gathered}`），必须根据公式块上下边界完整纳入所有子行，严禁漏提首行或尾行（如公式 2.12, 4.32, 4.40, 4.41）。
  3. **多字符化学基团与多重上下标严格对齐**：在解析字符级上下标时，必须按基准字符 `y` 坐标与字号动态聚类化学离子基团，确保如 $\mathrm{SO}_4^{2-}$、$\mathrm{Hg}_2\mathrm{Cl}_2$、$(c_{\mathrm{Cl}^-}^\lambda f_{\mathrm{Cl}^-}^\delta)^2$ 等复杂上下标严格还原为 `c_{\mathrm{SO}_{4}^{2-}}^{\delta}` 而非错位的 `SO^{24-}`（如公式 5.20, 5.26）。
  4. **矢量数学符号补全**：PDF 中以矢量路径绘制或使用特殊数学字体的符号（如求和号 `\sum`、积分号 `\int`、根号 `\sqrt{}`、向量粗体 `\mathbf{i}`、电化学电池相界面竖线 `|` 与虚线 `\vdots`）必须精确识别并还原为标准 LaTeX 宏。
- **行内公式（Inline Math `$ ... $`）与物理单位保护**：
  1. **行内公式完整性防截断**：行内含算术运算符（`+`, `-`, `=`, `/`）、微分算子（`d`）、初等函数（`ln`, `exp`, `sin`, `cos`）及上下标变量的完整代数式，必须合并包裹在同一个 `$ ... $` 内（例如提取为 `$1 + d ln f_{A}/d ln c$`，严禁碎片化切分为 `1 $+$ d ln $f_{A}/d$ ln $c$`）。
  2. **行内高大积分号与根号防跨行漂移**：行内积分号 $\int$ 与根号 $\sqrt{}$ 字形高度跨越两行时，必须按其视觉中心归属到真实所在行（如 `($\int IV dt$)` 与 `($\int IU dt$)`），严禁错位插入下一行英文单词内部（如 `$cell\int$` 或 `$equilib\int$ rium`）。
  3. **公式美元符号 `$` 严格成对与单位防误译**：行内数值与物理单位（如 `s`, `cm`, `mol/kg`, `S/cm`, `V`, `mV`, `bar`, `K`, `N`, `M`）必须原样保留英文符号（严禁将 `s` 译为“秒”或将 `$c_{\mathrm{Cl}^-}^\kappa = 0.1\,\text{N}$` 拆出未配对的 `$`）。

## 3. 整段上下文连贯翻译与专业电化学术语约束（Contextual Translation & Terminology）
- **整段合并后翻译**：PDF 提取阶段必须先将跨行断句（包括跨页断句与连字符 `-` 断词）合并为完整的英文自然段，再以整段为单位结合上下文进行翻译，严禁逐行直译导致语义断裂。
- **电化学专业术语强制规范（IUPAC / CCS 标准）**：
  - `molar concentration` $\rightarrow$ **摩尔浓度**（严禁译为“体积莫尔浓度”、“体积摩尔浓度”、“莫尔浓度”）
  - `molar` $\rightarrow$ **摩尔**（如 `molar activity coefficient` $\rightarrow$ **摩尔活度系数**，`partial molar` $\rightarrow$ **偏摩尔**，严禁出现“莫尔”）
  - `molality` / `molal concentration` $\rightarrow$ **质量摩尔浓度**；`molal activity coefficient` $\rightarrow$ **质量摩尔活度系数**
  - `electrochemical potential` $\rightarrow$ **电化学势**；`chemical potential` $\rightarrow$ **化学势**
  - `open-circuit potential` $\rightarrow$ **开路电位**；`overpotential` $\rightarrow$ **过电位**（`surface overpotential` $\rightarrow$ **表面过电位**，`concentration overpotential` $\rightarrow$ **浓差过电位**）
  - `liquid-junction potential` $\rightarrow$ **液接电位**（严禁译为“液体结合势”）
  - `transference number` $\rightarrow$ **迁移数**；`supporting electrolyte` $\rightarrow$ **支持电解质**；`limiting current` $\rightarrow$ **极限电流**
  - `normal calomel electrode` $\rightarrow$ **当量甘汞电极**（严禁译为“普通甘露电极”）
- **章节与小节标题专业化**：全书章标题与小节标题必须采用标准电化学学科术语（如 `4.1 IONIC DISTRIBUTIONS IN DILUTE SOLUTIONS` $\rightarrow$ `4.1 稀溶液中的离子分布`，`4.3 BINARY SOLUTIONS` $\rightarrow$ `4.3 二元溶液`，`PROBLEMS` $\rightarrow$ `习题`，`NOTATION` $\rightarrow$ `符号说明`）。

## 4. Typst 出版级 PDF 排版与防重叠约束（Typst PDF Typesetting Rules）
- **长公式自动缩放与换行（防编号重叠）**：使用 `#eq_row(body, tag)` 两列网格容器（`columns: (1fr, auto)`）排版带编号公式；当单行公式或电池示意图（如公式 2.108, 2.110, 2.111, 2.124）宽度较大时，自动按长度阶梯缩放字号（`8.8pt` / `8.0pt` / `7.2pt`）或转为多行对齐，确保公式主体与右侧 `(X.Y)` 编号绝对不发生重叠。
- **积分号上下限精确定位**：将 LaTeX `\int_{a}^{b}` 转换为 Typst `integral_(a)^(b)` 时，严禁在 `_(a)` 与 `^(b)` 之间插入空字符串 `""`（即严禁生成 `integral_(1)""^(2)`），确保积分上限准确渲染在积分号顶部（如公式 1.35）。
- **表格字号自适应与化学式文本无引号污染**：
  1. 表格统一包裹在 `#text(size: 8.2pt)[#table(..., inset: (x: 4pt, y: 4pt))]` 中，防止含长公式的表格（如 `Table 2.2`）出现公式强行折行。
  2. 处理 `\text{OH}`、`\mathrm{SO}_4^{2-}` 等正体化学符号时，严禁将 Typst 字符串双引号 `"` 转换为双撇号 `''`（`″`），彻底杜绝 PDF 中出现 `″OH″` 等多余符号。
- **分章断点保护与全书合订**：每完成一章的提取与翻译校验，立即生成该章独立 PDF（`chapters_pdf/chXX_zh.pdf`）并持久化段落翻译记忆库（`translated_zh/para_tm.json`）；全部 27 章完成后，一键合并生成带完整目录书签的 `book_zh.md` 与 `book_zh.pdf`。
```

---

## 二、 系统架构与核心脚本清单（Workflow Script Inventory）

整个工程位于工作区根目录 `<repo>/`，采用四阶段模块化架构与一个全书总控调度器：

| 脚本 / 配置文件 | 核心职责与关键函数 | 输入 $\rightarrow$ 输出 |
| :--- | :--- | :--- |
| [electrochemistry_glossary.json](./electrochemistry_glossary.json) | 电化学核心术语表（IUPAC/CCS 标准对照表）与禁翻物理量/单位白名单 | 供阶段 2/3/4 加载调用 |
| [stage1_extract.py](./stage1_extract.py) | 前 3 章基础提取与高精度插图导出器（300 DPI 提取全书图表） | 原书 PDF $\rightarrow$ `images/*.png`, `extracted_en/ch1..3_en.md` |
| [stage2_formula_repair.py](./stage2_formula_repair.py) | 公式定标与电化学电池相图（`\overset{\alpha}{\text{Pt}} \mid ...`）标准化修复器 | 修复 `ch1..3_en.md` 中复杂多行公式与表格 |
| [stage3_translate_validate.py](./stage3_translate_validate.py) | **核心翻译与 QA 校验引擎**：<br>• [`mask_paragraph_tokens`](./stage3_translate_validate.py#L388-L405)：掩码保护所有 `$ ... $` 行内公式与物理单位为 `EQTOKEN<id>`<br>• [`restore_paragraph_tokens_exact`](./stage3_translate_validate.py#L407-L443)：容错正则还原全部公式占位符，保证公式数量与内容 100% 守恒<br>• [`apply_post_glossary`](./stage3_translate_validate.py#L368-L386)：强制执行电化学术语修正（如 `摩尔浓度`、`摩尔`、`液接电位`）及断句小数点修复<br>• [`validate_chunk_qa`](./stage3_translate_validate.py#L580-L616)：逐节校验插图数、表格数、行间公式数、行内公式集合是否 100% 匹配 | `extracted_en/chX_en.md` $\rightarrow$ `translated_zh/chX_zh.md`, `translated_zh/para_tm.json`, `translated_zh/qa_report.json` |
| [stage4_compile_pdf.py](./stage4_compile_pdf.py) | **LaTeX-to-Typst 数学转换与出版级 PDF 编译器**：<br>• [`latex_to_typst_math`](./stage4_compile_pdf.py#L140-L430)：递归解析 `\frac`、`\sqrt`、`\overset`、`\begin{aligned}`、积分上下限 `integral_(a)^(b)` 与正体化学式 `"OH"`<br>• [`convert_md_table_to_typst`](./stage4_compile_pdf.py#L485-L535)：生成 `8.2pt` 三线表（Booktabs 风格）<br>• [`build_typst_document`](./stage4_compile_pdf.py#L580-L710)：构建 `#eq_row` 自适应长公式防重叠布局 | `translated_zh/*.md` $\rightarrow$ `chapters_pdf/*.typ`, `chapters_pdf/*.pdf`, `book_zh.pdf` |
| [run_all_chapters.py](./run_all_chapters.py) | **全书 27 章节总控调度器与智能公式提取器**：<br>• [`render_region_with_fractions`](./run_all_chapters.py#L180-L420)：基于矢量分式线聚类的 2D 公式重建算法<br>• [`wrap_inline_math_smart`](./run_all_chapters.py#L422-L545)：智能行内公式合并与配对修复器<br>• [`extract_chapter_smart`](./run_all_chapters.py#L750-L1030)：跨行段落合并、图表锚点定位与公式修复<br>• [`merge_and_compile_full_book`](./run_all_chapters.py#L1446-L1482)：全书合并与 `book_zh.pdf` 编译 | 一键驱动第 1–24 章及附录 A–C 的提取、翻译、分章 PDF 编译与全书合并 |

---

## 三、 关键技术难点与工程实现细节（Key Algorithmic Solutions）

### 1. 基于矢量分式线的 2D 公式重构算法（解决分式拆行与多行截断）
在 [run_all_chapters.py](./run_all_chapters.py) 中，提取器同时读取页面的文本字典（`page.get_text("rawdict")`）与矢量绘图路径（`page.get_drawings()`）：
- **识别分式线**：筛选页面内 `height < 2.0pt` 且 `width > 5.0pt` 的水平线段作为分式线候选 $(x_0, y_{\text{bar}}, x_1)$。
- **分子/分母空间聚类**：凡水平投影落在 $[x_0 - 0.8, x_1 + 0.8]$ 内、垂直距离在分式线上方 $18\text{pt}$ 内的字符归入分子（Numerator），下方 $18\text{pt}$ 内的字符归入分母（Denominator），递归合成为 `\frac{num}{den}`。
- **多字符化学上下标聚类**：将同一主符号右侧連続的下标/上标字符按字体大小（$< 0.82 \times \text{base\_size}$）与基线偏移量（$\Delta y > +1.2\text{pt}$ 为下标，$\Delta y < -1.8\text{pt}$ 为上标）合并，并在下标内部支持二级上下标（如 `c_{\mathrm{SO}_{4}^{2-}}^{\delta}`）。

### 2. 行内公式与单位掩码守恒机制（解决 `$` 失配与单位误译）
在 [stage3_translate_validate.py](./stage3_translate_validate.py) 中：
1. **翻译前掩码（Masking）**：将段落中每个 `$ ... $` 公式以及独立物理量单位（如 `0.1 M`、`10 bar`、`mol/kg`、`S/cm`）替换为唯一递增的纯字母数字令牌 `EQTOKEN1000`, `EQTOKEN1001`...
2. **翻译后容错还原（Exact Token Restoration）**：使用容错正则 `r'E\s*Q\s*T\s*[O0E]+\s*K\s*[E]*\s*N\s*(\d+)'` 匹配翻译引擎可能产生轻微拼写变形的占位符（如 `EQTOEKEN1008`），并校验 `used_ids == set(tok_map.keys())`，确保每一个行内公式与单位 100% 精确还原。

### 3. Typst 数学公式转换三大防坑规则
在 [stage4_compile_pdf.py](./stage4_compile_pdf.py) 中：
1. **积分上下限禁止插入空串**：`integral_(a)^(b)` 必须保持连续，仅在同向连续上下标（如 `_(a)_(b)` 或 `^(a)^(b)`）之间插入 `""`（即 `_(a)""_(b)`），防止积分上限掉到基线高度。
2. **保护 Typst 字符串双引号**：Unicode 数学符号规范化函数 `normalize_unicode_math` 仅在顶层调用一次（`_top=True`），且严禁将 ASCII `"` 映射为 `''`，保证 `\text{OH}` 转换成的 `"OH"` 不会在 PDF 中渲染出双撇号 `″OH″`。
3. **长公式阶梯字号防重叠**：当公式 LaTeX 源码长度 $> 185$ 字符或包含 $\ge 4$ 个相界面竖线 `\mid`（电化学电池图式）时，自动包裹 `#text(size: 8.8pt)` 至 `7.2pt`，配合 `#eq_row` 的 `columns: (1fr, auto)` 网格实现公式与编号零重叠。

---

## 四、 标准复现与运维命令（Reproduction Commands）

在 PowerShell 终端中进入工作目录 `d:\Newman_Electrochemical Systems_translation`，可使用以下命令执行全流程或局部增量更新：

```powershell
# 1. 运行全书完整流水线（已完成章节自动跳过，支持断点续传）
& "C:\ProgramData\anaconda3\python.exe" -u scripts/run_all_chapters.py all

# 2. 强制重跑指定单章（例如重跑第 4 章或第 5 章：重新提取 -> 翻译校验 -> 生成单章 PDF）
& "C:\ProgramData\anaconda3\python.exe" -u scripts/run_all_chapters.py rebuild_ch4
& "C:\ProgramData\anaconda3\python.exe" -u scripts/run_all_chapters.py rebuild_ch5

# 3. 术语表更新后的全书快速清洗、增量重译与全书 PDF 重编译（耗时约 40 秒）
& "C:\ProgramData\anaconda3\python.exe" -u scripts/run_all_chapters.py polish_all

# 4. 强制全书 27 章全部重新提取、重译、生成 27 个分章 PDF 并合并编译 book_zh.pdf
& "C:\ProgramData\anaconda3\python.exe" -u scripts/run_all_chapters.py rebuild_all

# 5. 仅合并现有 27 章译文并重新编译全书合订本 book_zh.pdf
& "C:\ProgramData\anaconda3\python.exe" -u scripts/run_all_chapters.py merge
```

---

## 五、 依赖环境与本机安装路径清单（Dependencies & Local Paths）

### 1. Python 解释器与包安装根目录
- **Python 解释器路径**：`C:\ProgramData\anaconda3\python.exe`（Python 3.12）
- **第三方依赖包本机安装目录（User Site-Packages）**：
  `C:\Users\win\AppData\Roaming\Python\Python312\site-packages`
- **系统字体依赖（Typst 编译中英文与数学公式调用）**：
  `C:\Windows\Fonts`（使用 `Times New Roman`、`SimSun` 宋体、`SimHei` 黑体、`Cambria Math`）

### 2. 核心第三方 Python Package 清单

| 包名 (Package) | 导入模块名 | 本机版本 | 本机具体安装路径 | 在工作流中的作用 |
| :--- | :--- | :--- | :--- | :--- |
| **`PyMuPDF`** | `import fitz` | `1.28.2` | `C:\Users\win\AppData\Roaming\Python\Python312\site-packages\fitz` (`pymupdf`) | 读取原书 PDF 文本坐标字典（`rawdict`）、提取矢量分式线路径（`get_drawings()`）、以 300 DPI 裁剪导出插图 PNG、统计生成 PDF 页数 |
| **`typst`** | `import typst` | `0.15.0` | `C:\Users\win\AppData\Roaming\Python\Python312\site-packages\typst` | 内嵌 Rust 编译的 Typst 排版引擎 Python 绑定（无需独立安装外部 Typst CLI），直接将 `.typ` 源码编译为出版级 `.pdf` |
| **`translators`** | `import translators as ts` | `6.0.4` | `C:\Users\win\AppData\Roaming\Python\Python312\site-packages\translators` | 在 [stage3_translate_validate.py](./stage3_translate_validate.py) 中提供多引擎自动轮询翻译（`caiyun`、`alibaba`、`sogou`）与故障回退 |
| **`deep-translator`** | `from deep_translator import GoogleTranslator` | `1.11.4` | `C:\Users\win\AppData\Roaming\Python\Python312\site-packages\deep_translator` | 备用神经机器翻译接口 |
| **`requests`** | `import requests` | `2.33.1` | `C:\Users\win\AppData\Roaming\Python\Python312\site-packages\requests` | 翻译引擎底层 HTTP 会话传输依赖 |
| **Python 标准库** | `os, sys, re, json, time, glob, pathlib, hashlib` | 内置 (`3.12`) | `C:\ProgramData\anaconda3\Lib\` | 正则公式解析、AST 括号配对、JSON 翻译记忆库（`para_tm.json`）读写与 QA 校验 |

### 3. 在新环境一键安装全部依赖命令
```powershell
& "C:\ProgramData\anaconda3\python.exe" -m pip install pymupdf==1.28.2 typst==0.15.0 translators==6.0.4 deep-translator==1.11.4 requests==2.33.1
```

---

## 六、 最终产出物归档清单（Deliverables Archive）

1. **全书最终文件**：
   - 英文全书 Markdown：[book_en.md](./book_en.md)（1.43 MB）
   - 中文全书 Markdown：[book_zh.md](./book_zh.md)（1.19 MB）
   - 中文全书出版级 PDF：[book_zh.pdf](./book_zh.pdf)（548 页，20.68 MB，含完整中文章节目录与矢量公式图表）
2. **分章节产物目录**：
   - 分章英文提取稿：`extracted_en/ch1_en.md` .. `extracted_en/ch24_en.md`、`extracted_en/appA_en.md` .. `extracted_en/appC_en.md`
   - 分章中文翻译稿：`translated_zh/ch1_zh.md` .. `translated_zh/ch24_zh.md`、`translated_zh/appA_zh.md` .. `translated_zh/appC_zh.md`
   - 分章独立 PDF：`chapters_pdf/ch01_zh.pdf` .. `chapters_pdf/ch24_zh.pdf`、`chapters_pdf/appA_zh.pdf` .. `chapters_pdf/appC_zh.pdf`（共 27 个独立 PDF）
   - 段落级翻译记忆库与 QA 报告：[para_tm.json](./translated_zh/para_tm.json)、[qa_report.json](./translated_zh/qa_report.json)

---

---

> 审核/校订阶段的流程见 [REVIEW_WORKFLOW.md](REVIEW_WORKFLOW.md)，发布前的自动化校验见 [VERIFICATION.md](VERIFICATION.md)。
