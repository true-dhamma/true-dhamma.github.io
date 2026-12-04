# Reader-Cxx 项目计划（C 批次；t129u／t130u）

状态：**C21 已交付**。C 系列（C00–C21）全部完成，不开后续批次。

本文件是 Reader-Cxx 的独立计划，**不覆盖、不修改** `PROJECT-PLAN.md`（B／S 计划及其完成状态照旧）。C 批次的流程、规范、检测口令、交付约定一律按 `reader-workflow.md`（第〇节、第四节等）、`reader-style-guide.md`、`revision-guide.md`（含 1.7 T40-1～T40-14）、`glossary-final.csv`（唯一词表）、`delivery-policy-current.md`、`pending-items.md`；本文件只写 C 的范围、顺序、状态，以及 C 专用规则的摘要和指针。C 专用规则全文见 workflow 第十四节、style-guide「m-review-reader-C 规则」。

## 一、来源

- 用户 t129u：在不覆盖 PROJECT-PLAN 及未完成 B 批次的基础上，新建 C 的 reader 批次，由主线独立完成。C00–C04 对应 B17–B21，C05–C09 对应 B12–B16，C10–C21 对应 B00–B11。过程档案放在 `rounds/m-review-reader-Cxx/`。
- 用户 t130u：认可对齐文档（`/workspace/bd-audit/batches/m-review-reader-C-alignment/reader-C-alignment-understanding.html`），授权开始 C；并作五点修正（见第四节）。

## 二、B 与 C 的关系（t130u）

- B 与 C **独立且串行**。在 C 全部做完之前，用户不会让 B 继续；C 期间 B17–B21 不开，不存在两条线同改一章的情况。
- C 不改写 `PROJECT-PLAN.md` 的进度，也不把 C 的状态写进 B／S 各节。
- C 的分支从当时最新集成提交拉出：C00 从 `reader-main`（`002b4e5`）；其后各批从上一批的最终提交拉出（串行）。只在本地提交，不推送。

## 三、批次表（行号按 002b4e5 书稿重核；汉字数为该范围汉字计数）

| C 批次 | 对应 B | 范围 | 汉字 | 状态 |
|---|---|---|---|---|
| C00 | B17 | `path-factors-of-virtuous-conduct.md`（第十七章，全 2384 行） | 55.5k | 已交付 |
| C01 | B18 | `path-factors-of-concentration.md` 第 1–897 行（第 898 行为 `## 禅定的最高果报与超越禅定的修行成就`） | 26.1k | 已交付 |
| C02 | B19 | `path-factors-of-concentration.md` 第 898–2198 行及脚注〔72〕–〔181〕（L2412–2740） | 39.6k | 已交付 |
| C03 | B20 | `four-noble-truths.md`（第十九章）＋ `appendix-citta-vinnana-mano.md` | 24.4k | 已交付 |
| C04 | B21 | 后置：`authors-postscript`、`bibliography`、`p-a-payutto`、`president-of-the-buddhadhamma-foundation`、`copyright`；另核 `index`、`nav`、`titlepage` | 14.2k | 已交付 |
| C05 | B12 | `happiness.md` 第 1–1394 行（第 1395 行为 `## 乐与戒行`） | 41.1k | 已交付 |
| C06 | B13 | `happiness.md` 第 1395 行起至文末（2731 行） | 42.8k | 已交付 |
| C07 | B14 | `introduction-to-the-middle-way.md`（第十二章）＋ `virtuous-friendship.md`（第十三章） | 42.4k | 已交付 |
| C08 | B15 | `faith-and-confidence.md`（第十四章）＋ `path-factors-of-wisdom.md`（第十六章） | 34.1k | 已交付 |
| C09 | B16 | `wise-reflection.md`（第十五章） | 55.2k | 已交付 |
| C10 | B00 | `three-characteristics.md`（第三章） | 51.7k | 已交付 |
| C11 | B01 | 前置与各部篇首：`anumodana`、`abbreviations`、三篇前言、`introduction`、`middle-teaching`、`nature-of-human-life`、`attributes-of-life`、`process-of-life`、`goal-of-life`、`a-noble-life`、`middle-way`、`a-worthy-life`、`path-factors` | 17.0k | 已交付 |
| C12 | B02 | `five-aggregates.md`（第一章）＋ `six-sense-spheres.md`（第二章） | 35.9k | 已交付 |
| C13 | B03 | `dependent-origination.md`（第四章） | 54.5k | 已交付 |
| C14 | B04 | `law-of-kamma.md` 第 1–1016 行（第 1017 行为 `## 与业相关的其他事项`） | 36.2k | 已交付 |
| C15 | B05 | `law-of-kamma.md` 第 1017 行起至文末（2370 行） | 32.2k | 已交付 |
| C16 | B06 | `nibbana-supreme-peace.md`（第六章） | 37.6k | 已交付 |
| C17 | B07 | `awakened-beings.md` 第 1–1145 行（第 1146 行为 `## 阿罗汉的种类`） | 34.2k | 已交付 |
| C18 | B08 | `awakened-beings.md` 第 1146 行起至文末（3184 行） | 34.6k | 已交付 |
| C19 | B09 | `calm-and-insight.md`（第八章） | 32.1k | 已交付 |
| C20 | B10 | `the-supernatural-and-the-divine.md`（第九章） | 20.8k | 已交付 |
| C21 | B11 | `the-buddhist-teachings-on-desire.md`（第十章） | 33.6k | 已交付 |

各批的主要风险项沿用 `PROJECT-PLAN.md` 第三节同号 B 批一栏（如 C00＝B17：「佛教」约 157 处，R13-1 的主战场；第 446、468 行括注格式；「社区」）。拆分章各部分负责自己正文所引用的脚注。行号若因前批改动而变（同一文件拆两批时），开批时再核一次并写入本表。

## 四、C 专用规则（t130u；全文见 workflow 第十四节、style-guide「m-review-reader-C 规则」）

1. **发现力（流程／质检）**：以 B10、B11 的发现力为基线，并须进一步提高。B12–B16 是发现力的失败案例（如「人类」这样明显的翻译腔，以及大量翻译腔、不顺的句子没被发现）。C00–C09（对应 B12–B21）每批应用遍改动少于 200 处时必须警惕，停下自查：是否只在对照规则，而没有真正以中文母语读者身份逐句品读；自查后补读一遍，并在增量清单中写明自查结论。不是凑数。
2. **「即」「之」不算文言**（行文）：不要为避开它们而改写；`wenyan_scan.py` 若提示这两个字，不算问题。
3. **上网（流程）**：上网限制只针对其他 agent。C 主线可以上网（如查 VRI 巴利原文、中文佛学用语共识），但以本地 TH／EN 资料为主要依据；所查网址与段落记入本轮档案。
4. **交付格式（交付）**：以 `rounds/m-review-reader-B11-t25u/` 的 `m-review-reader-B11-t25u-review.html` 与 `build_html.py` 为准，每个改动段落下另加四视角说明（th_pali、en、norms、cn_reader）；同段各遍按 t45u 左右对照。
5. **续做（节奏）**：交付后若无新开的开放待决，自动续做下一批；有开放待决就停；用户说停就停。（本主线的派遣方另有要求时，从其要求，例如「汇报后再决定是否续做」。）
6. **经文引文括注（行文，t129u）**：blockquote 经文引文里六角括号是否规范不是 C 的重点，重点在文字本身。EN 用圆括号的地方，中文也用圆括号；不把属于经文意思本身的括注改成〔〕。
7. **配图（t129u）**：不改任何配图；图文不一致只记录（图号、位置、建议），不改。

8. **四视角放宽（t131u）**：四视角中第一（TH／Pali）、第二（EN）视角按实际需要对照，不必对照时如实写「无需对照」（如纯中文语序或标点调整）；第三（完整 reader＋全书规范）、第四（中文母语读者）视角依然从严。法义有疑或改动触及意思时，仍须对照 TH／EN。目的是把精力放在发现力和规范力上。全文见 workflow 第〇节「四视角」。

## 五、顺序

C00 → C01 → … → C21，严格串行。

## 六、各批状态

### C00（B17 范围；第十七章）

- 分支 `m-review-reader-C00`，起点 `002b4e5`。**已交付**。用户 t133u 全部按推荐，已写入 P-027（出离智慧）、P-028（六和敬法）。全部本地提交，未推送。
- 提交：开工 `06a0baa`（t130u）、`3af87f1`（t131u）→ 应用遍 `9d444fc`（881 处：二次翻译腔 563、不顺 155、概念统一 57、标点 45、用词 35、体例 21、过于文言 5；751 行）→ N1 `e06b430`（34 处／32 行：用词 13、标点 10、概念统一 8、二次翻译腔 2、不顺 1）→ N2 `2389036`（3 处：不顺 2、用词 1）→ N3 0 处（记录 `197265b`）。书稿终稿（润校）`2389036`。交付提交 `9b848f1`／`390d452`。t133u 写入提交见本条之后的提交。
- 交付：`/workspace/buddhadhamma-deliveries/m-review-reader-C00/`（zip、审阅 HTML、SHA256SUMS）；HTML 副本在 `rounds/m-review-reader-C00/m-review-reader-C00-review.html`。t133u 写入在交付之后，不重做 C00 润校与交付包。
- 待决：P-027、P-028 已按推荐 B 写入（t133u）。当前无开放待决。

### C01（B18 范围；第十八章前半）

- 分支 `m-review-reader-C01`，从 t133u 写入提交 `85b53b9` 拉出。**已交付**。范围：`path-factors-of-concentration.md` 第 1–897 行（第 898 行起为 C02，未改）；脚注仅〔1〕–〔71〕（L2199–2411）。应用遍 `cd78363`：306 处（二次翻译腔 165，不顺 115，标点 13，用词 10，概念统一 3）。N1 `18d0620`：14 处（不顺 9、用词 4、标点 1）。N2 `901b414`：3 处（不顺 2、用词 1）。N3 `54ad41a`：0 处，N 校结束。书稿终稿 `901b414`。开放待决：无。新增规范：无。校验：kramdown 2120/2120，frozen 基线 `85b53b9` 无违规，DOM 同基线，「」=0。全部本地提交，未推送。交付见 `/workspace/buddhadhamma-deliveries/m-review-reader-C01/`。C02 未开。

### C02（B19 范围；第十八章后半）

- 分支 `m-review-reader-C02`，从 C01 交付提交 `00f5245` 拉出。**已交付**。范围：`path-factors-of-concentration.md` 第 898–2198 行（第 898 行为 `## 禅定的最高果报与超越禅定的修行成就`）；脚注仅本段正文所引〔72〕–〔181〕（L2412–2740）。行号已按 `00f5245` 重核。第 1–897 行及脚注〔1〕–〔71〕（L2199–2411）属 C01，未改。C03 未开。
- 提交：开工 `81181a6` → 应用遍 `2ca57c3`（306 处／292 行：二次翻译腔 180、不顺 114、用词 10、标点 2；其中脚注 12 处／12 行）→ N1 `220746a`（5 处：不顺 4、二次翻译腔 1）→ N2 `239e335`（1 处：不顺；书稿终稿）→ N3 `e65dfa7`（0 处，N 校结束）。套件同步提交见交付记录。
- 检测（对照基线 `00f5245`）：kramdown 0 警告、脚注 2120／2120；frozen_check 0 违规（`--allow tools/latin-allow.json`，本批无新增 latin-allow）；DOM 无差异；「」=0；list_patterns 本文件仅 L115 MIX（C01 例外，未改）；L1853 HEAD 已处理。本章引用／定义／回链 181／181／181。分号 7239→7258（+19，只记录）。
- 开放待决：无。新规范：无。
- 交付：`/workspace/buddhadhamma-deliveries/m-review-reader-C02/`（zip、暗色审阅 HTML、SHA256SUMS）；HTML 副本亦在本 rounds 目录。

### C03（B20 范围；第十九章＋心、识、意附录）

- 分支 `m-review-reader-C03`，从 C02 交付提交 `c1b7feb` 拉出。**已交付**。范围：`four-noble-truths.md` 全文（969 行）及 `appendix-citta-vinnana-mano.md` 全文（111 行）。行号已按 `c1b7feb` 重核。不重做 C00–C02。C04 未开。
- 开工 `2ce4220`。应用遍 `53e1ca4`：189 处（不顺 102、用词 47、二次翻译腔 40；184 行）。少于 200 处之自查：文章本身已有较大平滑面，不是发现力不够，未凑数。N1 `a20b398`：5 处。N2 `cf5015b`：3 处（书稿终稿）。N3 `e478ea8`：0 处，N 校结束（N=3）。
- L110 括注保留「（巴利；中文）」体例，叠用「即」改为「也就是」。L649「社区」改为「社群」，与同章 L841 统一。开放待决：无。新规范：无。
- 交付：`/workspace/buddhadhamma-deliveries/m-review-reader-C03/`（zip + 暗色审阅 HTML + SHA256SUMS）。HTML 副本在本 rounds 目录。

### C04（B21 范围；后置与另核页）

- 分支 `m-review-reader-C04`，从 C03 交付提交 `edf7b75` 拉出。**已交付**。范围：`authors-postscript.md`、`bibliography.md`、`p-a-payutto.md`、`president-of-the-buddhadhamma-foundation.md`、`copyright.md`；另核 `index.md`、`nav.md`、`titlepage.md`。行号已按 `edf7b75` 重核（合计约 14.2k 汉字）。不重做 C00–C03。C05 未开。保留作者后记口吻；版权页不改实质内容；书目拉丁未改。标题冻结。
- 开工 `eb952a2`。应用遍 `b705f2d`：54 处（不顺 30、二次翻译腔 12、用词 12；53 行：后记 42、书目 4、巴育陀 4、主席 2、扉页 1、版权 1）。少于 200 处之自查：文章本身可改空间有限（拉丁书目、履历／奖项／开示标题、冻结标题、版权实质、目录章名），不是发现力不够，未凑数。N1 `7e34152`：4 处（不顺 4）。N2 `d6fa262`：1 处（不顺 1；书稿终稿）。N3 `884adbc`：0 处，N 校结束（N=3）。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `edf7b75` 无违规，latin-allow 0，八篇 DOM 同基线，「」=0。
- 交付：`/workspace/buddhadhamma-deliveries/m-review-reader-C04/`（zip + 暗色审阅 HTML + SHA256SUMS）。HTML 副本在本 rounds 目录。zip 保持仓库相对布局（`_buddhadhamma/*.md` 恰好 43 个 + `_buddhadhamma/reader-kit/...`），不以 43 个 MD 平铺根目录。

### C05（B12 范围；`happiness.md` 第 1–1394 行及对应脚注）

- 分支 `m-review-reader-C05`，从 C04 交付提交 `0d60b0b` 拉出。**已交付**。范围：`happiness.md` 第 1–1394 行（第 1395 行为 `## 乐与戒行`，属 C06，未改）；对应脚注〔1〕–〔73〕（L2431–2648）。行号已按 `0d60b0b` 重核（正文约 41.1k 汉字）。不重做 C00–C04。C06 未开。标题冻结。
- 开工 `75bd113`。应用遍 `19beadc`：213 处（二次翻译腔 127、用词 59、不顺 19、概念统一 8；179 行：正文 175，脚注 4）。高于 200 处警戒线，未凑数。本批对应 B12（当时应用遍仅 32 处）。N1 `6859abd`：5 处（不顺 5；书稿终稿）。N2 `ed5aec0`：0 处，N 校结束（N=2）。落实 P-027（出离智慧）、P-028（六和敬法）。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `0d60b0b` 无违规，latin-allow 0，DOM 同基线，「」=0，C06 区域无改动。
- 交付：`/workspace/buddhadhamma-deliveries/m-review-reader-C05/`（zip + 暗色审阅 HTML + SHA256SUMS）。HTML 副本在本 rounds 目录。zip 保持仓库相对布局（`_buddhadhamma/*.md` 恰好 43 个 + `_buddhadhamma/reader-kit/...`）。

### C06（B13 范围；`happiness.md` 第 1395 行起及脚注〔74〕以降）

- 分支 `m-review-reader-C06`，从 C05 交付提交 `f376038` 拉出。**已交付**。范围：`happiness.md` 第 1395 行起至文末（第 1395 行为 `## 乐与戒行`）；脚注〔74〕–〔101〕（L2650–2732）。C05 已润的第 1–1394 行及脚注〔1〕–〔73〕（L2431–2648）未改。行号已按 `f376038` 重核（约 42.8k 汉字）。不重做 C00–C05。C07 未开。标题冻结。
- 开工 `4654d02`。应用遍 `bf97ec2`：200 处（二次翻译腔 140、用词 35、不顺 19、概念统一 6；166 行：正文 162，脚注 4）。达到 200 处警戒线，未凑数。本批对应 B13（当时应用遍仅 24 处）。N1 `a6dba7f`：14 处（不顺 9、二次翻译腔 3、用词 2）。N2 `577013d`：1 处（不顺 1；书稿终稿）。N3 `37e9602`：0 处，N 校结束（N=3）。落实 P-027（L1632 出离智慧）、P-028（L1980、L1995、L2005、L2018 六和敬法）。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `f376038` 无违规，latin-allow 0，DOM 同基线，「」=0，C05 区域无改动，标点 delta=1（L1608 全角分号，只记录）。
- 交付：`/workspace/buddhadhamma-deliveries/m-review-reader-C06/`（zip + 暗色审阅 HTML + SHA256SUMS）。HTML 副本在本 rounds 目录。zip 保持仓库相对布局（`_buddhadhamma/*.md` 恰好 43 个 + `_buddhadhamma/reader-kit/...`）。

### C07（B14 范围；`introduction-to-the-middle-way.md` 与 `virtuous-friendship.md` 全篇）

- 分支 `m-review-reader-C07`，从 C06 交付提交 `82352e9` 拉出。**已交付**。范围：`introduction-to-the-middle-way.md`（第十二章：中道导论）全文；`virtuous-friendship.md`（第十三章：善友）全文。行号已按 `82352e9` 重核（约 42.4k 汉字：IM 25619，VF 16745）。不重做 C00–C06。C08 未开。标题冻结。
- 开工 `86067a0`。应用遍 `4009858`：193 处（二次翻译腔 120、用词 65、不顺 5、概念统一 3；165 行：正文 155，脚注 10；IM 108 处，VF 85 处）。低于 200 处警戒线，已自查：两章逐句读完，确信应改的均已写入，未为凑数而改通顺或两可之句。本批对应 B14（当时应用遍仅 40 处）。N1 `d46e629`：7 处（不顺 7；书稿终稿）。N2 `021f355`：0 处，N 校结束（N=2）。落实 T40-5（称为）、R13-1 三处「佛教教义」→「佛法教义」。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `82352e9` 无违规，latin-allow 0，DOM 两章同基线，「」=0，其他章节无改动。
- 交付：`/workspace/buddhadhamma-deliveries/m-review-reader-C07/`（zip + 暗色审阅 HTML + SHA256SUMS）。HTML 副本在本 rounds 目录。zip 保持仓库相对布局（`_buddhadhamma/*.md` 恰好 43 个 + `_buddhadhamma/reader-kit/...`）。

### C08（B15 范围；`faith-and-confidence.md` 与 `path-factors-of-wisdom.md` 全篇）

- 分支 `m-review-reader-C08`，从 C07 交付提交 `9255739` 拉出。**已交付**。范围：`faith-and-confidence.md`（第十四章：信心）全文；`path-factors-of-wisdom.md`（第十六章：智慧道支）全文。行号已按 `9255739` 重核（约 34.1k 汉字：FAC 17525，PFW 16530）。不重做 C00–C07。C09 未开。标题冻结。
- 开工 `57f8261`（DOM 骨架基线补记 `82b5f0e`）。应用遍 `8dc861a`：200 处（二次翻译腔 148、用词 39、不顺 12、概念统一 1；149 行：正文 191 处，脚注 9 处；FAC 108 处，PFW 92 处）。达到 200 处警戒线，未凑数。本批对应 B15（当时应用遍仅 22 处）。N1 `5385a93`：15 处（不顺 15；书稿终稿）。N2 `3a8d574`：0 处，N 校结束（N=2）。落实 T40-5（称为 15 处）、R13-1 一处「佛教修行」→「佛法修行」。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `9255739` 无违规，latin-allow 0，DOM 两章同基线，「」=0，其他章节无改动。
- 交付：`/workspace/buddhadhamma-deliveries/m-review-reader-C08/`（zip + 暗色审阅 HTML + SHA256SUMS）。HTML 副本在本 rounds 目录。zip 保持仓库相对布局（`_buddhadhamma/*.md` 恰好 43 个 + `_buddhadhamma/reader-kit/...`）。

### C09（B16 范围；`wise-reflection.md` 全篇）

- 分支 `m-review-reader-C09`，从 C08 交付提交 `bcbc905` 拉出。**已交付**。范围：`wise-reflection.md`（第十五章：如理作意）全文。行号已按 `bcbc905` 重核（约 55.2k 汉字：55196）。不重做 C00–C08。C10 未开。标题冻结（含用户已定「培养对真相的热爱」，不得改为「培育善法欲」；该标题不在本章，未改）。
- 开工 `c88f4e0`。应用遍 `9fb6a4f`：287 处（二次翻译腔 200、用词 80、不顺 5、概念统一 2；211 行：正文 267 处，脚注 20 处）。高于 200 处警戒线，未凑数。本批对应 B16（当时应用遍仅 31 处）。N1 `9a12aa9`：10 处（不顺 10）。N2 `9e46383`：2 处（不顺 2；书稿终稿）。N3 `519f7df`：0 处，N 校结束（N=3）。落实 T40-5（称为 53 处）、R13-1 两处（L460「学习佛教的人」→「学习佛法的人」，L1665「佛教学习者」→「佛法学习者」）。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `bcbc905` 无违规，latin-allow 0，DOM 同基线，wenyan 0，「」=0，标点 delta=0，list patterns 与基线相同，脚注 102／102／102，其他章节无改动。
- 交付：`/workspace/buddhadhamma-deliveries/m-review-reader-C09/`（zip + 暗色审阅 HTML + SHA256SUMS）。HTML 副本在本 rounds 目录。zip 保持仓库相对布局（`_buddhadhamma/*.md` 恰好 43 个 + `_buddhadhamma/reader-kit/...`）。

### C10（B00 范围；`three-characteristics.md` 全篇）

- 分支 `m-review-reader-C10`，从 C09 交付提交 `a934c77` 拉出。**已交付**。范围：`three-characteristics.md`（第三章：三法印）全文。行号已按 `a934c77` 重核（约 51.7k 汉字：51738）。不重做 C00–C09。C11 未开。标题冻结。C10 起进入 C10–C21（对应 B00–B11）；「应用遍少于 200 处须自查」不再作为本批指标，但不为凑数而改两可之句。
- 开工 `2abd18b`。应用遍 `5b9e5b7`：99 处（二次翻译腔 49、概念统一 21、用词 19、不顺 10；88 行：正文 97 处，脚注 2 处）。未凑数。N1 `0b43fa3`：18 处（不顺 18；书稿终稿）。N2 `39ba8ee`：0 处，N 校结束（N=2）。落实 T40-5（称为 21 处）；非术语「人类／个体／心智」按语境理顺，保留 L489「人类之苦」（mānusaka-dukkha）及脚注〔19〕「个体灵魂」。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `a934c77` 无违规，latin-allow 0，DOM 同基线，wenyan 0，「」=0，标点 delta=0，list patterns 与基线相同，脚注 116／116／116，其他章节无改动。
- 交付：`/workspace/buddhadhamma-deliveries/m-review-reader-C10/`（zip + 暗色审阅 HTML + SHA256SUMS）。HTML 副本在本 rounds 目录。zip 保持仓库相对布局（`_buddhadhamma/*.md` 恰好 43 个 + `_buddhadhamma/reader-kit/...`）。

### C11（B01 范围；前置与各部篇首）

- 分支 `m-review-reader-C11`，从 C10 交付提交 `ab80e8b` 拉出。**已交付**。范围：`anumodana.md`、`abbreviations.md`、三篇前言（`foreword-by-ajahn-jayasaro.md`、`foreword-by-translator.md`、`foreword-by-khun-yongyuth.md`）、`introduction.md`、`middle-teaching.md`、`nature-of-human-life.md`、`attributes-of-life.md`、`process-of-life.md`、`goal-of-life.md`、`a-noble-life.md`、`middle-way.md`、`a-worthy-life.md`、`path-factors.md`。行号已按 `ab80e8b` 重核（约 17.0k 汉字：17008）。不重做 C00–C10。不改 C04 已处理的 `titlepage.md`、`index.md`、`nav.md`、后记、书目、版权等。C12 未开。标题冻结。三篇前言保留各自口吻。「应用遍少于 200 处须自查」不再作为本批指标，但不为凑数而改两可之句。
- 开工 `c5ddc9a`。应用遍 `3d1880f`：18 处（二次翻译腔 10、用词 5、不顺 3；17 行：正文 18 处，脚注 0 处；introduction 7、译者前言 5、主席前言 3、随喜 2、阿姜查雅萨罗前言 1）。未凑数。缩写表与各部篇首扉页／偈颂／经文 0 处，三篇前言保留各自口吻。N1 `5b45d21`：0 处，N 校结束（N=1）；书稿终稿 `3d1880f`。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `ab80e8b` 无违规，latin-allow 0，DOM 十五个范围文件同基线，wenyan 0，「」=0，标点 delta=0，list patterns 与基线相同，脚注对齐，其他章节无改动。
- 交付：`/workspace/buddhadhamma-deliveries/m-review-reader-C11/`（zip + 暗色审阅 HTML + SHA256SUMS）。HTML 副本在本 rounds 目录。zip 保持仓库相对布局（`_buddhadhamma/*.md` 恰好 43 个 + `_buddhadhamma/reader-kit/...`）。

### C12（B02 范围；`five-aggregates.md` 与 `six-sense-spheres.md` 全篇）

- 分支 `m-review-reader-C12`，从 C11 交付提交 `be8c9a8` 拉出。**已交付**。范围：`five-aggregates.md`（第一章：五蕴）全文；`six-sense-spheres.md`（第二章：六处）全文。行号已按 `be8c9a8` 重核（约 35.9k 汉字：35895；FA 13882，SSS 22013）。不重做 C00–C11。C13 未开。标题冻结。C12 属 C10–C21；应用遍不以 200 处为指标，但不为凑数而改两可之句。
- 开工 `71f548a`。应用遍 `e4c7dc5`：82 处（翻译腔 58、用词 19、顺畅 5；74 行：正文 73 处，脚注 9 处；five-aggregates 16、six-sense-spheres 66）。未凑数。N1 `453d1b2`：3 处（翻译腔 2、顺畅 1；书稿终稿）。N2：0 处，N 校结束（N=2）。落实 T40-5（称为 16 处）；非术语「人类／个体」按语境理顺，保留冻结标题「人类的活动与成就」、习语「人类文明」，以及术语「个体生命（atta-bhāva）」。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `be8c9a8` 无违规，latin-allow 0，DOM 两范围文件同基线，wenyan 0，「」=0，标点 delta=0，list patterns 与基线相同（既有 FA 四处 HEAD「即……」），脚注 FA 30／30／30、SSS 62／62／62，其他章节无改动。
- 交付：`/workspace/buddhadhamma-deliveries/m-review-reader-C12/`（zip + 暗色审阅 HTML + SHA256SUMS）。HTML 副本在本 rounds 目录。zip 保持仓库相对布局（`_buddhadhamma/*.md` 恰好 43 个 + `_buddhadhamma/reader-kit/...`）。

### C13（B03 范围；`dependent-origination.md` 全篇）

- 分支 `m-review-reader-C13`，从 C12 交付提交 `f9a9564` 拉出。**已交付**。范围：`dependent-origination.md`（第四章：缘起）全文。行号已按 `f9a9564` 重核（约 54.5k 汉字：54468）。不重做 C00–C12。C14 未开。标题冻结。C13 属 C10–C21；应用遍不以 200 处为指标，但不为凑数而改两可之句。
- 开工 `35771c5`。应用遍 `5b32400`：94 处（用词 46、翻译腔 46、顺畅 2；74 行：正文 83 处，脚注 11 处）。未凑数。N1 `4a034ed`：1 处（翻译腔 1；书稿终稿）。N2 `fc48800`：0 处，N 校结束（N=2）。落实 T40-5（称为，经文、义注与脚注）；非术语「人类／个体／心智」按语境理顺，保留习语「人类社会」、观点名「极端的个体不连续观」及经文「同一个人」。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `f9a9564` 无违规，latin-allow 0，DOM 同基线，wenyan 0，「」=0，标点 delta=0，list patterns 与基线相同，脚注 173／173／173，其他章节无改动。
- 交付：`/workspace/buddhadhamma-deliveries/m-review-reader-C13/`（zip + 暗色审阅 HTML + SHA256SUMS）。HTML 副本在本 rounds 目录。zip 保持仓库相对布局（`_buddhadhamma/*.md` 恰好 43 个 + `_buddhadhamma/reader-kit/...`）。

### C14（B04 范围；`law-of-kamma.md` 第 1–1016 行及对应脚注）

- 分支 `m-review-reader-C14`，从 C13 交付提交 `110084f` 拉出。**已交付**。范围：`law-of-kamma.md` 第 1–1016 行（第 1017 行为 `## 与业相关的其他事项`，属 C15，未改）；对应脚注〔1〕–〔80〕（L2024–2262）。行号已按 `110084f` 重核（正文约 36.2k 汉字：36201）。不重做 C00–C13。C15 未开。标题冻结。C14 属 C10–C21；应用遍不以 200 处为指标，但不为凑数而改两可之句。
- 开工 `0e0a2be`。应用遍 `3b6907b`：151 处（翻译腔 83、用词 67、顺畅 1；136 行：正文 143 处，脚注 8 处）。未凑数。N1 `0fa9350`：5 处（顺畅 5；书稿终稿）。N2 `9567b96`：0 处，N 校结束（N=2）。落实 T40-5（称为，经文、义注与脚注）；非术语「人类／个体／心智」按语境理顺，保留习语「人类社会」、物种义「人类生存」、固定搭配「心智障碍者」及 atta-bhāva「个体的存在」、词典义「个体」；果报层次名「心智层次」统一为「心的层次」。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `110084f` 无违规，latin-allow 0，DOM 同基线，wenyan 0，「」=0，标点 delta=0，list patterns 与基线相同，脚注 116／116／116，C15 区域及其他章节无改动。
- 交付：`/workspace/buddhadhamma-deliveries/m-review-reader-C14/`（zip + 暗色审阅 HTML + SHA256SUMS）。HTML 副本在本 rounds 目录。zip 保持仓库相对布局（`_buddhadhamma/*.md` 恰好 43 个 + `_buddhadhamma/reader-kit/...`）。

### C15（B05 范围；`law-of-kamma.md` 第 1017 行起及脚注〔81〕以降）

- 分支 `m-review-reader-C15`，从 C14 交付提交 `438b53e` 拉出。**已交付**。范围：`law-of-kamma.md` 第 1017 行起至文末（第 1017 行为 `## 与业相关的其他事项`）；脚注〔81〕–〔116〕（L2264–2370）。C14 已润的第 1–1016 行及脚注〔1〕–〔80〕（L2024–2262）未改。行号已按 `438b53e` 重核（约 32.2k 汉字：范围行 30172，自 L1017 至文末含中间 C14 脚注块为 32170）。不重做 C00–C14。C16 未开。标题冻结。C15 属 C10–C21；应用遍不以 200 处为指标，但不为凑数而改两可之句。
- 开工 `ba28c5c`。应用遍 `5b3d1d6`：138 处（翻译腔 68、用词 70；138 行：正文 138 处，脚注 0 处）。未凑数。N1 `49bf92f`：4 处（顺畅 4；书稿终稿）。N2 `243639c`：0 处，N 校结束（N=2）。落实 T40-5（称为，经文连用、义注与正文，与 C14 L131 婆悉吒经一致）；非术语「人类」按语境改为「人／人的／在人群中」，「人类世界」改为「人的世界」，保留习语「人类社会」；「个体」统一为「个人／人」（含「个体业」→「个人业」）；「心智品质」改为「心的品质」。「对于／通过／依赖于／至关重要／旨在／涉及／发挥作用／被视为」等按语境理顺。N1 收紧四处应用遍改后稍硬或易生歧义的句子。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `438b53e` 无违规，latin-allow 0，DOM 同基线，wenyan 0，「」=0，标点 delta=0，list patterns 与基线相同（仅既有 L534），脚注 116／116／116，C14 区域及其他章节无改动。

### C16（B06 范围；`nibbana-supreme-peace.md` 全篇）

- 分支 `m-review-reader-C16`，从 C15 交付提交 `4c288d1` 拉出。**已交付**。范围：`nibbana-supreme-peace.md`（第六章：涅槃）全篇（1604 行）。行号已按 `4c288d1` 重核（约 37.6k 汉字：37633）。不重做 C00–C15。C17 未开。标题冻结。配图不改。C16 属 C10–C21；应用遍不以 200 处为指标，但不为凑数而改两可之句。已决译名：anupādisesa-nibbāna 作「无余依涅槃」（与 anupādā-parinibbāna「无取般涅槃」区分）；carimaka-citta 作「最后心」；maraṇāsanna 作「临终心」；「至上安乐」等按原文法义／巴利判断。
- 开工 `b2c5274`。应用遍 `da2189b`：103 处（翻译腔 73、用词 30；103 行：正文 98 处，脚注 5 处）。未凑数。N1 `97e1f02`：6 处（顺畅 6；书稿终稿）。N2 `51dcfb3`：0 处，N 校结束（N=2）。落实 T40-5（称为，经文、义注与脚注）；非术语「人类」改为「人／人的」，与「天人」对举者改为「人」；「心智」按语境改为「心的／心理」；附录三定义句统一为「最后心／最后识」。anupādisesa 本作「无余依涅槃」，与「无取般涅槃」（anupādā）区分，标题未改。「对于／通过／依赖于／至关重要／意味着／旨在／涉及／发挥作用／视为」等按语境理顺。N1 收紧六处应用遍改后稍硬的句子。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `4c288d1` 无违规，latin-allow 0，DOM 同基线，wenyan 0，「」=0，标点 delta=0，list patterns 与基线相同（仅既有 L81–84 MIX），脚注 123／123／123，标题、配图及其他章节无改动。

### C17（B07 范围；`awakened-beings.md` 第 1–1145 行及所引脚注）

- 分支 `m-review-reader-C17`，从 C16 交付提交 `b482523` 拉出。**已交付**。范围：`awakened-beings.md` 第 1–1145 行（第 1146 行为 `## 阿罗汉的种类`，属 C18，未改）；对应脚注〔1〕–〔157〕（L2250–2719）。行号已按 `b482523` 重核（正文约 34.2k 汉字：34225；含脚注范围行 37520）。不重做 C00–C16。C18 未开。标题冻结。配图不改。C17 属 C10–C21；应用遍不以 200 处为指标，但不为凑数而改两可之句。已决译名：最后心（carimaka-citta）／临终心（maraṇāsanna）；无余依涅槃。人名、地名用已统一的传统汉译。
- 开工 `e7aadfa`。应用遍 `4324ee9`：113 处（翻译腔 81、用词 32；113 行：正文 107 处，脚注 6 处）。未凑数。N1 `a418bb2`：6 处（顺畅 6；正文 5 处，脚注 1 处；书稿终稿）。N2 `1c70923`：0 处，N 校结束（N=2）。落实 T40-5（称为、定义为）；非术语「人类」改为「人／人的」，与「天人／诸天」对举者改为「人」；「心智」改为「心的」。「对于／通过／依赖于／至关重要／意味着／旨在／涉及／发挥作用／视为」等按语境理顺。口语化的「它意味着什么」及自然用法的「提供」保留。人名、地名本已作传统汉译加括号巴利，未改。本章未见须改写的「最后心／临终心／无余依涅槃」。N1 收紧六处应用遍改后稍硬或叠用「的」的句子。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `b482523` 无违规，latin-allow 0，DOM 同基线，wenyan 0，「」=0，标点 delta=0，list patterns 本篇原无命中亦无新增，脚注 312／312／312，C18 区域、标题、配图及其他章节无改动。

### C18（B08 范围；`awakened-beings.md` 第 1146 行起及脚注〔158〕以降）

- 分支 `m-review-reader-C18`，从 C17 交付提交 `e49b876` 拉出。**已交付**。范围：`awakened-beings.md` 第 1146 行起至文末（第 1146 行为 `## 阿罗汉的种类`）；对应脚注〔158〕–〔312〕（L2721–3184）。C17 已润的第 1–1145 行及脚注〔1〕–〔157〕（L2250–2719）未改。行号已按 `e49b876` 重核（计划表约 34.6k 汉字：自 L1146 至文末含中间 C17 脚注块为 34603；C18 本身正文 27327，含脚注〔158〕以降范围行 31313）。不重做 C00–C17。C19 未开。标题冻结。配图不改。C18 属 C10–C21；应用遍不以 200 处为指标，但不为凑数而改两可之句。已决译名：最后心（carimaka-citta）／临终心（maraṇāsanna）；无余依涅槃。人名、地名用已统一的传统汉译。
- 开工 `e7aa231`。应用遍 `cb65056`：101 处（翻译腔 69、用词 32；101 行：正文 89 处，脚注 12 处）。未凑数。N1 `fee8944`：9 处（顺畅 9；正文 8 处，脚注 1 处；书稿终稿）。N2 `c8fd089`：0 处，N 校结束（N=2）。落实 T40-5（称为）；非术语「人类」改为「人／人的」，「全人类」改为「所有人」；术语「他心智」保留。「对于／通过／依赖于／意味着／旨在／视为」等按语境理顺。自然用法的「提供」及「可以通过多种方式定义」保留。人名、地名本已作传统汉译加括号巴利，未改。本章未见须改写的「最后心／临终心／无余依涅槃」。N1 收紧九处应用遍改后稍硬的句子。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `e49b876` 无违规，latin-allow 0，DOM 同基线，wenyan 0，「」=0，标点 delta=0，list patterns 本篇原无命中亦无新增，脚注 312／312／312，C17 区域、标题、配图及其他章节无改动。

### C19（B09 范围；`calm-and-insight.md` 全篇）

- 分支 `m-review-reader-C19`，从 C18 交付提交 `e825972` 拉出。**已交付**。范围：`calm-and-insight.md`（第八章：止与观）全篇（1649 行）。行号已按 `e825972` 重核（约 32.1k 汉字：32129）。不重做 C00–C18。C20 未开。标题冻结。配图不改。C19 属 C10–C21；应用遍不以 200 处为指标，但不为凑数而改两可之句。已决例外：P-004「勤行」已作为 R12-6 例外写入本章脚注〔105〕，保持该写法。人名、地名用已统一的传统汉译。
- 开工 `af54089`。应用遍 `f9fc253`：51 处（翻译腔 38、用词 13；51 行：正文 49 处，脚注 2 处）。未凑数。N1 `a09766b`：6 处（顺畅 6；正文 5 处，脚注 1 处；书稿终稿）。N2 `8e4de59`：0 处，N 校结束（N=2）。落实 T40-5（称为）；与「天人」对举的「人类」改为「人」。「对于／通过／依赖于／意味着／涉及／视为」等按语境理顺。术语「他心智」及自然用法「提供」保留。脚注〔105〕「勤行」按已决例外保持原写。已决「无余依涅槃」原已作此译，未改。N1 收紧六处应用遍改后稍硬的句子。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `e825972` 无违规，latin-allow 0，DOM 同基线，wenyan 0，「」=0，标点 delta=0，list patterns 本篇原无命中亦无新增，脚注 196／196／196，标题、配图及其他章节无改动。

### C20（B10 范围；`the-supernatural-and-the-divine.md` 全篇）

- 分支 `m-review-reader-C20`，从 C19 交付提交 `e375901` 拉出。**已交付**。范围：`the-supernatural-and-the-divine.md`（第九章：神通与天人）全篇（1011 行）。行号已按 `e375901` 重核（约 20.8k 汉字：20755）。不重做 C00–C19。C21 未开。标题冻结。配图不改。C20 属 C10–C21；应用遍不以 200 处为指标，但不为凑数而改两可之句。B10 是当时发现力较好的批次，本批为二次润，须逐句品读。人名、地名用已统一的传统汉译。
- 开工 `9ff2931`。应用遍 `99b033b`：33 处（翻译腔 25、用词 8；33 行：正文 30 处，脚注 3 处）。未凑数。N1 `5905f06`：4 处（顺畅 4；正文 4 处；书稿终稿）。N2 `f08f2dc`：0 处，N 校结束（N=2）。落实 T40-5（称为）；与「天人」对举及非固定搭配的「人类」改为「人／人的」。「对于／通过／意味着／至关重要／涉及／视为」等按语境理顺。自然用法「提供」四处保留。N1 收紧四处应用遍改后稍硬的句子。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `e375901` 无违规，latin-allow 0，DOM 同基线，wenyan 0，「」=0，标点 delta=0，list patterns 本篇原无命中亦无新增，脚注 114／114／114，标题、配图及其他章节无改动。

### C21（B11 范围；`the-buddhist-teachings-on-desire.md` 全篇）

- **已交付**。C 系列（C00–C21）全部完成，不开后续批次。
- 开工 `93889d9`。应用遍 `ee2802a`：53 处（翻译腔 36、用词 17；53 行：正文 47 处，脚注 6 处）。未凑数。N1 `7f3efe6`：2 处（顺畅 2；正文 2 处；书稿终稿）。N2 `8aabdc3`：0 处，N 校结束（N=2）。落实 T40-5（称为）；非固定搭配的「人类」改为「人／人的」（标题「人类活动的机制」未改）。「特定个体」改为「特定个人」。「对于／通过／意味着／至关重要／涉及／依赖于／发挥作用／视为」等按语境理顺。自然用法「提供」七处、L33「活着就意味着」、L756「涉及他人时」保留。标题「培养对真相的热爱」保持原写，未改为「培育善法欲」；标题「通过培育善法欲来增长内在的光明」未改。N1 收紧两处应用遍改后稍硬的句子。开放待决：无。新规范：无。校验：kramdown 2120/2120，frozen 基线 `5baa855` 无违规，latin-allow 0，DOM 同基线，wenyan 0，「」=0，标点 delta=0，list patterns 本篇原无命中亦无新增，脚注 84／84／84，标题、配图及其他章节无改动。
- 交付路径：`/workspace/buddhadhamma-deliveries/m-review-reader-C21/`。分支 `m-review-reader-C21`，从 C20 交付提交 `5baa855` 拉出。范围：`the-buddhist-teachings-on-desire.md`（第十章：佛陀关于欲望的教导）全篇（1435 行；约 33.6k 汉字：33642）。不重做 C00–C20。B11 二次润，已逐句品读，未凑数。

