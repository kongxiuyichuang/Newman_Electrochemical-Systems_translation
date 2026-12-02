# *Electrochemical Systems* — 中文学术译本与 Typst 出版流水线

> 以 Newman & Balsara《Electrochemical Systems》(4th ed.) 为对象的**可复现**翻译—排版—审校工程：
> 英文 PDF → 结构化 Markdown → 受控术语中文 Markdown → 分章 / 全书 Typst PDF，并附带逐轮审校工作流与自动化校验。

- **规模**：27 个单元（第 1–24 章 + 附录 A/B/C），全书约 560 页；分章 PDF 各自带封面与本节目录。
- **特点**：公式零篡改（逐式对照原书重建）、图表题注保留英文、化学物种正体、中文术语遵循 IUPAC/CCS 习惯。
- **可复现**：所有转换/排版补丁集中在 `scripts/build_pdf.py`，审校流程见 [docs/REVIEW_WORKFLOW.md](docs/REVIEW_WORKFLOW.md)，自动化校验见 [docs/VERIFICATION.md](docs/VERIFICATION.md)。

---

## 1. 仓库结构

```
.
├── scripts/                  # 全部可执行代码
│   ├── stage1_extract.py         # PDF → 英文 Markdown（按坐标聚类公式、导出 300–400 dpi 插图）
│   ├── stage2_build_glossary.py  # 术语表构建
│   ├── stage3_translate_validate.py # 段落级翻译 + 公式掩码守恒 + QA
│   ├── stage4_compile_pdf.py     # LaTeX → Typst 数学转换、三线表、#eq_row 版式
│   ├── run_all_chapters.py       # 27 单元总控（断点续传）
│   ├── build_pdf.py              # 审校版编译器：分章 PDF / 全书 PDF（含全部排版补丁）
│   └── show_eq.py, list_eqs.py, findblk.py, audit_zh.py, scan_*.py …  # 定位与扫描小工具
├── translated_zh/            # 27 个分章中文 Markdown（唯一真源）
├── extracted_en/             # 27 个分章英文 Markdown（提取结果，供对照）
├── images/                   # 插图（Figure_*.png，按原书页面重裁）
├── reports/                  # 审校记录：align/ 逐段对照、review_notes/ 逐条说明、qa_after.md 等
├── docs/
│   ├── WORKFLOW.md           # 全流程技术规范（提取/翻译/排版）
│   ├── REVIEW_WORKFLOW.md    # 审校与校订工作流（六步闭环、缺陷处置表）
│   ├── VERIFICATION.md       # 校验方法、检查项与最近一次结果
│   └── CHANGELOG.md          # 逐轮校订记录（第 1–63 轮）
├── verification/             # 自动化校验脚本与结果
│   ├── checks.py             # 清单哈希 / Markdown 静态检查 / 单章编译
│   ├── run_checks.py         # 一键运行
│   └── results/latest.{json,md}
├── samples/                  # 样例输出（ch8 / ch13 / ch22 分章 PDF）
├── book/                     # 原书 PDF + 编译完成的全书 PDF（版权见 NOTICE.md）
├── .github/workflows/checks.yml  # CI：push/PR 时跑 L1+L2 校验
├── MANIFEST.sha256           # 发布物内容哈希清单
├── requirements.txt
├── electrochemistry_glossary.json
├── README.md  LICENSE  LICENSE-CONTENT.md  NOTICE.md
```

> 构建产物统一写入 `build/`（被 `.gitignore` 忽略）。`translated_zh/` 是审校唯一真源，
> 任何修改都应回写到这里再重编，而不是改 PDF。

---

## 2. 环境

| 依赖 | 版本（本项目实测） | 用途 |
| :--- | :--- | :--- |
| Python | 3.12 | 全部脚本 |
| `pymupdf` | 1.28.2 | 读取原书 PDF、裁剪插图、统计页数 |
| `typst` (Python 绑定) | 0.15.0 | `.typ` → 出版级 PDF |
| `translators` / `deep-translator` | 6.0.4 / 1.11.4 | 初译阶段的机翻引擎（仅重跑初译时需要） |
| 字体 | Times New Roman、SimSun、SimHei、Cambria Math | 中英混排 |

```powershell
python -m pip install pymupdf==1.28.2 typst==0.15.0 translators==6.0.4 deep-translator==1.11.4 requests
```

---

## 3. 快速开始（只重编，不重译）

```powershell
# 单章
python scripts/build_pdf.py --chapter ch13

# 全部 27 个分章
python scripts/build_pdf.py --chapters

# 全书（默认，输出 build/book_zh_reviewed.pdf，仅一个总目录）
python scripts/build_pdf.py

# 自动化校验（清单哈希 + Markdown 静态检查 + 单章编译）
python verification/run_checks.py
```

输出：

- `build/<ch>_zh.pdf`：分章 PDF（含本章封面与本章目录）；
- `build/book_zh_reviewed.pdf`：全书合订本（页眉三栏：「Electrochemical Systems (Fourth Edition) ｜ 译：锂电之路 ｜ 电化学系统（第四版·中文学术精译版）」）。

## 4. 完整流水线（从原书 PDF 重跑）

初译链路使用 `book/Electrochemical Systems (John Newman, Nitash P. Balsara).pdf`，
亦可将其复制到仓库根目录（脚本中的 `PDF_PATH` 即此文件名）。全书成品见
`book/book_zh_reviewed.pdf`（560 页）。

```powershell
# 全书：提取 → 翻译 → 分章 PDF → 合并
python scripts/run_all_chapters.py all

# 指定章重跑
python scripts/run_all_chapters.py rebuild_ch4

# 术语表更新后清洗 + 增量重译 + 重编
python scripts/run_all_chapters.py polish_all

# 仅合并现有译文并重编全书
python scripts/run_all_chapters.py merge
```

各阶段细节（公式聚类、行内公式掩码、Typst 转换规则与常见坑）见 **[docs/WORKFLOW.md](docs/WORKFLOW.md)**。

---

## 5. 审校工作流

初译完成后，本项目经历了 60 余轮「审稿人指出问题 → 定位 → 修复 → 重编 → 核对」循环。
流程、缺陷分类与处置表、常用工具命令见 **[docs/REVIEW_WORKFLOW.md](docs/REVIEW_WORKFLOW.md)**；
逐轮改动记录见 **[docs/CHANGELOG.md](docs/CHANGELOG.md)**。

要点：

1. 用 `scripts/show_eq.py` / `list_eqs.py` / `findblk.py` 精确定位到 md 文本块；
2. 一次性整块替换（脚本先打印命中数），避免宽松正则误伤；
3. 单章编译 → 按标签裁剪页面图像目视核对 → 全书重编；
4. 记录到 `reports/` 与 CHANGELOG。

---

## 6. 校验

`verification/checks.py` 提供三类检查：

| 检查 | 内容 | 通过标准 |
| :--- | :--- | :--- |
| manifest | 对照 `MANIFEST.sha256` 校验所有发布文件 | 无缺失、无改动 |
| markdown | `$$`/`$` 配对、重复式号、图片引用、已知排版残留（嵌套 `\text`、`\qquad`、`\cdots`、`\left ` 空格、矩阵入 aligned 等） | 无 FAIL 项 |
| build | 用发布脚本编译 `ch13` 并检查 PDF | 编译成功且页数 > 0 |

最近一次结果见 [verification/results/latest.md](verification/results/latest.md)，
方法与人工抽检记录见 **[docs/VERIFICATION.md](docs/VERIFICATION.md)**。

---

## 7. 数据来源、版权与许可

- **原著**：John Newman & Nitash P. Balsara, *Electrochemical Systems*, 4th ed., Wiley.
  原著文字、公式与插图版权归原作者与 Wiley 所有。`book/` 中的原书 PDF 与成品 PDF
仅用于本地复现与研究，**公开分发前请删除或自行取得授权**。
- **代码**（`scripts/`、`verification/`）：MIT，见 [LICENSE](LICENSE)。
- **译文与整理内容**（`translated_zh/`、`extracted_en/`、`docs/`、`reports/`）：
  CC BY-NC-SA 4.0，见 [LICENSE-CONTENT.md](LICENSE-CONTENT.md)；仅限非商业研究与教学使用。
- **插图**（`images/`）：由原书页面裁切而来，随译文一并仅作研究/教学用途；
  若需再分发或商业使用，请自行取得 Wiley 授权。详见 [NOTICE.md](NOTICE.md)。

## 8. 已知限制

- 译文由机器翻译起步、经逐轮人工/工具校订，仍可能存在个别语义偏差；公式与图表已逐式核对。
- `translated_zh/*.md` 中的公式依赖 `scripts/build_pdf.py` 的后处理才能正确排版
  （如 `\vmat`、`\vdet`、`@@CODE@@` 代码块、`\dollar` 占位符），直接喂给通用 Markdown 渲染器不会得到相同效果。
- 分章 PDF 页数会随排版补丁变化，CHANGELOG 中的页数仅代表当轮状态。
