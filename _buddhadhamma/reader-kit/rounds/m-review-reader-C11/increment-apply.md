# C11 应用遍增量清单

- 范围：前置与各部篇首 15 个文件（约 17.0k 汉字）。标题冻结。三篇前言保留各自口吻。不改 C04 已处理文件。
- 改动：**18 处**（17 行：正文 18 处，脚注 0 处）
- 分类：二次翻译腔 10，用词 5，不顺 3
- 分文件：`introduction.md` 7，`foreword-by-translator.md` 5，`foreword-by-khun-yongyuth.md` 3，`anumodana.md` 2，`foreword-by-ajahn-jayasaro.md` 1
- 开放待决：无
- 新增规范：无
- 标题未改（冻结）。配图未改。

## 分类计数

| 类别 | 处数 |
| --- | ---: |
| 二次翻译腔 | 10 |
| 用词 | 5 |
| 不顺 | 3 |
| **合计** | **18** |

本批对应 B01，属 C10–C21。不再以「应用遍 200 处」为指标，也不为凑数而改两可之句。已逐篇逐句品读全部 15 个文件。

## 改动较少的原因（非凑数）

- 本批约 17.0k 汉字，且 B01 原文已较整。
- `abbreviations.md` 几乎全是缩写表与经号体例说明，专名、编号、表头均不宜改写，本遍 0 处。
- 各部篇首（`middle-teaching.md`、`nature-of-human-life.md`、`attributes-of-life.md`、`process-of-life.md`、`goal-of-life.md`、`a-noble-life.md`、`middle-way.md`、`a-worthy-life.md`、`path-factors.md`）多为扉页题词、偈颂或经文引录，标题冻结，本遍 0 处。
- 三篇前言各有口吻：阿姜查雅萨罗的评议与赞叹、罗宾·摩尔的叙事、中文译者的礼敬文言、永育主席的正式礼敬，只改不伤口吻的翻译腔（「对于／通过／加以／进行」）及非术语「人类／人类生命」；「非常出色」「我感到非常高兴」等口吻用语不改。
- `anumodana.md` 保留正式随喜口吻；习语「人类文明」、书名中的「佛教」、自然用法的「依赖」不改。
- `introduction.md` 中作为身份／历史／传统名的「佛教／佛教徒／佛教经典」、与「天人」对举处以外的术语，以及「心智能力」习语，均保留。

全篇已逐句读完。确信应改的均已写入。未为凑数而改通顺或两可之句。

## 校验

- `check-kramdown.rb`：warnings 0；脚注 2120／2120。
- `frozen_check.py` 对照 `ab80e8b`：violations 空；latin-allow 未增。
- `dom_skeleton.rb`：15 个范围文件均与基线相同。
- `wenyan_scan.py`：0 处。
- `check_list_patterns.py`：与基线相同（范围文件无新问题）。
- `check_punctuation.py`：方引号 0；标点 delta=0。
- 正文与脚注对齐：introduction 19／19／19，foreword-by-translator 1／1／1，其余 0；顺序一致。
- 其他章节无改动（C04 文件未改）。标题未改。
