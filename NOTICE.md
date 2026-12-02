# NOTICE — 第三方版权与使用限制

## 原著

- **书名**：*Electrochemical Systems*, 4th edition
- **作者**：John Newman, Nitash P. Balsara
- **出版者**：John Wiley & Sons
- **版权**：© John Wiley & Sons, Inc. 原著文字、公式、图、表版权归原作者与出版者所有。

为便于本地复现，`book/` 目录附带了原著 PDF（`Electrochemical Systems (John Newman, Nitash P. Balsara).pdf`）与编译成品（`book_zh_reviewed.pdf`）。
**这两个文件仍受原著版权约束，不得公开再分发或用于商业用途**；若将本仓库公开，
请先删除 `book/` 或取得版权方授权。

## 插图

`images/` 下的 PNG 由原著页面按图号裁切、重采样得到（用于中译本排版）。其版权随原著，
仅限个人研究、教学与非商业使用；公开再分发或商业使用请向 Wiley 取得许可。
每个图题（Figure caption）保留英文原文，出处与授权说明随题注一并保留。

## 译文

`translated_zh/`、`extracted_en/`、`docs/`、`reports/`、`samples/` 采用 CC BY-NC-SA 4.0
（见 `LICENSE-CONTENT.md`）。

## 代码

`scripts/`、`verification/` 采用 MIT 许可（见 `LICENSE`）。

## 依赖

- PyMuPDF — AGPL-3.0（注意：以库形式调用；如需闭源分发请评估其许可）
- typst (Python binding) — Apache-2.0
- translators / deep-translator — MIT（其调用的在线翻译服务另有服务条款）
- Python 标准库 — PSF License

本仓库代码仅为研究用途；使用者需自行遵守上述依赖与在线服务的许可条款。
