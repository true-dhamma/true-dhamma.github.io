# Reader-D 跨章队列（queue-d）

**2026-12-11 重置（User 决定）**：书稿回退到 `f38670f` 后，阶段二从 D05 重做。本队列只保留 A 节（阶段一已批准、规范已改、书稿尚需全书落实的项）与 C 节（不重开清单）；B／D 节（专家0 分章线索）及 E–I 节（旧各批处理状态）、Q-D-045–055 一律不再沿用，原文见 `rounds/reader-d/_archive-2026-12-11/queue-d.md`。A 节各项状态重置为「待各章落实」，每批做到相关章节时在本文件末尾「处理记录」登记。

编号：Q-D-xxx，与待决 P-xxx、专家意见号分开。旧号 Q-D-019–055 已存档，**不复用**；新增从 **Q-D-056** 起。

入队规则（workflow-d 第四节）：
- 专家卡片类型为 `[跨章待决]` 的，判断成立即入队，写明来源编号。
- 本批判断为跨章、需全书统一的修改，本批只改本章，其他章的同类修改入队，写清计划。
- 队列项不等于待决：拿不准、需 User 拍板的，入 `pending-items.md`。

## t139u 定案备忘（阶段一批准；不改旧队列编号含义）

- **D-A**：Namassamāno sambuddho→sambuddhaṁ 归**第二级**（偈颂格位，非字母笔误）。本阶段不改该偈。
- **D-B**：asmimāna 主目「“我是”之慢」；行文可用「我是之慢」。不新开 P。
- **D-C**：维持 nav.md 短名「佛法」（无书名号）；不改 nav、不改 yml。
- 阶段二 D01 已完成应用遍与 N 校；其余子批次待续。

## A. 阶段一规范更新后须全书落实的项（规范已拟改，书稿未改）

| ID | 书稿范围 | 问题摘要 | 计划 | 来源 |
|---|---|---|---|---|
| Q-D-001 | 全书 | 括注体例按阶段一新 R12-6/T40-1：短括注≤15字可留；禁括号内破折号；禁句号外尾巴；超限移正文 | 各章随专家意见核改；D22 扫残留 | user-request 2.1；专家0 多章 |
| Q-D-002 | 全书 | 取消「同章巴利不复注」硬限后：删紧邻无辨义机械复注；同一套法数内按收窄后的 T40-11 对称 | 各章处理裸巴利／不对称；latin 四类登记 | user-request 3.1 |
| Q-D-003 | 全书 | 等号统一半角且两侧空格；禁全角、粘连、分号紧贴等号 | 各章顺带；脚本放行合规「 = 」（批准后） | user-request 2.3 |
| Q-D-004 | 全书 | 斜杠四类边界 | 各章；修错例所及正文 | user-request 2.4 |
| Q-D-005 | 全书 | 并列引号三刀切 | 重点 Ch.2/3/4/10/11 | user-request 2.4 |
| Q-D-006 | 全书 | 破折号按句限额；标题不用双破折号；双破折号后不挂「的」 | Ch.1 等标题走解冻规则 | user-request 2.4 |
| Q-D-007 | 全书 | 「参见」类不加冒号；附注引用置句末标点前；脚注双向互核 | 重点 Ch.6/9/13/14/19 | user-request 2.5 |
| Q-D-008 | 全书 | 敬称：尊者前置；比丘/长老/大长老/阿阇梨后置；禁双叠；提婆达多等不加尊者 | 正文+书目+前言 | user-request 3.3 |
| Q-D-009 | 全书 | nirodha→灭/止息；寂灭专留 nibbuta/vūpasama；保留偈「其止息是究竟之乐」 | 各章扫；明确作废 v3「其他地方一般用寂灭」 | user-request 5.2(4) |
| Q-D-010 | 全书 | kāma-guṇa：五欲境／五欲分工；禁五欲功德等 | 重点 Ch.10/11 | user-request 5.2(1) |
| Q-D-011 | 第九章 | supernatural 泛称→超自然现象；章名不动；重写附注9.1 | D10（**已落实**，见 F 节）；alt 入勘误队列 | user-request 5.2(7) |
| Q-D-012 | 全书 | samādhi 四分：定／定学／定力／禅定 | 重点 Ch.4/12/18 | user-request 5.2(9) |
| Q-D-013 | 全书相关 | 典籍书名体例与 G6 纠偏 | abbreviations + 各章 | user-request 5.2(8) |
| Q-D-014 | 全书 | 十福业事「…之福德」 | 相关章 | user-request 5.2(5) |
| Q-D-015 | 导论、作者后记 | 英译者第一人称还原（严格限定范围） | D01、D21 | user-request 4.1 |
| Q-D-016 | 全书脚注 | 保号改写；禁改脚注总数 | 各章 | user-request 4.1；6.2(5) |
| Q-D-017 | 全书 | 禁机械「靠」；负面清单词 | 重点 Ch.12/16/19 | user-request 4.3 |
| Q-D-018 | 全书词表落实 | pali-auto 抢救后定名；asmimāna、Sīvaka、abhiññā 等 | 各章；词表待批准后改 | user-request 5.1–5.3 |

## C. 明确不入队／已否决（对照 user-request 6.2）

1. 恢复「诸比丘」——否决，维持「比丘们」。
2. cittakkhaṇa 改回「心刹那」——否决，维持「心识刹那」。
3. 改名「无取般涅槃」——否决；仅加夹注。
4. 改《第九章：神通与天人》章名——否决。
5. 删除脚注或改脚注总数——否决。
6. 全盘推翻 RB01-1 或无休止重开敬称摇摆——否决；敬称按 3.3 一次落实。

---

## E. 阶段二新增（2026-12-11 起）

| ID | 文件／范围 | 问题 | 计划 | 来源 | 状态 |
|---|---|---|---|---|---|
| Q-D-056 | awakened-beings 2、calm-and-insight 4、law-of-kamma 2、six-sense-spheres 7、path-factors-of-concentration 4、the-buddhist-teachings-on-desire 2（共 21） | 「《阿毗达摩》」指学说或论藏体系时不加书名号（notation-04 #3）；确指论藏时可作「论藏」 | 各章批次逐处判（书名义保留） | sp2-ch04-001（D05 本章已清零；D11 the-buddhist-teachings-on-desire 2 处已清零） | 待办 |
| Q-D-057 | 全书十二缘起结语（calm-and-insight 1 处「整个苦蕴的集起」，其他章 SN 12.x 引文回扫） | samudayo hoti 统一作「如此，这是整个苦蕴的生起」；「集」留给集谛、苦集等专称 | 各章批次落实；D22 扫残 | sp2-ch04-005 跨章待决、sp4-ch04-023 | 待办 |
| Q-D-058 | 全书 virāga（dependent-origination 4、four-noble-truths 4、happiness 2、awakened-beings 2、faith-and-confidence 1 等「离欲（virāga）」） | 词表 virāga＝离贪（第 773 行，t25u B09 定），但厌离→离欲→解脱系列多作「离欲」，与 nekkhamma「出离」也要分清。本章只改了 L192（离染→离贪），系列中的「离欲」未动 | **需 User 拍板**：系列是否统一「离贪」；定后全书改 | D05 自查（D05-A-144） | 已决 P-036 A：第四章已改；他章待各批 |
| Q-D-059 | dependent-origination、path-factors-of-wisdom、wise-reflection | majjhena-dhammadesanā 词表主译「中道法义」，但第四章两个 h2（revision-guide 定稿）及三章正文用「中道教法」 | **需 User 拍板**：全书统一哪一个；第四章标题属冻结项，改须解冻 | sp4-ch04-006#2 | 已决 P-037 A：第四章（含两个 h2）已改；path-factors-of-wisdom 1、wise-reflection 2 待各批 |
| Q-D-060 | 第四章两幅图 destruction-of-defilements.svg、ignorance-to-liberation.svg（及同名 jpg） | 图中文字「离欲」应随 P-036 改「离贪」；书稿 L1359、L1412 的 alt 现与图一致，暂未改 | 图片由 User 处理；图改后 alt 同步改并登记（alt 属冻结项，须 User 批准） | P-036 落实 | 待 User |
| Q-D-061 | path-factors-of-wisdom L450、L452 共 3 处「乔达摩尊者」 | 敬称「尊者」应前置（Q-D-008）；第六章 D07 已统一为「尊者乔达摩」 | 随两章批次改为「尊者乔达摩」 | D07 全局扫描 | 待落实 |
| Q-D-062 | 全书法随念六德套语（sandiṭṭhiko, akāliko, ehipassiko, opanayiko, paccattaṁ veditabbo viññūhi） | 各章译法不一（「现见的」「无时的」「来见的」等），专家建议定统一短式与逐词释义式 | 先在词表定 dhammānussati-6 统一译法（须 User 批准），再随各章批次落实 | sp2-ch06-009、sp2-ch06-008#1 | 待定译法 |
| Q-D-063 | wise-reflection L1430、1432、1434、1436 共 4 处「究竟离缚安稳」 | anuttara yogakkhema 依词表 616 作「无上的离轭安稳」；第三、七章已一致（D08 sp2-ch07-007） | 随第五章批次核巴利后改为「无上的离轭安稳」 | sp2-ch07-007 | 待落实 |
| Q-D-064 | calm-and-insight L1354「尊者摩诃那伽长老」；faith-and-confidence L642、path-factors-of-concentration L1994「长老向智」；the-supernatural-and-the-divine L791「长老山窟住帝须」 | 敬称唯一（Q-D-008）；词表 219、220、223 已于 D08 改为「摩诃那伽长老」「向智长老」「山窟住帝须长老」 | 随各章批次改（calm-and-insight 已于 D09 改；其余 3 处待各章批次） | sp2-ch07-005 | 部分落实 |
| Q-D-065 | reader-style-guide「术语安放」第 3 条（suta） | 专家4 建议：五法单字并列「信、戒、闻、施、慧」可保留单字「闻」，其余语境用「多闻」；本章已按此保留 | 指南条款增补待 User 统筹时定 | sp4-ch07-005 | 待落实 |
| Q-D-066 | D 批全部改过的段落：并列、并举、列表中巴利括注一有一无的（首例 awakened-beings D08-A-196 L1138、D08-A-197 L1140） | P-043 定案后按定案口径统一核查、对齐；D 批改过的处暂不回改 | 专家意见全部处理完后，末轮统一做；口径按 T40-11「Reader-D 放宽（P-043）」 | User 2026-12-11 | 待落实 |
| Q-D-067 | 「知识」译法调研（首例 awakened-beings L1843「圣弟子的知识总是有益的……与圣法的知识保持一致」，及本章脚注中的「知识」） | 指世间学问时用「知识」没问题；指 suta（所闻）或对圣法的了解时，读来别扭。拟查 TH 原词，按语境分「学识／所学／所闻／对……的认识」 | 调研后出建议，再定是否立条 | User 2026-12-11 | 待调研 |
| Q-D-068 | 翻译腔句：awakened-beings L336「最重要的是，真正的修学本身是一个自然培育生命的过程」（EN E152 a true study or training entails a natural process of developing one's life） | 专家未提；拟改「最重要的是，真正的修学本是生命自然成长的过程」一类，对照 TH 定稿 | 专家意见全部处理完后，与同类句一并处理 | User 2026-12-11 | 待落实 |
| Q-D-069 | 全书 bodhipakkhiya-dhamma（现作「三十七道品」，13 处）与 kalāpa-sammasana（本章作「集思惟」） | 专家2 建议首见括注「又译三十七菩提分法」或全书改译；集思惟待跨章检索后定。本章暂保留 | 全书统筹时定；如需改词表主译，按待决格式报 User | sp2-ch08-008 | 待落实 |
| Q-D-070 | 无色禅类名：calm-and-insight 21 处、awakened-beings 8、happiness 8、path-factors-of-concentration 6、nibbana-supreme-peace 2 混用「无色界禅那／无色禅那／无色界禅／无色禅」 | 专家4 建议：与色界禅那对举或首次释义作「无色界禅那」，其余统一「无色禅」。牵涉五章，本批未动 | 随相关章批次或末轮统一扫；需先补 IMG4 类名条款 | sp4-ch08-010 | 待落实 |
| Q-D-071 | ānāpānasati 名称：安般念（全书 52 处）为主，词表第 79 行作「安般念（入出息念）」；另有「入出息念」2 处（calm-and-insight L291 等）、「出入息念」1 处（path-factors-of-concentration L1655 列表） | 统一为「安般念」，首现附「入出息念」；「出入息念」改「安般念」；ānāpānasati-samādhi 按语境作「安般念之定」或「由安般念而得的定」，禁「安般念定」（P-048）。path-factors-of-concentration 约 10 处「安般念定」随该章批次逐句改 | 末轮统一扫；calm-and-insight L597 漏「定」及「安般念定」写法另见 P-048 | User 审 D09（User 2026-12-11：ok） | 待落实 |
| Q-D-072 | cetasika／manosaṅkhāra／citta-saṅkhāra 混译「心行」：第九章 DN 11 cetasika 已改「心所」、DN 28 manosaṅkhārā 已改「意行」 | 他章引 DN 11、DN 28、AN 3.60 记心神变段落时同查：cetasika 作心所，manosaṅkhāra 作意行，citta-saṅkhāra（安般念语境）作心行 | 随相关章批次 | D10 sp2-ch09-007 |
| Q-D-073 | Numerical Discourses of the Buddha 中文书名：现统一作《佛陀的数字论述》（bibliography.md、happiness.md、第九章注 108） | 专家4（sp4-ch09-007）认为「数字论述」仍是直译，建议全书另定（如《佛陀的增一开示》）。牵涉参考书目，本批只做统一 | 末轮或参考书目批次统一定名 | D10 sp4-ch09-007 |
| Q-D-074 | mental illness／mental problems 译法：four-noble-truths 有「精神问题」5 处 | 按词表 reader-d-d11 新行处理：佛法心境作「心的疾病」，与压力焦虑并列作「心理疾病」，mental problems 作「心理困扰」，「精神问题」全部改掉；law-of-kamma「精神疾病」1 处属临床语境，保留 | 随 four-noble-truths 批次 | D11 sp2-ch10-003 |
| Q-D-075 | 出处缩写漏点：SA II.（本章注 2）、MA I.（awakened-beings）、AA IV.（nibbana-supreme-peace）各 1 处，EN 原版同样漏点 | 属冻结出处；需 User 同意后以 refs 白名单统一补作「SA. II.」等 | 末轮出处统一 | D11 sp2-ch10-068 |
| Q-D-076 | happiness Dhp 98 引文（L2310）巴利偈下还留着一行重复的古译「（若在村或林，平地或丘陵，阿罗汉住处，彼地甚可乐。）」 | 专家2（sp2-ch11-068#1）建议删去，只留主译与巴利。删整行会改变行数与引用块结构，frozen_check 不允许，本批未删 | User 2026-12-11 特批：已删（D12-A-675），frozen-allow 新增 kind=line_delete 登记 | D12 sp2-ch11-068#1 | 已落实 |
| Q-D-077 | 跨章术语残余：awakened-beings「五逆重罪（anantariya-kamma）」拼写应作 ānantariya-kamma（词表 D06、VRI）；path-factors-of-concentration L1180 喜觉支释义含「狂喜」（词表 pīti 行 D12 新补：释义不用「狂喜」「妙乐」）；Nandana 本章作「欢乐园」、three-characteristics 作「欢喜园」2 处 | 拼写改动需登记 latin-allow；「狂喜」按词表新备注删去或改「欢喜」；Nandana 全书统一（建议「欢喜园」，入词表） | 随相关章批次 | D12 sp2-ch11-023、sp2-ch11-030#2 | 待落实 |
| Q-D-078 | 书名 Rūpasiddhi（Padarūpasiddhi，佛陀比耶长老著巴利文法书）：bibliography L228 作《成就色论》（Rūpasiddhipakaraṇa），把 rūpa（词形）误作「色」；第十二章注 12.2 已作《词形成就》（Rūpasiddhi） | 书目改作《词形成就论》（Rūpasiddhipakaraṇa），与第十二章对齐；不改巴利 | D22（书目） | User D13 审 | 待落实 |
| Q-D-079 | wise-reflection h3「思惟实相的视角」（EN Reflecting on Perspectives of Truth）：「实相」在负面清单内，本章其余「实相」已清 | 专家2（sp2-ch15-007）建议解冻改「思惟真相的视角」；标题冻结，本批不改 | 阶段三会审（与其他冻结标题一并） | D16 sp2-ch15-007 |
| Q-D-080 | 经文引文括号体例：译者补入的说话人标签与补充语用〔〕（标点在括号内），解释经文已有内容用（）（User 2026-12-12 设想，未实勘） | 先观察积攒实例，记在 `rounds/reader-d/bracket-notes.md`；有把握后出规范草案交 User；批准后全书统一改。与 T40-10／RC-3 的关系、标点归属的差异见该文件 | 观察中；草案另报 | User 2026-12-12 |

## F. 处理记录

| 批次 | 队列项 | 本章落实情况 |
|---|---|---|
| D05 | Q-D-005 并列引号 | sp4-ch04-001 13 项＋同段 2 处去引号；其余约 70 处逐条判留（单字术语、命名句、英译词、脚注词头） |
| D05 | Q-D-006 破折号 | 本章新改动一律不用破折号；sp4-014、027 等去掉成对破折号 |
| D05 | Q-D-007 参见类冒号 | 本章 20 处清零（sp2-002、sp4-002） |
| D05 | Q-D-009 nirodha | L192 nirodho「寂灭」→「止息」 |
| D05 | Q-D-012 samādhi 四分 | 逐处查过：本章「禅定」（L1430、1446、1467、1497、2413、2434、2440）都在戒行／禅定／智慧三学同层对举框架内，词表允许；单字名相处已作「定」（L1325）。未改 |
| D05 | Q-D-017 机械「靠」／负面清单 | 「靠」8 处（L161 靠种子、L2104 靠推理等）都是自然用法，不是「通过」的机械替换，未改；负面清单「实相」4 处、「训练」2 处已改（sp4-019、sp2-051、sp4-031#10） |
| D07 | Q-D-007 参见类冒号 | 本章「参见：」16 处清零，「请参见」归并为「参见」；cf. 作「对照」 |
| D07 | Q-D-008 敬称 | 「乔达摩尊者」4 处改「尊者乔达摩」；第十四章 3 处入 Q-D-061 |
| D07 | Q-D-009 nirodha | 对应 nirodha 的「寂灭」全改（Iti 2.22、Ud 3.10 等）；余 5 处对应 nibbuta／vūpasama 保留；h2 待决 P-041 |
| D07 | Q-D-017 机械「靠」／负面清单 | 「凭」37→3（余为自然用法）；「实相」9→1、「声称」15→2、「精神成就」5→1（h3 待决 P-042） |
| D08 | Q-D-007 参见类冒号 | 「参见：」43→0、「对照：」19→2（余 2 处为正文「相对照：」引出下文，非出处）；「另参阅」→「另参见」；「与…比较」→「对照」 |
| D08 | Q-D-012 samādhi 四分 | 三学双字并列作「定力」，单字名相作「定」；「禅定」12→0 |
| D08 | Q-D-017 机械「靠」／负面清单 | 「凭」61→3、「实相」8→0、「声称」6→0、「训练」35→0、「地球」4→0；citta 误作「心识」10→0 |
| D08 | Q-D-008 敬称 | 本章「尊者阿地目多长老」改「阿地目多长老」；他章 4 处入 Q-D-064 |
| D09 | Q-D-064 敬称 | calm-and-insight 脚注 [98]「尊者摩诃那伽长老」改「摩诃那伽长老」；新增 Q-D-069、Q-D-070 |
| D10 | Q-D-011 supernatural | 泛称改「超自然现象／超自然力量」（导论、附注 9.1 重写、正文、附录三、注 53／55 等）；确指 iddhi、abhiññā 保留「神通」；h1 与附录三 h2 不动；词表 supernatural 行重写。alt 未动，留勘误队列 |
| D10 | Q-D-064 敬称 | 注 41「长老山窟住帝须」改「山窟住帝须长老」；「尊者提婆达多」2 处去「尊者」 |
| D11 | Q-D-056《阿毗达摩》 | 本章 2 处指学说，去书名号；本章清零 |
| D11 | Q-D-010 kāma-guṇa | 本章 4 处统一作「五欲境」（L360 补「境」） |
| D11 | 新增 | Q-D-074（mental 词族，four-noble-truths「精神问题」5 处）、Q-D-075（出处缩写漏点 3 处） |
| D11 审后 | 列表编号（User 特批） | 全书「1. 1. 1.」伪编号 46 个列表 199 处改连续编号（LR-A-001～200）；frozen_check 起覆盖引用块内列表 |
| D12 | Q-D-073《佛陀的数字论述》 | 本章附注 11.3 书名补副题作《佛陀的数字论述：〈增支部〉英译》，与 wise-reflection 一致；专家4（sp4-ch11-007）再提改名，并入 Q-D-073 末轮定 |
| D12 | Q-D-010 kāma-guṇa | MN 75 经引「五种欲功德」「五种天人妙欲」改「五欲」「天界五欲」 |
| D12 | 新增 | Q-D-076（Dhp 98 重复古译，行结构冻结）、Q-D-077（anantariya 拼写、「狂喜」、Nandana） |
| D12 审后 | Q-D-076 Dhp 98 重复古译（User 特批） | 已删 1 行；frozen_check 新增 line_delete 放行（按基线行号与原文核对），test_frozen_check 增负例，17/17 |
| D13 | Q-D-077 拼写类 | 本章 saddhā-ñāṇa-vipayutta→vippayutta（latin-allow L783）；同类正字问题继续按 T40-17(4) 二级先对勘再改 |
| D13 | 新增 | 无 |
| D14 | Q-D-062 法随念六德 | 本章 sp2-ch13-008#1、sp4-ch13-007 并入 Q-D-062，本批不单改 |
| D14 | 新增 | 无 |
| D13 补 | User 审后 | 第十二章 L13「整套原则」改「各项原则」（D13-A-277）；注 12.2 rūpa-siddhi 改书名 Rūpasiddhi（D13-A-278，latin-allow L192）；新增 Q-D-078（书目《成就色论》） |
| D15 | 新增 | 无 |
| D16 | 新增 | Q-D-079（h3「思惟实相的视角」待阶段三） |
| D16 审中 | User 2026-12-12 批准说话人标签解冻 | frozen-allow 新增 speaker_unfreeze（标签可改称呼、不得删），test_frozen_check 增两例 19/19；全书「X 尊者：」标签 3 处改「尊者 X：」（D15-A-240～242、D16-A-647）；新增 Q-D-080（括号体例，观察中） |
| D17 | 新增 | 无新入队项；Q-D-080（括号体例）补第十六章实例（bracket-notes.md） |
| D18 | 新增 | 无新入队项；Q-D-080 补第十七章实例；开 P-052（僧伽／僧团）、P-053（律名「罪」）、P-054（MN 82 诗节错位） |
