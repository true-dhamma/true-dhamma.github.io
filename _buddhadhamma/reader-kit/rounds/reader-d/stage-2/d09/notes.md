# D09 工作笔记（calm-and-insight.md，第八章）

## 待决
- 无。下一个编号仍为 P-044。
- P-043（并列巴利对齐）已执行：本章删去的拉丁词只有 vimutti／adhimutti 在首注后的重复裸词（10 行，已登记 latin-allow），没有并列项单侧丢注；EN 原带的并列括注（如 iddhi-pāda／citta、dukkha／anattā）一律保留。

## 词表／指南变更（spec-changes.jsonl）
- glossary 第 141 行 Devadatta：补「英文作 Ven. Devadatta 亦不加尊者」。
- glossary 新增 8 行（reader-d-d09）：paṭipassaddhi-vimutti＝寂静解脱；naya-vipassanā＝理法观；paccanīka-dhamma＝心的障碍；arūpa-dhamma＝非物质的事物／无色法；kasiṇa＝遍处（修习，不作观想）；secondary text＝次要文献；ceto-samatha／adhipaññādhamma-vipassanā＝内心止／增上慧法观；upacāra-jhāna／appanā-jhāna＝近行禅／安止禅。
- revision-guide IMG4：复数统称 four jhānas 作「四种禅那」。
- latin-allow.json：登记 D09 的 10 行拉丁改动。L192 原已有 B09 登记，另加一条 D09 登记（frozen_check 允许同行多条）；scratchpad 的 addallow.py 改为遇他轮登记时追加而不中止。

## 入队
- Q-D-069：三十七道品／集思惟全书统筹（sp2-ch08-008）。
- Q-D-070：无色禅类名五章统一（sp4-ch08-010）。
- Q-D-064：本章「尊者摩诃那伽长老」已改；状态改「部分落实」。
- sp4-ch08-009（第六章 h2 与脚注 [48]）：h2 已依 P-041 定为「禅那、灭与涅槃」；第六章 h1 实为「第六章：涅槃」，脚注 [48] 据此作「第六章“涅槃”中“禅那、灭与涅槃”一节」。

## 义理订正
- 附录四：「从第一个有分心开始，直至种姓心……欲界速行心」。依阿毗达摩心路，有分与意门转向不属速行；改为「从预备（或近行）直至种姓」，并加〔译者注〕说明英文原文。泰文原书此处为图，OCR 本缺失，未能对勘文字。

## 据巴利改正的误译
- DN 28 圣神通：EN「看作可爱且不令人厌恶」，巴利 appaṭikūlasaññī 只是「不厌想」，删「可爱」。
- SN 22.59：巴利作 rūpaṁ／vedanā…，非 khandha；下段「受蕴……识蕴」统一作「受……识」。
- dhamma-vavatthāna 作「抉择诸法」（原「思惟佛法」）；paṭiccasamuppanna 作「依缘而生」（原「缘起」）。
- 附录二「运用正思惟」改「如理作意」（EN wise reflection）。
- 附录六 Vism. 705 acittaka：「无意识地」改「以无心识活动的状态」。
- AN 9.41 yaṁnūnāhaṁ：「让我进入」改「我何不进入」；paccaññāsiṁ「声称」改「自称」。
- SN 35.79 ekadhamma：「一种东西」改「一法」。

## 否决或部分采纳
- sp2-ch08-031、sp2-ch08-006#2（否决）：paṭipassaddhi 维持「寂静解脱」，与第六章「寂静灭」一致。
- sp2-ch08-048、sp2-ch08-006#3（部分）：naya-vipassanā 作「理法观」，不取「归纳观」（后者留在脚注 [137] 转述髻智比丘英译）。
- sp4-ch08-062（部分）：不把「色」改「色蕴」，反向把下段「受蕴…识蕴」改「受…识」。
- sp4-ch08-059（部分）：〔呼吸念〕改〔入出息念〕；mahapphalo「大果报」依词表保留。
- sp2-ch08-003#4（部分）：附录前段专指世间神通，作「神通（abhiññā）」，保留原有巴利。
- sp2-ch08-041、sp4-ch08-061（认同不改）：P-043，不删 EN 原带的并列巴利。

## 工具
- reader_d_stats.py 的 EST_PAT 新增 D09 键：「果报」「神通」「成就」「句号后附注括号」。原有键不变。

## N1 复读
- 复读改动较大的段落后补两处（r30、r31）：L21「增长的智称为智」改「增长的知称为智」；L15、L147 去冗余引号。

## 检查
- frozen 0；test_frozen_check 14/14；kramdown 脚注 2120/2120，0 警告；list patterns 0；标点三脚本本章无报。
- wenyan：「则」「亦」已改；其余命中为「投生于」「慧解脱者」等常规用法。
- sentence guard 1 条（去引号的短锚点，无害）。guard 报警 66：B 类为被后续记录覆盖的旧记录；C 类为扫尾短锚点（参见冒号、引号），均已登记。
- review 跳转实测通过（跳转、上一条／下一条、返回、Esc）。

## User 审后修订（2026-12-11）

依 P-044～P-048 落实，记录 D09-A-317～324（applied.jsonl）：
- P-044：L379 注「近行禅那／安止禅那」（318）。
- P-045：L110「“不动”」「“非暂时”」加引号（317）；词表补解脱族。
- P-046 B：tadaṅga 族正名改「对治」：本章 L182（319），nibbana-supreme-peace L647、L656、注 72（321～323）。
- P-047：naya-vipassanā「理趣观」（324）。
- P-048：L597 SN 54.8「安般念之定」，删〔入出息念〕（320）。
此后核对 TH 先用 EN 定位，再查泰文原版 PDF（workspace/source/thai/Buddhadhamma-TH.pdf）。
