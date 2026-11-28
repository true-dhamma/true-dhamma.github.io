# 当前交付约定（t17u；t20u 清理）

面向用户的现行约定只有下面这一套。此前 t118u「zip 只含 43 个 MD、包内不放指南／词表／HTML」以及曾使用的顶层 `book/` + `reader-kit/` 布局，均已废止，不要再执行。

## 每批向用户交付什么

1. `buddhadhamma-latest-complete-md.zip`（见下节布局）
2. 本轮暗色、完整语境的差异审阅 HTML。本批范围的正文全文列出：有改动的段落左右对照、默认展开；未改动的段落用默认不展开的 `<details>` 折叠，点开可见（t26u）。用户 prompt 同样放在默认收起的 `<details>` 中。其余必备内容见 `reader-workflow.md` 第五节。
3. 包外的 `SHA256SUMS`

指南、唯一词表、行文规范和轮次档案在 `_buddhadhamma/reader-kit/` 内部维护，并打进上述 zip 的 `reader-kit/` 目录；不要另交一份「累计包」，也不要交图片。用户择机手工提交，不推断已经上传。

应用遍和每一次 N 校之后只发统计消息；全部 N 次结束之前，不向用户发 zip 和完整审阅 HTML。详见 `reader-workflow.md`。

## zip 布局（t17u，从 B07 起，当前唯一有效）

路径必须保持仓库相对布局：

- `_buddhadhamma/*.md`（恰好 43 个书稿 MD）
- `_buddhadhamma/reader-kit/...`

打包方式：`git archive <最终提交> _buddhadhamma`，然后去掉 `_buddhadhamma/` 顶层的非 MD 文件、图片和 `__pycache__`。不要使用顶层 `book/` + `reader-kit/`（B05、B06 误用，已由用户重打）。

`nav.md` 属于既有 43 个 MD，必须保留。

## 文字与图像

后续暂不改任何图片，除非新的明确授权。Reader 只改文字；发现配图问题只记录并交回主 Agent。交接套件与交付包都不含图片，也不含绘圆或 SVG 工具。

## 历史说明（不是当前约定）

t118u（2026-11-25）曾要求「后面每次发完整的书籍 MD 包就可以了」，并写明包内不放指南、词表、审校账本和 HTML。后来面向用户增加了本轮审阅 HTML；B07 起 zip 必须带上 `reader-kit`。以上历史通知保留在各轮 rounds 档案中备查，本文件不再把它们写成「当前」。
