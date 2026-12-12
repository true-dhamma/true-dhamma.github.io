# Reader 交接套件

> **当前轮次：Reader-E（2026-12-12 搭好框架，等专家意见）。** 先读 `PROJECT-PLAN-E.md`、`workflow-e.md`。Reader-D 已结束，D 的文件（`*-d*`、`chatlog-D.md`、`pending-items.md`）为档案。

本目录是《佛法》（Buddhadhamma）中文**读者润色**的规范、词表、工具与轮次档案。执行者按中文母语读者的视角审校正文：把它当作一部本土的中文上座部佛法书，而不是英－中对照翻译。

全书批次**严格串行**。不要按早期「并行 Reader Agent」的说法同时改不同章。

## 先读什么

1. `reader-workflow.md`（最高指示、润校、质检三标准、流程、检测口令、交付约定）——**先读第〇节**
2. `reader-style-guide.md`（行文规则）
3. `glossary-final.csv`（**唯一词表**）
4. `pending-items.md`、`PROJECT-PLAN.md`（本批范围与进度）
5. `revision-guide.md` 中仍有效的体例（标题冻结、专名、历史已决）；不要把它当作另一套质检

开工提示见 `KICKOFF-PROMPT.md`。不要另写一套与上述文件打架的总规范。

## 文档分工（t20u）

| 文件 | 职责 |
|---|---|
| `reader-workflow.md` | 原则、质检、流程、检测与交付的完整出处 |
| `reader-style-guide.md` | 行文细则（R12–RT19 等） |
| `revision-guide.md` | 全书体例与已决事项档案；第三节已改为指向唯一词表；1.7 为 t40u 全书标点、出处、注释体例（现行） |
| `glossary-final.csv` | 唯一词表。不要再另建 `glossary-*.csv` |
| `PROJECT-PLAN.md` | 21 批计划与完成状态；质检只指引 workflow |
| `pending-items.md` | 待决编号（P- 永不复用） |
| `reader-notes.md` | 轮次记忆，不是规范权威 |
| `delivery-policy-current.md` | 当前有效交付约定（t17u） |
| `manual-review-standing-rules.md` | 更早的人工校对约定；开篇已标明哪些废止 |

词表只维护术语、译名和边界，不写长篇句式规则。某条既改译名又改句子：词表写译名，style-guide 写如何入句。

## 只改文字，不改图

- 读者轮次只改 Markdown 正文，以及本套件的规范／词表。
- 不要修改配图、图表、SVG 或图片脚本。发现配图问题，记录图号与建议，交回主 Agent。
- 套件与面向用户的交付包都不含图片，也不含绘圆工具。

## 套件内容

- 上述主文档
- `tools/`：文字与 Markdown 校验（kramdown、frozen_check、标点门禁、列表句式、文言扫描、DOM 骨架、latin-allow、模糊定位等）。不含绘圆或 SVG 工具。
- `sources/`：部分英、泰拆段，供法义对勘，不是全书源稿。
- `rounds/`：各轮改动清单与审阅 HTML 档案。

书稿正本在 `_buddhadhamma/*.md`（43 个章节）。`_config.yml` 已将本目录列入 `exclude:`，不作为书籍章节发布。

## 工作原则（摘要）

完整条文在 `reader-workflow.md` 第〇节。摘要：

- 先润色、后校对。质检顺序：中文对不对、顺不顺 → TH／EN 法义 → 南传与巴利三藏法义。
- 逐段逐句读，先段后篇；用最高能力模型，不用 Fast／Flash。
- 以本书体例为先；法义准确，不要求与英文词句一一对应。
- RT16-2：可换成中文法义的英文解释词只登记待决，不自行改书。不补译（RB01-1）。
- 现行结构计数（frozen_check，书稿终稿 7b628af）：脚注 2120／2120，AIPali 3300，内部链接 4325，硬换行 1540，列表项 2485。早期文档里的内链 4240、硬换行 4131、列表 695 等数字已废止。标题、URL、ID、图片、DOM 骨架不变。拉丁词改动须登记 `tools/latin-allow.json`。
- 本地提交：`git -c user.name=bd -c user.email=bd@local`（或仓库已设的同一身份），不改全局配置，不 push。
- 面向用户的 zip 按 t17u：`_buddhadhamma/*.md`（43）+ `_buddhadhamma/reader-kit/...`，外加本轮暗色完整语境差异 HTML 与 SHA256SUMS。

## 进度（摘要）

B00–B11 以及 t15u／t16u／t19u 已完成（B11 交付见 `PROJECT-PLAN.md` 第十九节）。t40u 起做 reader 子批次 S1–S6（`PROJECT-PLAN.md` 第二十节）；S1 规范整合已完成，书稿未改，全书新体例在 `revision-guide.md` 1.7。**S1–S6 完成之前不开 B12。** t42u：P-016 已决（括号内纯巴利／拉丁词并列：2 个等价异名用「或」，其余用顿号，不用「和」「/」「，」「；」，见 `revision-guide.md` 1.7 T40-14）；步与步之间的暂停机制改为：有开放待决则输出完整包并停下，无则输出完整包自动继续（`reader-workflow.md` 第九节）。当前无开放待决。详见 `PROJECT-PLAN.md`、`pending-items.md`。
