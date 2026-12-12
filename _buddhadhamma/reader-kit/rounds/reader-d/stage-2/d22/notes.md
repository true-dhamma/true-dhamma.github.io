# D22 全书扫尾回扫（阶段二最后一批）

范围：queue-d 中标「D22 扫残」「末轮统一」「专家意见全部处理完后」的跨章项。改 9 个文件，55 条记录（D22-A-001～055），10 个队列项全部认同并改。

## 落实的队列项
- **Q-D-070 无色禅类名**（User 2026-12-12 定 A 微调）：与色界禅那对举或首次解释作「无色界禅那」，对举另一边作「色界禅那」；其余按语境作「无色禅」。calm-and-insight 首次释义 L925、对举 L180／231／1177／1225，path-factors-of-concentration L857，以及四十业处列表 L1673「四无色界禅定」→「四无色界禅那」（EN Four absorptions of the formless sphere）；「无色禅那」一律归入「无色禅」。revision-guide IMG4 术语补充加条款，词表第 924 行。无色界定、四无色定（samāpatti）不动。
- **Q-D-058 离贪**（P-036 A）：厌离、离贪、灭尽系列扫残，awakened-beings 3、happiness 2、law-of-kamma 1、path-factors-of-concentration 3（含安般十六事「观离贪」两句）。
- **Q-D-057**：calm-and-insight L617 十二缘起结语作「这就是这一整个苦蕴的生起」。
- **Q-D-056**：awakened-beings L1993 指学说去书名号、确指作「论藏」；law-of-kamma L2090。
- **Q-D-077**：awakened-beings L1682「造五无间业（ānantariya-kamma）」，拼写登记 latin-allow；happiness「欢喜」两处（不用「狂喜」）。
- **Q-D-017 负面清单**：law-of-kamma「实相」2→0；awakened-beings「按期持守布萨戒」；咒语→咒术 2 处（three-characteristics L1506 补正 D04 的 sp4-ch03-058，supernatural L613）。
- **Q-D-066 并列括注（P-043）**：比对 reader-d 所有删拉丁词的行，16 个候选，只有 four-noble-truths L73 是并列一有一无，恢复「如来（Tathāgata）」，旧放行条目加注。
- **Q-D-068**：awakened-beings L336 翻译腔句改「真正的修学本是生命自然成长的过程，符合自然法则」。
- **Q-D-001 括号内破折号**：4 处改逗号（calm L1273，three-characteristics 注 32，wise-reflection L1836 两处）。
- **Q-D-006 破折号后挂「的」**：happiness L323、L589，law-of-kamma L249、L868、L1085 改写入句。

## 已在前批完成、本批只核对
Q-D-059、061、063、064、078；Q-D-071 首次释义已在 calm-and-insight L291。

## 待决落实（User 2026-12-12 17:26）
- P-058 A：five-aggregates 附录一 h3「行蕴：思、造作」「识蕴：识、识知」（D22-A-054、055），frozen-allow 登记，revision-guide 对照表同步；D02 处置 sp2-ch01-003#2、sp4-ch01-065、069 改认同并改。
- P-059 C：两章维持「补充说明」，revision-guide 定稿栏改回；D02 处置 sp4-ch01-053 改否决。

## 调研
- Q-D-067「知识」：见 q067-zhishi.md。结论：不立统一条款，只改经文引文中的两三处，留阶段三。

## 留阶段三或冻结
- 扫尾复查剩两处：wise-reflection L1258 h3「思惟实相的视角」（冻结标题，即 Q-D-079，User 已定 A「思惟真相的视角」，阶段三连同锚点一起改）；dependent-origination L1359、L1412 图 alt「离欲」（随 Q-D-060 定稿时扫）。
Q-D-060／082（图表 alt，定稿时扫）、062（C）、065、069、073、075、076、079、080、081（B）、083～086；经文括号体例（标点 A、动词标签 A、嵌套拉丁〔〕A）。

## 检查
- frozen_check violations []；check-kramdown warning_count 0；test_frozen_check 19/19。
- 守卫：逐条核对 53 条，新文都在书中（D22-A-047 被 052 收短，正常），见 guard-report.txt。

## 工具
- reader_d_review.py 页首按 stats 里实际有的专家来源列卡数（D22 只有 queue-d），旧批次输出不变。只改页首一句文字，不涉跳转；本环境没有 playwright，未跑 review_jump_test.py。
