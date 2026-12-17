# Reader-E 项目计划

状态：**2026-12-13 阶段一（巴利用法）完成：P-063～P-069 已决，规范写入，全书巴利一轮已改（标签 reader-e-s1）。专家 0～7 意见已全部到位（专家 4 无意见）。阶段二 E00 已完成（只看专家 7 对全书的巴利意见），提出 P-070～P-076，均已决（P-074 定 B）并写入规范；User 当晚通读，2026-12-14 再继续。E01（第一章，专家 0～3）2026-12-14 完成：先修好 review 生成器的展开问题，改书 94 处，新开 P-077；做完停下来等 User 看。2026-12-14 User 定 P-077（去掉讲英文译法的话，按泰文改；新规则写入 revision-guide 1.6），项目搬入 td-dev projects/bdcn；E02 等 User 放行。2026-12-15 英文清理轮完成（User 6 项按推荐），E02（第二章）完成；E03（第三章）完成；E04（第四章）完成。User 2026-12-15 13:47Z：暂时每批做完停下来等 User；E05 前先做 User 交代的 P-078、可知物、sp2-ch02-016、方括号规则、review 两处修正（2026-12-15 完成）。User 2026-12-16：E05、E06、E07 连做，做完停下统一看；E05（第五章）、E06（第六章）、E07（第七章）完成，停下等 User 统一看。User 当晚定 P-082～P-087，pre-E08 落实（标签 reader-e-pre08）；E08 等 User 放行。**

## 一、这轮是什么

Reader-E 是继 Reader-D 之后的又一轮外部专家意见审校，流程和做法与 D 一致：逐条读懂专家意见，独立判断采纳、部分采纳或否决，按章改书，跨章事项入队，拿不准的记待决。User 预计 E 的意见量明显少于 D。

User 2026-12-12 的整体判断：离定稿还需要两三个像 D 这样的循环，再加一次全书跨章节审阅（目前都是单章审阅）。E 是其中一个循环，跨章节审阅不在 E 的范围内，除非 User 另定。

## 二、轻装原则

- **E 只带现行规则，不带 D 的过程史。** 现行流程写在 `workflow-e.md`，自成一体；遇到 D 的旧条文，以 `workflow-e.md` 为准。
- **规范与词表照用，不重构。** User 2026-12-12 定不做阶段四，现行 `reader-workflow.md`、`reader-style-guide.md`、`revision-guide.md`、`glossary-final.csv` 可用。E 中的修改照旧增量写入这几份文件，标明 `reader-e`。
- **D 的定案继续有效。** P-001～P-062 存于 `pending-items.md`（只读档案），不重开；E 的新待决记在 `pending-items-e.md`，编号从 P-063 接续，永不复用。
- **冻结基线换新。** E 以 Reader-D 结束时的书稿为基线（git 标签 `reader-d-final`），D 的各种白名单不再需要；E 的放行登记写入新的 `tools/latin-allow-e.json`、`tools/frozen-allow-e.json`。

## 三、文件一览

| 用途 | E 用哪份 | 说明 |
|---|---|---|
| 项目计划 | `PROJECT-PLAN-E.md` | 新建（本文件） |
| 流程细则 | `workflow-e.md` | 新建；由 workflow-d 的现行规则整理而来 |
| 对话记录 | `chatlog-E.md` | 新建；格式同 chatlog-D |
| 跨章队列 | `queue-e.md` | 新建；接收 D 结转的 5 项，编号 Q-E-001 起 |
| 待决 | `pending-items-e.md` | 新建；P-063 起 |
| 台账 | `ledger-e.csv` | 新建；列与 ledger-d 相同，现在只有表头 |
| 专家意见 | `sources/reader-e-experts/` | 新建；留空，等 User 推送 |
| 轮次档案 | `rounds/reader-e/` | 新建 |
| 冻结放行 | `tools/latin-allow-e.json`、`tools/frozen-allow-e.json` | 新建；后者只带 D 定的「说话人标签解冻」一条 |
| 规范与词表 | `reader-workflow.md`、`reader-style-guide.md`、`revision-guide.md`、`glossary-final.csv` | 复用 |
| D 定案档案 | `pending-items.md`（P-001～P-062） | 复用，只读 |
| 工具 | `tools/` 下全部脚本 | 复用；`frozen_check.py` 加了 `--frozen-allow`，`reader_d_items.py`、`reader_d_review.py`、`reader_d_fold.py` 可用环境变量指向 E 的目录与台账（见 workflow-e 第九节） |
| Agent Duet 落笔辅助 | `projects/bdcn/workspace/tools/duet/` | 存在仓库里；见该目录 README |
| 对勘源 | `projects/bdcn/workspace/source/en/`、`projects/bdcn/workspace/source/thai/` | 复用 |

## 四、阶段

1. **开工（专家意见到位后）**：读目录，弄清每位专家的文件格式（是否有编号和卡片类型），把工具适配到 E 的格式，定子批次表并写进本文件第五节，向 User 报一次总量。
2. **阶段一（视需要）**：只有专家意见里含规范／词表层面的需求时才做；做法同 D 阶段一，先出方案给 User 定，再改规范，不改书。
3. **阶段二**：按章子批次 E01、E02……，一章只在一个子批次里做完；最后 E-final 回扫 `queue-e.md`。
   - 例外 E00（User 2026-12-13）：「阶段一只改规范，阶段二做执行。这次有点破例，但合理。」E00 只看专家 7 对所有章节的巴利意见，按阶段二标准流程改书、出 review，并总结全书巴利实况，把巴利规范基于实战案例定下来（P-070 起）。E00 做完停下来与 User 磨合。
4. **阶段三**：集中处理阶段二积攒的待决与冻结修改，User 定后落实。

## 五、子批次表

专家分工（User 2026-12-13）：专家 0 不带规范和词表、纯从中文读者角度看（建议两极分化，要酌情判断，如把经文缩写改中文之类不合本书体例的不采）；专家 1 看 TH→EN→CN 中由英文造成的信息扁平化和失真；专家 2 看法义；专家 7 按阶段一新巴利规范看巴利用法与读者体验；专家 3、5、6 带规范与词表看全面问题。专家 0～6 用的是阶段一之前的底稿与词表（个别专家的规范更旧），查找串可能对不上现稿，替换时不要把阶段一已改好的改回去。某章有意见，以专家目录里有该章文件或 misc 里提到为准；专家 4 没有目录，即没有意见。

| 子批次 | 范围 | 专家 | 状态 |
|---|---|---|---|
| E00 | 全书 23 个文件的巴利用法 | 专家 7（22 个文件，349 卡，657 原子） | 2026-12-13 完成，待 User 磨合 |
| E01 | 第一章 five-aggregates | 专家 0、1、2、3（专家 5、6 本章无卡；本轮不看专家 4） | 2026-12-14 完成；P-077 已决（去掉），专家 0 评估见 e01/expert0-eval.md |
| 英文清理 | 全书讲英文译法／用英文解释法义的句子（替代各章 Q-E-018） | User 回复 english-sweep-reply.md | 2026-12-15 完成：119 处（EN-A-001～119），6 项待决按推荐，附注 15.5 句已理顺；基线标签 reader-e-en |
| E02 | 第二章 six-sense-spheres | 专家 0、1、2、3（专家 5、6 本章无卡） | 2026-12-15 完成：改书 170 处，新开 P-078（暂按推荐 A，副标题不改）；基线 reader-e-en，收批标签 reader-e-e02 |
| E03 | 第三章 three-characteristics | 专家 0、1、2、3（专家 5、6 本章无卡） | 2026-12-15 完成：改书 157 处，有采纳率 90.3%，新开 P-079（暂按推荐 A，脚注〔102〕不改）；基线 reader-e-e02，收批标签 reader-e-e03 |
| E04 | 第四章 dependent-origination | 专家 0、1、2、3（专家 5、6 本章无卡） | 2026-12-15 完成：改书 287 处，有采纳率 83.0%，无新待决，新入队 Q-E-026、Q-E-027；基线 reader-e-e03，收批标签 reader-e-e04 |
| pre-E05 | User 2026-12-15 事项 | — | 2026-12-15 完成：P-078 已决（认知和体验世间的途径）、可知对象、sp2-ch02-016、经文括号新规全书 98 处与 T40-10 改写，共 102 处；新开 P-080、P-081 |
| E05 | 第五章 law-of-kamma | 专家 0、1、2、3、5、6 | 2026-12-16 完成：改书 425 处（另生命的历程章 1 处），有采纳率 94.0%，新开 P-082（冻结标题两处、冻结出处一处）、P-083（经文「业的主人」），新入队 Q-E-028；基线 reader-e-pre05，收批标签 reader-e-e05 |
| E06 | 第六章 nibbana-supreme-peace | 专家 0、1、2、3、5、6 | 2026-12-16 完成：改书 394 处，有采纳率 93.7%，新开 P-084（冻结小标题）、P-085、P-086（讲英译本的脚注，标待删除）、P-087（冻结出处 dilemma），新入队 Q-E-029～034；基线 reader-e-e05，收批标签 reader-e-e06 |
| E07 | 第七章 awakened-beings | 专家 0、1、2、3、5、6 | 2026-12-16 完成：改书 450 处，有采纳率 97.3%，无新待决，新入队 Q-E-035、Q-E-036；基线 reader-e-e06，收批标签 reader-e-e07 |
| E08 起 | 按 D 轮顺序，一章一批 | 专家 0、1、2、3、5、6 | User 2026-12-16：E05～E07 做完停下统一看，E08 等 User 放行 |

## 六、交付与节奏（沿用 D 的 User 定案）

- 2026-12-14 起项目搬进私有开发仓库 td-dev 的 `projects/bdcn/`（User 指示，便于与 AIPali 等项目统一引用链接）。只推 td-dev 的 main（`git push origin main`），始终不动公开仓库 true-dhamma.github.io，上传由 User 自己做。旧仓库 true-dhamma/bdcn 不再提交。
- 每个子批次收批就推 td-dev；review HTML 放 `rounds/reader-e/stage-2/eNN/`，不在聊天里发，User 从仓库看。
- 不等 User 审完就接着做下一批；待决记进 `pending-items-e.md`，按推荐暂行，User 后补。
- 聊天里每批只报一两行，有待决另列。
