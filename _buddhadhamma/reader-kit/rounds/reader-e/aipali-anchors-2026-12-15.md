# AIPali 标题改动后更新链接锚点（2026-12-15）

User 2026-12-15 要求：AIPali 2026-12-14/15 改了 62 个标题（词表统一 60 个，Thag 2.29、3.1 错字「婆罗堕阇婆阇」改「婆罗堕阇」），锚点随之改变。按 td-dev `projects/aipali/reports/heading_changes.tsv`（页面网址＋原锚点，锚点解码后比对）把书稿里指向旧锚点的 AIPali 链接换成新锚点。只改链接锚点，链接文字和正文经名照旧（仍用 bdcn 自己的译法）。

范围：`_buddhadhamma/*.md`、`_data/`（`_data/` 里没有 AIPali 链接）。`reader-kit/rounds/` 下的历史材料不动。

## 改动（共 6 处，写法与原链接一致，均为汉字原文）

| 文件 | 行 | 原锚点 → 新锚点 |
|---|---|---|
| authors-postscript.md | 154 | thag-31-安迦尼迦婆罗堕阇婆阇长老偈-aṅgaṇikabhāradvājattheragāthā → thag-31-安迦尼迦婆罗堕阇长老偈-aṅgaṇikabhāradvājattheragāthā |
| awakened-beings.md | 994 | thag-161-阿提木得长老偈-adhimuttattheragāthā → thag-161-阿地目多长老偈-adhimuttattheragāthā |
| awakened-beings.md | 2499 | 3-ud-33-亚输迦-yasojasutta → 3-ud-33-耶输阇-yasojasutta |
| dependent-origination.md | 2521 | thag-161-阿提木得长老偈-adhimuttattheragāthā → thag-161-阿地目多长老偈-adhimuttattheragāthā |
| happiness.md | 2691 | 6-an-660-尊者象舍利子经-hatthisāriputtasutta → 6-an-660-尊者象舍利弗经-hatthisāriputtasutta |
| three-characteristics.md | 1525 | thag-613-悉利曼德长老偈-sirimaṇḍattheragāthā → thag-613-尸利曼陀长老偈-sirimaṇḍattheragāthā |

## 解冻与再冻结

- 链接目标属冻结项。User 批准这 6 处解冻：`tools/frozen-allow-e.json` 逐条登记 kind=url_change（file、line、before、after 全文），`frozen_check.py` 新增 url_change 核对（只放行登记过的一对一替换，其他链接变动仍报错）。改完即恢复冻结。
- 核对：frozen_check（基线 reader-d-final）violations []；kramdown warning 0、脚注 2120。
- 锚点存在性：用 `node projects/aipali/tools/anchors.mjs aipali.github.io/src/content/docs` 列出全部锚点（11756 个，637 个页面），书稿 3300 个 AIPali 链接里带锚点的全部能找到；唯一「无标题页面」是缩略语表指向的 AIPali 首页（index.mdx，存在，不带锚点）。
