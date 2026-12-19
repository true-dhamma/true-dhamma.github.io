### 宏观总览（专家7-ch06-涅槃-nibbana-supreme-peace.md）

本章（正文、附注、附录及 123 条脚注）的巴利语使用整体质量很高，先前各轮巴利专审（如 `E00` 对附注 6.2、脚注 `[6]` 复合词锚定及涅槃异名索引表体例的确认）已在大部分语境落实到位：全章已无“巴利（中文）”译义倒装、无 `（= 巴利）` 括注，普通巴利词汇均已小写，人名地名及多数经名均已依表译出，中巴混排空格、全角括号与经文引文内的 `（）`/`〔〕` 分工也基本符合 `T40-10` 与 `T40-18` 规范。

本章目前仍存在五类集中于巴利呈现与配套标点的可优化问题：第一，`附注 6.3` 中有一处悬空裸巴利书名 `Dhammavicāraṇa` 未译出中文书名《法审视》，且该书名尚未收入词表与指南书名表；第二，正文与脚注中尚有 4 处同层对举／等式存在单边漏注巴利，按 `T40-11` 与 `T40-18` 第 11 款应做对称补注；第三，正文有 4 处普通术语在“中文（巴利）”结构中仍残存英文斜体转来的冗余引号（`T40-16` 第 3 款／`P-070`），且 `涅槃与自我` 一节内 `（saṅkhāra、saṅkhata-dhamma）` 等纯巴利并列未与同节前文统一改用“或”（`T40-14`）；第四，`附注 6.2` 与 `脚注 [38]` 共 5 处存在“巴利括注＋出处括注”相邻（`）（`），违背 `P-073` 规定；第五，`附录三` 末段存在段内改用中文后突然跳回裸巴利标本（`P-068`）、`脚注 [8]` 存在括注内 `，即 bare_pali` 结构、以及 `脚注 [73]` 存在无中文的独立互训短句（`A = B。`）造成阅读微卡顿。以下卡片按全局与规范修订、再按“正文 → 附注 → 附录 → 脚注”顺序给出唯一终稿方案，凡涉及拉丁词形增删或位移处，均须同步登记 `tools/latin-allow.json`（或 `latin-allow-e.json`）。

---

#### [词表/指南修订] `sp7-ch06-001` | `P0` | 目标：`glossary-final.csv`（title）及 `revision-guide.md`（G6 书名表）
* **问题分析**：本书第三章附录三（见 `reader-style-guide.md` 第 24 条、`glossary-final.csv` `āhārapariyeṭṭhi-dukkha` 行）已将帕·瓦吉拉那那瓦洛罗沙著 *Dhammavicāraṇa* 定译为《法审视》，但 `glossary-final.csv` 的 `title` 类与 `revision-guide.md` G6 书名表均未收录该书名，致使第六章 `附注 6.3` 中 `Dhammavicāraṇa` 仍以悬空裸拉丁词形式出现，既违反 `T40-18` 第 1–2 款中文领头方向，也容易导致跨章译名脱节。
* **建议修订**：在 `glossary-final.csv` 中新增 `title` 条目：`Dhammavicāraṇa` → `《法审视》（Dhammavicāraṇa）`；同步在 `revision-guide.md` G6 书名表中增补 `Dhammavicāraṇa | 《法审视》`。更新范围：**全书更新**。

#### [定点改] `sp7-ch06-002` | `P1` | 位置：苦的止息 / 简略式 / 末段
* **原文**：`人由此战胜了生命中的种种问题，生活中再无愁、悲等，拥有真正的安乐，这就称为证得明（vijjā）、解脱（vimutti）、清净（visuddhi）、寂静（santi）或涅槃，是人所应获得的最高利益，不枉此生。`
* **改为**：`人由此战胜了生命中的种种问题，生活中再无愁、悲等，拥有真正的安乐，这就称为证得明（vijjā）、解脱（vimutti）、清净（visuddhi）、寂静（santi）或涅槃（nibbāna），是人所应获得的最高利益，不枉此生。`
* **理由**：同一并列序列中前四项均带巴利括注，仅末项“涅槃”漏注；依据 `T40-11` 与 `T40-18` 第 11 款“对称补注”补齐 `（nibbāna）`。属 `T40-17` 第⑤类免请示补注，实施时按 `why: "T40-18-补"` 登记 `latin-allow`。

#### [批量清单] `sp7-ch06-003` | `P1` | 批量主题：依据 `T40-16` 第 3 款与 `P-070`，去除一般名词术语及“称为 X（pali）”命名句中带巴利括注时的冗余引号（正文共 4 处）
1. `[涅槃界 / 第 1 段]` `《如是语》（Itivuttaka）中广为人知的涅槃划分是两种“涅槃界”（nibbāna-dhātu）：[38]` → `《如是语》（Itivuttaka）中广为人知的涅槃划分是两种涅槃界（nibbāna-dhātu）：[38]`
2. `[禅那、灭与涅槃 / 第 2 段]` `例如，佛陀将四色界禅那、四无色界禅那和“想受灭”（saññāvedayita-nirodha）[67]中的每一种，或称为“对治涅槃”（tadaṅga-nibbāna，又称彼分涅槃），即以对治之法而得的涅槃，也就是暂时的涅槃；或称为“现法涅槃”（diṭṭhadhamma-nibbāna）；或称为“现见涅槃”（sandiṭṭhika-nibbāna）。[68]` → `例如，佛陀将四色界禅那、四无色界禅那和想受灭（saññāvedayita-nirodha）[67]中的每一种，或称为对治涅槃（tadaṅga-nibbāna，又称彼分涅槃），即以对治之法而得的涅槃，也就是暂时的涅槃；或称为现法涅槃（diṭṭhadhamma-nibbāna）；或称为现见涅槃（sandiṭṭhika-nibbāna）。[68]`
3. `[关于涅槃的常见误解 / 增上慢 / 第 3 段]` `他们可能会体验到“观智之乐”（vipassanā-sukha），而把它误认为是涅槃，其实在修观的分类中，这种乐被归为一种观的染污（upakkilesa）。` → `他们可能会体验到观智之乐（vipassanā-sukha），而把它误认为是涅槃，其实在修观的分类中，这种乐被归为一种观的染污（upakkilesa）。`
4. `[争议点 / 涅槃与自我 / “第五，佛法明确指出……”段]` `第五，佛法明确指出，相信或执取自我观念是一种烦恼（kilesa）——一种“执取”（upādāna），即执着、不正确地依附。` → `第五，佛法明确指出，相信或执取自我观念是一种烦恼（kilesa）——一种执取（upādāna），即执着、不正确地依附。`
* **理由**：依 `T40-16` 第 3 款与 `P-070`，一般中文名词后有巴利括注时默认去引号，只是给事物命名的“称为 X（pali）”亦去引号（如第 2 处与紧随其后的经文“现法涅槃”“对治涅槃”体例保持一致；第 4 处“一种执取（upādāna）”与并列的“一种烦恼（kilesa）”对齐，同句后文元语言用法 `术语“我语取”（attavādupādāna）` 仍按 `P-070` 保留引号）。

#### [定点改] `sp7-ch06-004` | `P1` | 位置：无我和涅槃 / 末段
* **原文**：`最后，当代佛教徒普遍在伦理意义上使用与自我（attā）和无我相关的表达。`
* **改为**：`最后，当代佛教徒普遍在伦理意义上使用与自我（attā）和无我（anattā）相关的表达。`
* **理由**：同句对举“自我（attā）和无我”中仅单边带巴利括注，依据 `T40-11` 与 `T40-18` 第 11 款“对称补注”补齐 `（anattā）`。属 `T40-17` 第⑤类免请示补注，实施时按 `why: "T40-18-补"` 登记 `latin-allow`。

#### [定点改] `sp7-ch06-005` | `P1` | 位置：争议点 / 涅槃与自我 / “首先，所有存在的现象……”段
* **原文**：`就有为法（saṅkhāra、saṅkhata-dhamma）而言，它们依其因缘而存在。而涅槃是无为法（visaṅkhāra、asaṅkhata-dhamma）。`
* **改为**：`就有为法（saṅkhāra 或 saṅkhata-dhamma）而言，它们依其因缘而存在。而涅槃是无为法（visaṅkhāra 或 asaṅkhata-dhamma）。`
* **理由**：同一概念两个等价巴利异名在括号内并列时，依 `T40-14` 应使用左右加半角空格的“或”，不用顿号；且同节前文已写作 `一切有为法（saṅkhāra 或 saṅkhata-dhamma）`，改后节内一致。拉丁词形不变，按 `T40-17` 登记 `latin-allow`。

#### [定点改] `sp7-ch06-006` | `P1` | 位置：争议点 / 涅槃与自我 / “有些人误解了自我与无我……”段
* **原文**：`有些人误解了自我与无我（anattā）这个主题，并开始思考，例如，他们自己是否存在。`
* **改为**：`有些人误解了自我（attā）与无我（anattā）这个主题，并开始思考，例如，他们自己是否存在。`
* **理由**：同句对举“自我与无我（anattā）”中仅单边带巴利括注，依据 `T40-11` 与 `T40-18` 第 11 款“对称补注”补齐 `（attā）`。属 `T40-17` 第⑤类免请示补注，实施时按 `why: "T40-18-补"` 登记 `latin-allow`。

#### [批量清单] `sp7-ch06-007` | `P1` | 批量主题：依据 `P-073`（`T40-1`），消除 `附注 6.2` 中巴利括注与文献出处括注相邻的 `）（` 结构（共 4 处，保留原链接与属性不变）
1. `[附注 6.2 / 第 1 项]` `→ 老死（jarāmaraṇa） + 愁（soka）……恼（upāyāsa）（例如 [SN 12.1 / S ii 1-2](https://aipali.true-dhamma.com/sutta/sn/vagga-2-nidana/samyutta-12-nidana/sn-12-01-10-buddha/#1-sn-121-法说经-paṭiccasamuppādasutta){: target="_blank" rel="noopener"}）。` → `→ 老死（jarāmaraṇa） + 愁（soka）……恼（upāyāsa），例如 [SN 12.1 / S ii 1-2](https://aipali.true-dhamma.com/sutta/sn/vagga-2-nidana/samyutta-12-nidana/sn-12-01-10-buddha/#1-sn-121-法说经-paṭiccasamuppādasutta){: target="_blank" rel="noopener"}。`
2. `[附注 6.2 / 第 2 项]` `← 行（saṅkhāra） ← 无明（avijjā）（[MN 38 / M i 261-262](https://aipali.true-dhamma.com/sutta/mn/pannasa-1-mula/vagga-04-mahayamaka/mn-038-mahatanhasankhaya/){: target="_blank" rel="noopener"}）。` → `← 行（saṅkhāra） ← 无明（avijjā），见 [MN 38 / M i 261-262](https://aipali.true-dhamma.com/sutta/mn/pannasa-1-mula/vagga-04-mahayamaka/mn-038-mahatanhasankhaya/){: target="_blank" rel="noopener"}。`
3. `[附注 6.2 / 第 3 项]` `← 行（saṅkhāra） ← 无明（avijjā）（[SN 12.11 / S ii 11-12](https://aipali.true-dhamma.com/sutta/sn/vagga-2-nidana/samyutta-12-nidana/sn-12-11-20-ahara/#1-sn-1211-食经-āhārasutta){: target="_blank" rel="noopener"}）。` → `← 行（saṅkhāra） ← 无明（avijjā），见 [SN 12.11 / S ii 11-12](https://aipali.true-dhamma.com/sutta/sn/vagga-2-nidana/samyutta-12-nidana/sn-12-11-20-ahara/#1-sn-1211-食经-āhārasutta){: target="_blank" rel="noopener"}。`
4. `[附注 6.2 / 第 4 项]` `→ 老死（jarāmaraṇa） + 愁（soka）……恼（upāyāsa）（[MN 38 / M i 266](https://aipali.true-dhamma.com/sutta/mn/pannasa-1-mula/vagga-04-mahayamaka/mn-038-mahatanhasankhaya/){: target="_blank" rel="noopener"}）。` → `→ 老死（jarāmaraṇa） + 愁（soka）……恼（upāyāsa），见 [MN 38 / M i 266](https://aipali.true-dhamma.com/sutta/mn/pannasa-1-mula/vagga-04-mahayamaka/mn-038-mahatanhasankhaya/){: target="_blank" rel="noopener"}。`
* **理由**：依 `T40-1`（`P-073`），两个括号不得直接相邻，“（pali）（例如：……）”的第二个括号应改写为“，例如……”或“，见……”。各处原有经号、URL 与链接属性原样保留不动。

#### [定点改] `sp7-ch06-008` | `P0` | 位置：附注 6.3 / 无序列表第 3 项
* **原文**：`脱离“穿透之箭”：载于颂德·帕·摩诃萨摩纳·昭·功·帕耶·瓦吉拉那那瓦洛罗沙（Somdet Phra Mahāsamaṇa Chao Krom Phraya Vajirañāṇavarorasa；Mahāmakuta University Press, 1958, p. 55）所著的 Dhammavicāraṇa 中。`
* **改为**：`脱离“穿透之箭”：载于颂德·帕·摩诃萨摩纳·昭·功·帕耶·瓦吉拉那那瓦洛罗沙（Somdet Phra Mahāsamaṇa Chao Krom Phraya Vajirañāṇavarorasa；Mahāmakuta University Press, 1958, p. 55）所著的《法审视》（Dhammavicāraṇa）中。`
* **理由**：`Dhammavicāraṇa` 为泰国王僧著作书名，悬空裸露导致中文读者无法识别。依 `T40-18` 第 1–2、12 款及全书既定译名《法审视》（见第三章附录三、词表 `āhārapariyeṭṭhi-dukkha` 行），采用“中文《书名》（原名）”格式。属 `T40-17` 第⑤类（`why: "T40-18"`），实施时登记 `latin-allow`。

#### [定点改] `sp7-ch06-009` | `P1` | 位置：附录三：最后心 / 末段
* **原文**：`请注意，在许多泰文字母版三藏中，carima-citta 和 carima-viññāṇa 被印作前心（purima-citta）和前识（purima-viññāṇa）。[115]`
* **改为**：`请注意，在许多泰文字母版三藏中，最后心（carima-citta）和最后识（carima-viññāṇa）被印作前心（purima-citta）和前识（purima-viññāṇa）。[115]`
* **理由**：本段首句先出 S1 锚点后已转用纯中文“最后心”，依 `T40-18` 第 7 款（`P-068`），同段改用中文后再讲词时宜再用一次 S1，不突然换回裸巴利标本；且改后与句中右项“前心（purima-citta）和前识（purima-viññāṇa）”形成对称（`T40-11`／`T40-18` 第 9 款），读起来也更清晰。

#### [定点改] `sp7-ch06-010` | `P1` | 位置：脚注 `[8]`
* **原文**：`这与把法的第一种特质“善说”（svākkhāto）解释为教导（后来称为应学习的法，即 pariyatti-dhamma）是一致的。`
* **改为**：`这与把法的第一种特质“善说”（svākkhāto）解释为教导（后来称为应学习的法〔pariyatti-dhamma〕）是一致的。`
* **理由**：外层圆括号内出现“，即 裸巴利”属于变相倒装／等号式用法（`T40-18` 第 1、10 款）；脚注一般行文按 `1.5` 规范改作“中文〔巴利〕”嵌入外层圆括号内，既保住中文领头与原有括注结构，又避免同形括号嵌套。

#### [定点改] `sp7-ch06-011` | `P1` | 位置：脚注 `[38]`
* **原文**：`并提出了另一种划分，即从特质着眼的表述：空性涅槃（suññata-nibbāna）、无相涅槃（animitta-nibbāna）和无愿涅槃（appaṇihita-nibbāna）（参见 Rūpaparicchedo, Nibbānabhedo）。`
* **改为**：`并提出了另一种划分，即从特质着眼的表述：空性涅槃（suññata-nibbāna）、无相涅槃（animitta-nibbāna）和无愿涅槃（appaṇihita-nibbāna），参见 Rūpaparicchedo, Nibbānabhedo。`
* **理由**：依 `T40-1`（`P-073`），两个括号不得直接相邻；将第二个括号外移并保留原有出处引导词“参见”（`R14-2`、`T40-8`），句法顺畅。

#### [定点改] `sp7-ch06-012` | `P1` | 位置：脚注 `[64]`
* **原文**：`VismṬ.（Paṭhamo Bhāgo, Cha-anussatiniddesavaṇṇanā, Dhammānussatikathāvaṇṇanā）将有余依涅槃（sa-upādisesa-nibbāna）等同于阿罗汉果（arahatta-phala），并将无余依涅槃（anupādisesa-nibbāna）等同于涅槃。`
* **改为**：`VismṬ.（Paṭhamo Bhāgo, Cha-anussatiniddesavaṇṇanā, Dhammānussatikathāvaṇṇanā）将有余依涅槃（sa-upādisesa-nibbāna）等同于阿罗汉果（arahatta-phala），并将无余依涅槃（anupādisesa-nibbāna）等同于涅槃（nibbāna）。`
* **理由**：同一句并列等同式中，前三项均带巴利括注，仅末项“涅槃”未注；依据 `T40-11` 与 `T40-18` 第 11 款“对称补注”补齐 `（nibbāna）`。属 `T40-17` 第⑤类免请示补注，实施时按 `why: "T40-18-补"` 登记 `latin-allow`。

#### [定点改] `sp7-ch06-013` | `P1` | 位置：脚注 `[73]`
* **原文**：`nibbedhabhāgiya-samādhi = vipassanā-samādhi。nibbedhabhāgiya-samādhi 通常译为“彻见真理的定”，vipassanā-samādhi 意为“伴随观智的定”或“应用于观智的定”；`
* **改为**：`nibbedhabhāgiya-samādhi = vipassanā-samādhi，其中 nibbedhabhāgiya-samādhi 通常译为“彻见真理的定”，vipassanā-samādhi 意为“伴随观智的定”或“应用于观智的定”；`
* **理由**：原首句 `nibbedhabhāgiya-samādhi = vipassanā-samādhi。` 独立成句且全句无中文释义，属于脚注说理开头处的长巴利串阅读卡顿点（`T40-18` 第 3、8 款）。以逗号和“其中”与下文 S2 中文释义合并为同一句，在不增删任何拉丁词形、不增出双冒号（`T40-7`）的前提下，使该句在当前句内即具足完整中文释义。