# Reader-E 工作流程（workflow-e）

本文件是 Reader-E 的现行流程，自成一体。内容由 Reader-D 的现行规则（workflow-d 第四、七、十二至十四、十七节及 User 历次定案）整理而来，去掉了 D 的过程史。**E 轮内与 workflow-d 冲突时，以本文件为准。** 规范与词表的权威仍是 `reader-workflow.md`、`reader-style-guide.md`、`revision-guide.md`、`glossary-final.csv`。

---

## 一、这轮做什么

E 轮的输入是外部专家的审阅意见，不是自行通读找问题。

- 完整理解每一处专家意见，独立判断：认同并改、部分认同并改、否决。否决必须写明理由。
- 〔User 2026-12-20〕判断时看跨段连续性，按 revision-guide 1.6「跨段连续性」「E+ 七项检查」核对：意在前后统一的意见，不以「本句无问题」「原句可读」否决。
- 专家写了「应当如何改」，也只是参考。
- 依据和顺序：现行规范与词表 → 法义 → 泰文原著（TH）／巴利（Pali）／英译（EN）原意。质量顺序：中文是否像本土中文上座部佛法书 → TH／EN 原意 → 巴利与南传义理。
- 多位专家提出的同类问题，以及 P0、P1，优先认真对待，但仍须独立判断。
- D 轮的定案（`pending-items.md` 的 P-001～P-062、规范与词表里标 `reader-d` 的条文）继续有效，不重开。专家意见与这些定案冲突时，按定案处理，在理由里写明依据哪一条。

## 二、资料

- 专家意见：`sources/reader-e-experts/专家N/`。先找与书稿同名的文件；没有时，到该专家的 `misc*.md` 里按文件开头的范围说明找该章；仍找不到，视为该专家对这一章没有意见，不补写、不推测。
- EN：`projects/bdcn/workspace/source/en/al_<章>.txt`（E 行英文，Z@ 行是 D 开始时 `f38670f` 的旧中文，按中文片段查时用旧文更稳；查询脚本 `workspace/tools/duet/en.py`）。
- TH：`projects/bdcn/workspace/source/thai/chapters/NN-*.txt`，由泰文原版 `Buddhadhamma-TH.pdf` 转出。txt 缺声调、拿不准时查 PDF（PDF 页码约等于泰文版页码加 31）。
- 巴利：`tools/vri_pali.py` 按 PTS 卷页或巴利词查 VRI 原文；网络查不到时，打开书中 AIPali 链接（带锚点）看中文译文对照。
- **对勘按需做**：改动影响意思、术语或法义时必须对勘；纯标点、体例、语序调整且意思不变的，记「无需对勘」。

## 三、开工（专家意见到位后）

1. 读 `sources/reader-e-experts/` 目录，逐位专家看文件清单和开头的范围说明。
2. 弄清意见格式：有没有自带编号（D 用的是 `spX-chNN-NNN`）和卡片类型（D 有七类：定点改、整段改、批量清单、全局核查+非机械替换、存疑待核、词表/指南修订、跨章待决）。
   - 有编号和类型：沿用，不另编、不改类。
   - 没有编号：按 `se{专家号}-{章或misc}-{三位序号}` 补编，类型按卡片内容归入上面七类。
3. 适配工具（第九节），用 `reader_d_items.py --summary` 出各章统计。
4. 定子批次表，写进 `PROJECT-PLAN-E.md` 第五节。
5. 发一条消息给 User：各专家各章的意见数，子批次表，是否需要阶段一。然后开始。

## 四、阶段一（视需要）

只有专家意见里含规范／词表层面的需求（例如另附一份需求清单）时才做：

1. 对每一条需求独立判断，合理的写入拟改方案，不合理的写理由和备选。
2. 方案给 User 定（第十一节的待决格式）。定之前不改规范；阶段一不改书稿，要改正文的记入 `queue-e.md`。
3. 规范维护照旧：保留旧编号，作废条文标明作废，不重构。改规范时写得清楚、无歧义，新条文要能独立读懂，不靠「见上文」「同前」之类的指代（User 2026-12-12 提醒：规范历史包袱大，改时须清楚无歧义）。

## 五、阶段二：一个子批次怎么做

一章（一个 md 文件）只在一个子批次里完成。

### 1. 开批

1. 确认本批文件，收集本批涉及的全部专家意见。
2. 原子化入台账 `ledger-e.csv`（第六节）。
3. 建批次目录 `rounds/reader-e/stage-2/eNN/`。

### 2. 应用遍

- 按书稿位置归并处理：同一处有几家意见，一次判断。
- 跨章、需全书统一的修改：本批只改本批文件，其他章的同类修改写进 `queue-e.md`，写清计划。
- 拿不准、要 User 定的：写进 `pending-items-e.md`，按推荐暂行，不停批。
- 确认是 EN 误译或写错的：直接改。
- 冻结标题（h2–h4）：至少两位专家与我一致且有十足把握，可改，登记 `tools/frozen-allow-e.json`；否则入待决。h1、nav、yml 不直接改。
- 词表、指南：有十足把握可直接改，同时检查是否造成新矛盾；没把握入待决。
- 核对专家所指位置时顺带看到的明显硬伤可以改，台账注明「非专家点名」。不把本批扩大成全章重读。
- 修改过的段落之后做 N 校（N＜5），读整句与上下文。

### 3. 校验（每遍都跑）

在 `true-dhamma.github.io/` 目录下：

- `ruby _buddhadhamma/reader-kit/tools/check-kramdown.rb <站点目录>`：warning_count 为 0，脚注数不变。
- `python3 _buddhadhamma/reader-kit/tools/frozen_check.py . reader-d-final --allow _buddhadhamma/reader-kit/tools/latin-allow-e.json --frozen-allow _buddhadhamma/reader-kit/tools/frozen-allow-e.json`：violations 为空。
- `python3 _buddhadhamma/reader-kit/tools/reader_d_guard.py --file <章>.md --records <本批 applied.jsonl> --base reader-d-final`：清零或逐条说明。
- 每批收批跑一次 `tools/test_frozen_check.py`（默认基线 `f38670f`，只测检查脚本本身能否抓到破坏），必须全部通过。
- 标点、列表等现有检查照旧。

### 4. 收批

1. 去重后采纳率低于 80% 时，回头核查本批的否决与部分改（第八节）。
2. 生成 review HTML（第十节），放在批次目录。
3. 写 `notes.md`，更新台账、`queue-e.md`、`PROJECT-PLAN-E.md` 进度。
4. `chatlog-E.md` 追加记录，提交并推 td-dev。
5. 聊天里报一两行：本批改了多少、有无新待决。不发 review，不附文件包。
6. 接着做下一批，不等 User 审完。

### 5. E-final 回扫

全部子批次之后，只按 `queue-e.md` 处理跨章遗留，同样走应用遍加 N 校，出 review HTML。不把已完成章节重新逐条审一遍。

## 六、原子化与台账（`ledger-e.csv`）

每条专家意见拆成原子，每个原子都要有处置，不得整卡一笔带过。

| 类型 | 原子 |
|---|---|
| 定点改、存疑待核、跨章待决 | 整卡一个原子 |
| 批量清单 | 每一项 `#1`、`#2`……；一项里用「+」连着两个位置的，拆成 `#11a`、`#11b`，各自核对原文与新文 |
| 全局核查+非机械替换 | 正向案例 `#1`……；反向案例 `#K1`……（核对确实保留）；另加 `#R`＝案例以外的全章同类处 |
| 整段改 | 要点拆解里每个 `[Px]` 段一个原子；没有要点拆解的整卡一个原子 |
| 词表/指南修订 | 建议里的 ①②③ 各一个原子；没有编号的整卡一个原子 |

- 列与 `ledger-d.csv` 相同：`意见编号,专家,文件,优先级,处置,是否改了书,是否入queue,是否入待决,类型,专家估算出现,专家估算应改,专家估算应留,实际改动数,层级,父卡,子点号,子点类别,批次,位置,原文,专家建议,重复于,理由摘要,来源行`。
- 处置写在原子行上：认同并改、部分认同并改、否决。有子点的卡，卡行处置由子点汇总：任一子点采纳，卡不得记「否决」。批量清单、全局核查、整段改这三类，禁止整卡否决。
- 卡内若有「约出现…｜预计应改…｜预计应留…」，照抄进三列估算，收批时与实际改动数并列报告。估算只是参考，不凑数。
- `实际改动数` 由脚本从 `applied.jsonl` 统计，不手填。
- **重复**：不同专家指向同一靶句且改法相同的，后出现那行的 `重复于` 填先出现的编号；书稿只改一次，重复行不进采纳率分母。同一处改法不同的不算重复。
- `是否入queue`、`是否入待决` 填 Q-E／P- 号，不只写「是」。

## 七、落笔与兜底

1. **只许人工落笔。** 每处修改都是逐条手写的精确替换，锚点在全文唯一；改前改后读整句和前后各一两句。禁止任何「按清单 old→new 扫全书」的脚本落笔。脚本只用来生成清单、定位和核对。
2. **每处落笔都登记**在批次目录的 `applied.jsonl`，一行一处：`rec`（如 E01-A-001）、`ids`（意见编号；非专家点名写「自发」）、`pass`（应用遍、N1……）、`old`、`new`（完整句）、`reason`、`th`、`en`、`norm`。工具链：`workspace/tools/duet/` 的 `lib.py`、`run.sh`、`anchor.py`、`ap.sh`，最终经 `tools/reader_d_apply.py` 落笔。
3. 落笔前后各问一次：改后整句是否通顺、主谓是否还在；新文会不会是邻近另一句的片段；与 TH／EN 对应句是否仍同指一事。
4. 发现坏句（如「。，」、新文等于邻句）：立即整句修复，记「事故修复」，不在坏句上叠加润色。
5. **冻结项**：URL 与 `#` 锚点、经号与 PTS／VRI 卷页及其标点、脚注总数与序号、配图与 `![alt]`、`Dhamma/dhamma` 原则 B 属绝对冻结。经号与链接以本书为准（VRI 编号、AIPali 链接），专家或 EN 建议改这些的一律否决并写明理由。要改冻结项必须 User 批准，并登记 `tools/frozen-allow-e.json`（kind：headings、refs、line_delete、line_insert、list_renumber、hard_breaks）。说话人标签〔X：〕已解冻（D 定案），可改称呼，不得删标签。
6. **脚注数量绝对不增减。** 需要译者注时写进已有脚注，用「〔译者注：……〕」。
7. **拉丁词**：仍冻结，但下列四类不必逐条请示，每处仍登记 `tools/latin-allow-e.json`（file、line、before、after、round、why；before 取自 `reader-d-final` 基线）：① 邻句冗余复注精简；② 同一套法数内部对称加注；③ 消除裸巴利、去掉误带的英文复数 -s、普通巴利转小写；④ 白名单内已核实的拼写错误。其他拉丁改动先核对或入待决。不预填没有对应改动的条目。
8. `glossary-final.csv` 等文件只改需要改的单元格，不改换行风格。

## 八、统计与采纳率

- 处置与理由由人判断；条数、改动数、比率一律由脚本从台账和 `applied.jsonl` 算，人不手数。
- 每批报告：各专家卡片数与原子数（按类型）、原子级处置分布、全局核查卡的估算与实际、去重后采纳率、入 queue 与入待决、规范／词表变更、解冻标题。
- **去重后采纳率低于 80%**：必须回头核查否决与部分改（User 定：外部专家去重后准确率超过 80%）。这是核查触发线，不是指标；核查后站得住的否决照样否决，不为凑比率而采纳。两个口径都报：「有采纳」（认同并改，或部分认同并改且确有采纳专家要点）与「认同并改」。

## 九、工具（复用 D 的脚本）

| 工具 | E 中的用法 |
|---|---|
| `reader_d_items.py` | `READER_EXPERTS=sources/reader-e-experts READER_EXPERT_DIRS=专家1,专家2 python3 tools/reader_d_items.py --file <章>.md --summary`。卡片解析靠 `parse_expert_cards.py`（`####`／`#####` 标题算卡片）；E 意见格式若不同，开工时先改解析规则再用。脚本里的批次表（BATCH）是 D 的，E 开工时按第五节改。 |
| `reader_d_review.py` | 加 `READER_EXPERTS=sources/reader-e-experts`，`--base reader-d-final` |
| `reader_d_fold.py` | 加 `READER_LEDGER=ledger-e.csv` |
| `reader_d_stats.py`、`reader_d_guard.py` | `--base reader-d-final` |
| `frozen_check.py` | 见第五节第 3 步 |
| `workspace/tools/duet/` | 落笔与对勘辅助，`ROUND=reader-e`、`EXPERTS=reader-e-experts` |

冻结基线 `reader-d-final` 是 git 标签，指向原 BDCN 提交 `ad67a3a` 中 `true-dhamma.github.io/` 的目录树，即 Reader-D 结束时的书稿。这个标签推不上远端，只在本地；新克隆或换了环境时，在 td-dev 里用 `git tag reader-d-final ad67a3a:true-dhamma.github.io` 重建；它指向目录树 `05c3405`。BDCN 搬进 td-dev 时带上了全部历史（2026-12-14，td-dev 提交 2c38052），所以搬迁前的提交在 td-dev 里照样能取；搬迁前的提交路径从 `true-dhamma.github.io/` 算起，搬迁后的提交要写成 `<提交>:projects/bdcn/true-dhamma.github.io`。各批次基线见 `projects/bdcn/CLAUDE.md`。之所以指向目录树而不是提交，是因为 frozen_check 等脚本按「基线:_buddhadhamma/文件」取旧文，路径要从站点目录算起。

## 十、review HTML

放在批次目录，User 从仓库看，不在聊天里发。版式沿用 D（`reader_d_review.py` 生成）：

1. 暗色；改动卡按书稿顺序，左原右现，完整句加前后句，字符级彩色 diff。
2. 筛选：按处置、按卡片类型，另可按专家、优先级；列表与卡上显示 Px、意见编号、类型。
3. 改与不改的理由直接显示；否决、部分采纳的理由就事论事，不用套话。
4. TH／EN 全局开关；原始专家意见默认收起，渲染成 HTML。
5. 专家意见总表：编号、类型、Px、预计出现、预计应改、预计应留、实际改动数、处置；表头固定，「预计应改」与「实际改动」并排。
6. 已改、部分改、否决分三块，已改默认收起；词表／指南修订卡给入库前后 diff；存疑待核卡写核查过程与结论。
7. 意见编号做成链接，可在提到同一编号的卡之间上一条／下一条跳转；跳转不被页头遮挡，写入浏览器历史，有返回按钮。
8. 〔User 2026-12-13〕本批新开的待决，把背景、选项、利弊、推荐全文放进 review（单独一块），聊天消息里只简要列出。
9. 〔User 2026-12-13，E00 发现〕E00 的标准 review 里，点左侧三角展不开「已改」「否决」等分组，点编号能显示细节。E01 开工前在云端装浏览器（Playwright）复现并修好 `reader_d_review.py`，再跑 `review_jump_test.py`。

## 十一、待决

1. 凡须 User 定的事，给 A／B 或 A／B／C 选项，每项写利与弊，最后写「推荐：X。理由：……」。统一叫「待决」，不说「拍板」。
2. 先查实再写：出现次数与分布、是否冻结、现行规范与词表条文、先例。先写背景：问题因什么产生，又因什么变成待决。
3. 登记到 `pending-items-e.md`（P-063 起，永不复用），queue 中对应项写「待决（P-NNN）」。
4. User 没回的待决：按推荐暂行，标明「暂按推荐 X」；User 定了之后改标「已决」，把规范里「暂行」字样一并改掉。

## 十二、对话记录与交付

- **chatlog-E**（`reader-kit/chatlog-E.md`）：E 轮 User 与各会话的对话，按时间追加在文末（最新在最后），每轮回复后追加。说话人：**User**、**Agent Duet**（Claude Duet 里的会话）、**主Agent**、**辅Agent**（若有其他会话参与）。不删旧记录。
- **提交**：作者 `Agent Duet <bd@local>`（其他会话用各自名字），每遍或每批一个提交；`__pycache__` 和 `.DS_Store` 不提交（提交前 `git checkout -- …/tools/__pycache__/`）。
- **只推 td-dev**：`git push origin main`（2026-12-14 起；旧仓库 BDCN 不再提交）。公开仓库 true-dhamma.github.io 始终不动，上传由 User 自己做。
- 给 User 的消息一律用中文，短；每批一两行，有待决另列。
