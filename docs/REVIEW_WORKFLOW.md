# 审核与校订工作流（Proofreading & Review Workflow）

> 本节记录**初译完成之后**的逐轮审核校订工作：如何在译稿上定位缺陷、如何修复、如何重编译与归档。适用于「审稿人指出某一式/表/图有问题 $\rightarrow$ 修复 $\rightarrow$ 重新出书」的循环。

### 1. 目录布局（初译 $\rightarrow$ 审校 $\rightarrow$ 归档）

| 目录 / 文件 | 角色 | 说明 |
| :--- | :--- | :--- |
| `translated_zh/*.md` | **审校唯一真源** | 27 个分章中文 Markdown（ch1–ch24 + appA–appC）；所有修改只改这里，不直接改 PDF |
| `scripts/` | 审校工作区 | 编译器 `build_pdf.py`、归档器 `（归档由项目内部完成，发布物不含此步）`、各类定位/扫描脚本、渲染缓存（`work/`，不随发布） |
| `scripts/build_pdf.py` | 审校专用编译器 | 由 `translated_zh/*.md` 生成分章 `.typ/.pdf` 与全书 `book_zh_reviewed.pdf`；内置全部「LaTeX$\rightarrow$Typst」补丁 |
| `scripts/`（项目内部归档器未随发布） | 归档器 | 生成 `build/`：27 章 md、分章 PDF、全书 PDF、reports、README（含逐轮改动记录） |
| `build/` | **只读交付归档** | 每轮校订后重建，作为可交付快照 |
| `images/Figure_*.png` | 插图 | 逐图从原书 PDF 重新裁剪；只读属性需先清除才能覆盖 |

### 2. 单轮审校闭环（标准六步）

1. **定位**：用 `python scripts/show_eq.py chN X.Y` 打印指定式子的分块源码；`python scripts/list_eqs.py chN` 列出全章标签；`python scripts/findblk.py 关键词` 定位段落；`python scripts/showex.py chN 12.3` 定位习题。
2. **判定缺陷类型**：查 §4 的「缺陷分类与处置对照表」，确定是改 md 文本、改公式记法，还是重裁图/重建表。
3. **修改 md**：优先写一次性 Python 脚本（`scripts/fix_*.py`）做**整块替换**，避免宽松正则误伤（历史教训：一次按短语替换曾误伤习题 6.1 的电池图式）。脚本执行前先 `print(count)` 确认命中数。
4. **单章编译**：`python scripts/build_pdf.py --chapter chN`，观察页数与是否报错（Typst 报错常见于未配对 `$`、`\left`/`\right`、`vmat` 单元格不规范）。
5. **图像核对**：用 PyMuPDF 按标签定位并裁剪该式附近区域（95–300 dpi）后目视检查，确认字形、斜体、上下标、编号位置无误；改一处罚一处，不做「批量改完再抽查」。
6. **全书重编 + 归档**：`build_pdf.py`（默认编全书）$\rightarrow$ `（归档由项目内部完成，发布物不含此步）` $\rightarrow$ 校验 27 章 md 哈希一致（`diff []`）、全书页数、`TOC count=1`、页眉「译：锂电之路」。

### 3. 常用审查工具一览

| 脚本 | 用途 | 典型命令 |
| :--- | :--- | :--- |
| `show_eq.py` | 按 `\tag{X.Y}` 打印公式块源码 | `python show_eq.py ch8 8.8 8.19` |
| `list_eqs.py` | 列出某章全部公式标签 | `python list_eqs.py ch12` |
| `showex.py` | 打印某章习题块 | `python showex.py ch21 21.3` |
| `findblk.py` | 按中文/英文片段定位所在块 | `python findblk.py 电荷转移` |
| `scan_bad_closers.py` / `scan_constructs.py` / `scan_env.py` | 扫描未配对括号、可疑 LaTeX 构造、环境残留 | `python scan_bad_closers.py` |
| `repair_image_paths.py` | 修复题注清理时被删掉下划线的图片路径 | `python repair_image_paths.py` |
| `audit_zh.py` / `align_tool.py` / `check_fixes.py` | 早期「对照原书逐段审计 $\rightarrow$ 结构化修订集」流水线（align 报告 + fixes JSON + apply） | `python align_tool.py apply ch7` |

### 4. 缺陷分类与处置对照表（本项目高频问题）

| 现象 | 根因 | 处置 |
| :--- | :--- | :--- |
| 公式里出现正体的 `RT`、`nF`、`rv`、`cv`、`nFD`、`ZF`、`xy` | 转换器把**连续两个及以上字母**当作一个「文字词」输出（正体） | 在 md 中拆成单字母：`R T`、`n F`、`r v_{z}`、`n F D_{R}`；扫描时用 `show_eq.py` 逐式核对 |
| 积分号后 `rv_z dr`、`xI_0(x)dx` 等正体 | 同上 | 拆为 `r v_{z} d r`、`x I_{0}(x) d x` |
| `^{*}` 星号跑到平衡箭头正上方 | `^{*}` 附着到前一个符号（箭头） | 用 `\text{}^{*}` 给星号一个空基元：`\rightleftharpoons\text{}^{*}OH` |
| `\left\{`/`\left.`、`\right\}`、`\left|` 印出 “left/right” | 转换器不支持 `\left…\right` 的括号类 | 花括号改用 `\lbrace`/`\rbrace`（`build_pdf` 映射为 `lr(brace.l … brace.r)`）；求值竖线改用括号+下标记法 |
| `\text{\quad\text{at}\quad}` 印出 “text” | `\text{}` 嵌套 | 改为 `\quad\text{at}\quad`；`at`/`and` 两侧统一用 `\quad` 留白 |
| `\overline{S}` 印出 “overline (S)” | 转换器输出带空格的函数名 | `build_pdf` 内 `overline (` $\rightarrow$ `overline(` |
| 矩阵/行列式错乱、单元格丢失 | 转换器不支持 `\begin{pmatrix}`、`\begin{vmatrix}`，且 `aligned` 内的 `&`/`\\` 会被拆散 | 用自定义哨兵 `\vmat{a & b \\ c & d}`、`\vdet{…}`；`build_pdf._fix_matrix_envs` 按括号配对解析后生成 Typst `mat(delim: "(", …)`；矩阵必须独立成块，不可放进 `aligned` |
| 化学式 `H_2O`、`SO_4^{2-}`、`Fe^{2+}` 呈斜体 | 数学模式默认斜体 | 包 `\mathrm{…}`（如 `\mathrm{H_{2}O}`、`\mathrm{Fe}^{2+}`）；**单遍**交替正则替换，切勿先换 `OOH` 再换 `OH`（会嵌套） |
| 表格被拆成多行/空列、表头错位 | 提取时跨行合并失败 | 按原书重建为 2–5 列网格；`Table X.Y` 与 `Table X.Y (Continued)` 分开；分隔符行只在表头下保留一行 |
| 图片把公式/正文裁进去、坐标轴被切 | 裁剪框按文本块估算 | 用 `page.get_drawings()` 求图形并集 bbox，再按图内文字标签扩展边距；400 dpi 重裁并目视核对 |
| 代码清单连成一段 | 提取时按段落合并 | md 中用 `@@CODE@@ … @@ENDCODE@@` 包裹，`build_pdf` 转成 Typst `#raw()` 等宽块 |
| 习题首行缩进不一致 | 正文统一首行缩进 | `build_pdf._no_indent_exercises` 对「习题」段内每个 `X.Y` 条目套 `#block[#set par(first-line-indent: 0em) …]` |
| 公式内 `\text{at}` 后无空格、`1ton` | 空格被吞 | `1\text{ to }n`、`\quad\text{at}\quad` |
| `\sim`、`\le`、`\cong` 印成字母 sim/le/cong | 转换器输出带引号单词 | `build_pdf` 映射：`"sim"→tilde.op`、`"le"→lt.eq`、`"ge"→gt.eq`、`"cong"→tilde.equiv` |
| 表格中 `$/m³` 的 `$` 消失 | Markdown 把首个 `$` 当数学起点 | 单元格写 `$\dollar/m^{3}$`，`build_pdf` 把 `"dollar"` 映射为 `\$` |

### 5. `build_pdf.py` 的关键后处理（`fix_math_artifacts` 等）

- `_code_blocks` / `_insert_code`：`@@CODE@@` 代码块 $\rightarrow$ `#raw(...)`；
- `_fix_matrix_envs`：`\vmat`/`\vdet` $\rightarrow$ `mat(delim: …)`；
- `_no_indent_exercises`：习题条目顶格；
- 引号化符号还原：`"bar"→bar(`、`"overline"→overline(`、`"mathcal"→cal(`、`"mathbb"→bb(`、`"mathrm"→upright(`；
- 关系符与杂项：`"sim"`、`"le"`、`"ge"`、`"cong"`、`"lbrace"/"rbrace"`、`"dollar"`、`"varsigma"`、`"angle"`；
- `chapter_typ` 入口先把 `\left\{`、`\right\}` 预处理为 `\lbrace`、`\rbrace`。

### 6. 插图重裁标准流程

```python
import pymupdf
d = pymupdf.open("Electrochemical Systems (John Newman, Nitash P. Balsara).pdf")
p = d[<源页>]
band = [dr["rect"] for dr in p.get_drawings() if dr["rect"].y0 > y0 and dr["rect"].y1 < y1]
u = band[0]
for r in band[1:]:
    u |= r                      # 图形对象并集
clip = pymupdf.Rect(u.x0 - 15, u.y0 - 15, u.x1 + 15, u.y1 + 60)   # 留出轴标/图例
p.get_pixmap(dpi=400, clip=clip).save("images/Figure_X_Y.png")
```

要点：①先看 `page.get_text("blocks")` 确认图注、公式与图的 y 区间，避免把公式/正文裁进去；②纵横轴标签常在图形 bbox 之外，需额外留白；③`images/` 下文件多为只读，覆盖前先 `attrib -R`，或在 Python 中写入临时文件再 `shutil.copyfile`。

### 7. 编译与一致性校验（每轮必做）

```powershell
# 1) 重新编译受影响的分章（示例：第 8、18 章）
& "C:\ProgramData\anaconda3\python.exe" -u scripts\build_pdf.py --chapter ch8 ch18

# 2) 重编全书（无参数即编全书，输出 build/book_zh_reviewed.pdf）
& "C:\ProgramData\anaconda3\python.exe" -u scripts\build_pdf.py

# 3) 自动化校验（清单哈希 + Markdown 静态检查 + 单章编译）
& "C:\ProgramData\anaconda3\python.exe" verification\run_checks.py
```

验收口径：

- `build/<ch>_zh.pdf` 页数与上一轮相比只应因修改而小幅变动；
- 全书 `TOC count=1`（脚本会打印），页眉为「译：锂电之路」；
- `verification/run_checks.py` 全部 PASS，生成的 `verification/results/latest.md` 无 FAIL 项。

### 8. 工程注意事项（踩坑记录）

1. **PowerShell 传 Python 内联脚本极易被 `$`、反引号、反斜杠破坏**：涉及 `$$`、`\\`、中文引号时，一律写成 `.py` 文件再执行。
2. **Python 字符串转义**：`"\nabla"` 会变成换行+`abla`、`"\frac"` 变成换页+`rac`；生成 LaTeX 时用 `chr(92)` 拼接或 raw string，写文件后抽查字节。
3. **一次性整块替换优于多次局部替换**：多次替换会命中上一次插入的内容（如 `OOH` 内的 `OH`），必须单遍 `re.sub` + 交替分支。
4. **不要用 `\ `（反斜杠+空格）做间距**：转换器会当换行；统一用 `\quad`、`\,`、`\text{ to }`。
5. **矩阵、代码块不能嵌入 `aligned`**：`&` 与 `\\` 会被行对齐解析器先行拆散，必须独立成块。
6. **改动前先 `show_eq.py` 看原 md**：确认是「记法问题」还是「内容缺失/错位」，再决定改法；本项目中多起「公式重复」其实是插图误裁或块残留，而非公式本身。
