### 宏观总览（专家7-ch15-如理作意-wise-reflection.md）

本章（第十五章《如理作意》）正文大部分巴利术语已遵循「中文（巴利）」S1 形态，全章标题、经文括号（`T40-10`）、`-tā` 术语区分（`P-065`）、`Dhamma` 原则 B 保护、人名地名音译以及经文对举加注对称（`T40-11`）整体表现良好。但在涉及词义阐释的段落、附注（15.1–15.3）、附录一列表词头以及多条说理类脚注中，仍集中存在四类不符合 `T40-18` 与 `T40-1` 的巴利使用问题：一是多处出现「巴利（中文）」倒装或将中文译义放入裸巴利后的括号中（违反 `T40-18` 第 1、5 款）；二是多条说理脚注、附注 15.1–15.2 及正文「与分别说相应的作意」出现未在同段锚定的悬空裸巴利，造成中文读者理解断片（违反 `T40-18` 第 3、4、8 款）；三是附注 15.1、15.2 标题及正文中对应引用保留了首字母大写的裸巴利词（违反 `1.1` 标题禁巴利与 `RT19-8`）；四是附录一有 4 处列表词头在冒号前括号内夹带中文短说明（违反 `T40-1`「唯一纯巴利禁区」）。以下所有涉及拉丁／巴利字符串增删、换位及小写化的修改，执行时均须按 `T40-17` 第 3、5 类要求逐处登记至 `tools/latin-allow-e.json`，同时严守所有 URL、锚点、经号及 `Dhamma/dhamma` 原则 B 冻结红线。

---

#### [词表/指南修订] `sp7-ch15-001` | `P2` | 目标：`glossary-final.csv`
* **问题分析**：词表已收录 `natthika-vāda`（虚无论）、`sassata-vāda`（常见论）、`sassata-diṭṭhi`（常见）、`uccheda-vāda`（断灭论）、`uccheda-diṭṭhi`（断见），但第十五章「与分别说相应的作意」中与 `-vāda` 成组对举的 `natthika-diṭṭhi`、`sabbatthika-vāda`、`sabbatthika-diṭṭhi` 尚未入库，导致按 `T40-18` 为 `-diṭṭhi` 对举项补足中文时缺乏统一词表依据。
* **建议修订**：`全书更新`——在 `glossary-final.csv` 中增补 `natthika-diṭṭhi` = 虚无见、`sabbatthika-vāda` = 一切有论、`sabbatthika-diṭṭhi` = 一切有见，与 `-vāda`（论）／`-diṭṭhi`（见）系列保持全书对称。

---

#### [定点改] `sp7-ch15-002` | `P0` | 位置：如理作意的定义 / 第 2 段
* **原文**：`yoniso 源自 yoni（“起源”“出生地”“子宫”），被译为“因”“根”“源”“智慧”“方法”“途径”或“道路”（参见附注 15.1“Yoniso：一种途径和一条道路”）。`
* **改为**：`yoniso 源自意为“起源”“出生地”或“子宫”的 yoni，被译为“因”“根”“源”“智慧”“方法”“途径”或“道路”（参见附注 15.1“‘如理’：一种途径和一条道路”）。`
* **理由**：依 `T40-18` 第 1、3、5 款，消除 `yoni（“起源”“出生地”“子宫”）` 的「巴利（中文）」倒装与括号内放译义，改为 S2「裸巴利＋同句中文释义」；同时按 `1.1` 标题禁巴利与 `1.5` 引号嵌套规则，同步更新对附注 15.1 标题的交叉引用（涉及附注 15.1 标题删去 `Yoniso`，须按 `T40-17` 登记 `tools/latin-allow-e.json`）。

#### [定点改] `sp7-ch15-003` | `P1` | 位置：如理作意的定义 / 第 3 段
* **原文**：`manasikāra 被译为“心的活动”“思惟”“考量”“反思”“导向注意力”或“沉思”（参见附注 15.2“Manasikāra 的同义词”）。`
* **改为**：`manasikāra 被译为“心的活动”“思惟”“考量”“反思”“导向注意力”或“沉思”（参见附注 15.2“‘作意’的同义词”）。`
* **理由**：按 `1.1` 标题禁巴利与 `1.5` 引号嵌套规范，随附注 15.2 标题去巴利化同步更新交叉引用。

#### [定点改] `sp7-ch15-004` | `P1` | 位置：分析构成要素的作意 / 第 2 段
* **原文**：`这种思惟形式有助于看到事物的“无我”本性（anattā）。`
* **改为**：`这种思惟形式有助于看到事物的无我（anattā）本性。`
* **理由**：依 `R12-6` 括注巴利只注紧挨在前的中文词，`anattā` 对应“无我”而非“无我本性”；同时依 `T40-16` 第 3 项，一般中文名词后带巴利括注时默认去引号。

#### [定点改] `sp7-ch15-005` | `P0` | 位置：分析构成要素的作意 / 第 5 段
* **原文**：`然而，重点放在分析上，因此称为 vibhajja（“详细分析”）。`
* **改为**：`然而，重点放在分析上，因此称为“详细分析”（vibhajja）。`
* **理由**：依 `T40-18` 第 1、5 款，消除「巴利（中文）」倒装，改为中文领头的 S1 形态；不增删拉丁词，按 `T40-17` 第 5 类登记 `tools/latin-allow-e.json`。

#### [定点改] `sp7-ch15-006` | `P0` | 位置：与分别说相应的作意 / 第 3 段
* **原文**：`因此，vāda 一词是“见”（diṭṭhi）的同义词，例如，一切有论（sabbatthika-vāda）等同于 sabbatthika-diṭṭhi，虚无论（natthika-vāda）等同于 natthika-diṭṭhi，常见论（sassata-vāda）等同于 sassata-diṭṭhi，而断灭论（uccheda-vāda）等同于 uccheda-diṭṭhi。`
* **改为**：`因此，vāda 一词是“见”（diṭṭhi）的同义词，例如，一切有论（sabbatthika-vāda）等同于一切有见（sabbatthika-diṭṭhi），虚无论（natthika-vāda）等同于虚无见（natthika-diṭṭhi），常见论（sassata-vāda）等同于常见（sassata-diṭṭhi），而断灭论（uccheda-vāda）等同于断见（uccheda-diṭṭhi）。`
* **理由**：依 `T40-18` 第 9 款全息护栏（对举两边／成分替换）及中文阅读顺畅度，连续四组对举右侧若仅留长串裸巴利会导致读者卡顿，且难以与后文及词表既定译名“常见”“断见”相衔接。对举两边统一使用 S1 形态，结构对称且清晰。

#### [整段改] `sp7-ch15-007` | `P0` | 位置：如理作意的定义 / 附注 15.1
* **原文**：
  `> **附注 15.1　Yoniso：一种途径和一条道路**`
  `> {: id="note-15-1"}`
  `>`
  `> yoniso 在义注中通常仅定义为 upāya（“手段”“方法”）：MA. V. 81；SA. I. 88；AA. I. 51；AA. II. 38；AA. IV. 1；KhA. 229；NdA. II. 343；DhsA. 402；VismṬ.: Sīlaniddesavaṇṇanā, Paccayasannissitasīlavaṇṇanā；VismṬ.: Anussatikammaṭṭhānaniddesavaṇṇanā, Maraṇassatikathāvaṇṇanā。`
  `>`
  `> 它在以下文献中定义为 upāya 和 patha（“道路”）：[AA. 2/157]；AA. III. 394；ItA. I. 62；NdA. II. 463；Vism. 30。它在以下文献中定义为 upāya、patha 和 kāraṇa（“手段”“作为”）：DA. II. 643。它在 SA. II. 268, 321；[SA. 3/390]中定义为 kāraṇa。它在《导论》（Nettipakaraṇa）中定义为 paññā（智慧）（参见《导论》；另参见后期典籍《名义灯》〔Abhidhānappadīpikā〕第 153 颂）。`
* **要点拆解**：`[P0]` 附注标题 `Yoniso：一种途径和一条道路` → `“如理”：一种途径和一条道路`（依 `1.1` 标题禁巴利及 `RT19-8` 消除普通巴利大写，保护 `{: id="note-15-1"}` 不动，按 `T40-17` 登记删去的 `Yoniso`）；`[P0]` 首段 `yoniso` 本段未锚定 → `“如理”（yoniso）`，`upāya（“手段”“方法”）` 倒装 → `“手段”“方法”（upāya）`（`T40-18` 第 1、4、5、8 款）；`[P0]` 次段跨段不算锚且含三处倒装，首句改为 `“手段”（upāya）和“道路”（patha）` 完成同段锚定，次句改为 `upāya、patha 和“手段”“作为”（kāraṇa）`，末句 `paññā（智慧）` 改为 `智慧（paññā）`（依 `T40-17` 第 5 类登记换位）；`[P1]` `[SA. 3/390]中` → `[SA. 3/390] 中`（依 `1.5` 在文献标识与外部中文交界加半角空格）。
* **整段建议稿**：
  `> **附注 15.1　“如理”：一种途径和一条道路**`
  `> {: id="note-15-1"}`
  `>`
  `> “如理”（yoniso）在义注中通常仅定义为“手段”“方法”（upāya）：MA. V. 81；SA. I. 88；AA. I. 51；AA. II. 38；AA. IV. 1；KhA. 229；NdA. II. 343；DhsA. 402；VismṬ.: Sīlaniddesavaṇṇanā, Paccayasannissitasīlavaṇṇanā；VismṬ.: Anussatikammaṭṭhānaniddesavaṇṇanā, Maraṇassatikathāvaṇṇanā。`
  `>`
  `> 它在以下文献中定义为“手段”（upāya）和“道路”（patha）：[AA. 2/157]；AA. III. 394；ItA. I. 62；NdA. II. 463；Vism. 30。它在以下文献中定义为 upāya、patha 和“手段”“作为”（kāraṇa）：DA. II. 643。它在 SA. II. 268, 321；[SA. 3/390] 中定义为 kāraṇa。它在《导论》（Nettipakaraṇa）中定义为智慧（paññā）（参见《导论》；另参见后期典籍《名义灯》〔Abhidhānappadīpikā〕第 153 颂）。`

#### [整段改] `sp7-ch15-008` | `P0` | 位置：如理作意的定义 / 附注 15.2
* **原文**：
  `> **附注 15.2　Manasikāra 的同义词**`
  `> {: id="note-15-2"}`
  `>`
  `> “作意”（manasikāra）值得注意的同义词包括：`
  `>`
  `> *   āvajjanā：专注，心向；`
  `> *   ābhoga：思虑，想法；`
  `> *   samannāhāra：考量，反省；`
  `> *   paccavekkhaṇa：考量，反省，审视。`
  `>`
  `> 参见 DA. II. 643；MA. I. 64；ItA. I. 62；Vism. 274。`
  `>`
  `> 还有许多其他同义词，包括：`
  `>`
  `> *   upaparikkhā：审查，调查（[SN 22.43 / S iii 42](https://aipali.true-dhamma.com/sutta/sn/vagga-3-khandha/samyutta-22-khandha/sn-22-43-52-attadipa/#1-sn-2243-自洲经-attadīpasutta){: target="_blank" rel="noopener"}；[SN 22.95 / S iii 140-141](https://aipali.true-dhamma.com/sutta/sn/vagga-3-khandha/samyutta-22-khandha/sn-22-93-102-puppha/#3-sn-2295-聚沫喻经-pheṇapiṇḍūpamasutta){: target="_blank" rel="noopener"}）；`
  `> *   paṭisaṅkhā：反省，考量（[AN 4.37 / A ii 39-40](https://aipali.true-dhamma.com/sutta/an/nipata-04/an-04-031-040-cakka/#7-an-437-四不退堕-aparihāniyasutta){: target="_blank" rel="noopener"}）；`
  `> *   paṭisañcikkhaṇā：仔细思考，反省（[AN 10.92 / A v 184](https://aipali.true-dhamma.com/sutta/an/nipata-10/an-10-091-100-upasaka/#2-an-1092-止息怖畏-bhayasutta){: target="_blank" rel="noopener"}）；此词与 yoniso-manasikāra 在 [SN 12.41 / S ii 70](https://aipali.true-dhamma.com/sutta/sn/vagga-2-nidana/samyutta-12-nidana/sn-12-41-50-gahapati/#1-sn-1241-五畏罪经-pañcaverabhayasutta){: target="_blank" rel="noopener"} 和 [SN 55.28 / S v 389](https://aipali.true-dhamma.com/sutta/sn/vagga-5-maha/samyutta-55-sotapatti/sn-55-21-30-saranani/#8-sn-5528-怖畏与怨仇息止经之一-paṭhamabhayaverūpasantasutta){: target="_blank" rel="noopener"} 中等同；`
  `> *   parivīmaṁsā：彻底考量，审查（[SN 12.51 / S ii 81](https://aipali.true-dhamma.com/sutta/sn/vagga-2-nidana/samyutta-12-nidana/sn-12-51-60-dukkha/#1-sn-1251-思量经-parivīmaṃsanasutta){: target="_blank" rel="noopener"}）。`
  `>`
  `> sammā-manasikāra（[DN 1 / D i 12-13](https://aipali.true-dhamma.com/sutta/dn/vagga-01-silakkhandha/dn-01-brahmajala/){: target="_blank" rel="noopener"}；[DN 24 / D iii 30](https://aipali.true-dhamma.com/sutta/dn/vagga-03-pathika/dn-24-pathika/){: target="_blank" rel="noopener"}；DA. I. 104；DA. III. 888；MA. I. 197）的含义与 yoniso-manasikāra 非常接近，但它很少使用，其含义也没有严格的界定。`
* **要点拆解**：`[P0]` 附注标题 `Manasikāra 的同义词` → `“作意”的同义词`（依 `1.1` 标题禁巴利及 `RT19-8` 消除普通巴利大写，保护 `{: id="note-15-2"}`，按 `T40-17` 登记删去的 `Manasikāra`）；`[P0]` 两组列表共 8 项均为「巴利：中文」倒装，依 `T40-18` 第 1、8 款及 `reader-style-guide` #22 改为「中文（巴利）」领头，第二组以冒号引出出处避免产生 `）（` 相邻括号，第 3 项悬空 `yoniso-manasikāra` 改为 `如理作意（yoniso-manasikāra）`；`[P0]` 末段悬空的 `sammā-manasikāra`、`yoniso-manasikāra` 依 `T40-18` 第 4 款补中文，并将出处括号移至“非常接近”之后避免 `）（` 相邻（按 `T40-17` 第 5 类登记）；`[P1]` 列表项短并列中文间逗号改为顿号。
* **整段建议稿**：
  `> **附注 15.2　“作意”的同义词**`
  `> {: id="note-15-2"}`
  `>`
  `> “作意”（manasikāra）值得注意的同义词包括：`
  `>`
  `> *   专注、心向（āvajjanā）；`
  `> *   思虑、想法（ābhoga）；`
  `> *   考量、反省（samannāhāra）；`
  `> *   考量、反省、审视（paccavekkhaṇa）。`
  `>`
  `> 参见 DA. II. 643；MA. I. 64；ItA. I. 62；Vism. 274。`
  `>`
  `> 还有许多其他同义词，包括：`
  `>`
  `> *   审查、调查（upaparikkhā）：[SN 22.43 / S iii 42](https://aipali.true-dhamma.com/sutta/sn/vagga-3-khandha/samyutta-22-khandha/sn-22-43-52-attadipa/#1-sn-2243-自洲经-attadīpasutta){: target="_blank" rel="noopener"}；[SN 22.95 / S iii 140-141](https://aipali.true-dhamma.com/sutta/sn/vagga-3-khandha/samyutta-22-khandha/sn-22-93-102-puppha/#3-sn-2295-聚沫喻经-pheṇapiṇḍūpamasutta){: target="_blank" rel="noopener"}；`
  `> *   反省、考量（paṭisaṅkhā）：[AN 4.37 / A ii 39-40](https://aipali.true-dhamma.com/sutta/an/nipata-04/an-04-031-040-cakka/#7-an-437-四不退堕-aparihāniyasutta){: target="_blank" rel="noopener"}；`
  `> *   仔细思考、反省（paṭisañcikkhaṇā）：[AN 10.92 / A v 184](https://aipali.true-dhamma.com/sutta/an/nipata-10/an-10-091-100-upasaka/#2-an-1092-止息怖畏-bhayasutta){: target="_blank" rel="noopener"}；此词与如理作意（yoniso-manasikāra）在 [SN 12.41 / S ii 70](https://aipali.true-dhamma.com/sutta/sn/vagga-2-nidana/samyutta-12-nidana/sn-12-41-50-gahapati/#1-sn-1241-五畏罪经-pañcaverabhayasutta){: target="_blank" rel="noopener"} 和 [SN 55.28 / S v 389](https://aipali.true-dhamma.com/sutta/sn/vagga-5-maha/samyutta-55-sotapatti/sn-55-21-30-saranani/#8-sn-5528-怖畏与怨仇息止经之一-paṭhamabhayaverūpasantasutta){: target="_blank" rel="noopener"} 中等同；`
  `> *   彻底考量、审查（parivīmaṁsā）：[SN 12.51 / S ii 81](https://aipali.true-dhamma.com/sutta/sn/vagga-2-nidana/samyutta-12-nidana/sn-12-51-60-dukkha/#1-sn-1251-思量经-parivīmaṃsanasutta){: target="_blank" rel="noopener"}。`
  `>`
  `> 正作意（sammā-manasikāra）的含义与如理作意（yoniso-manasikāra）非常接近（[DN 1 / D i 12-13](https://aipali.true-dhamma.com/sutta/dn/vagga-01-silakkhandha/dn-01-brahmajala/){: target="_blank" rel="noopener"}；[DN 24 / D iii 30](https://aipali.true-dhamma.com/sutta/dn/vagga-03-pathika/dn-24-pathika/){: target="_blank" rel="noopener"}；DA. I. 104；DA. III. 888；MA. I. 197），但它很少使用，其含义也没有严格的界定。`

#### [定点改] `sp7-ch15-009` | `P0` | 位置：如理作意的定义 / 附注 15.3
* **原文**：`本书英文版中的 wise reflection〔明智的思惟〕和 systematic reflection〔系统的思惟〕，均用来表达 yoniso-manasikāra〔如理作意〕。）`
* **改为**：`本书英文版中的 wise reflection〔明智的思惟〕和 systematic reflection〔系统的思惟〕，均用来表达如理作意〔yoniso-manasikāra〕。）`
* **理由**：依 `T40-18` 第 1、5 款，消除 `yoniso-manasikāra〔如理作意〕` 的「巴利〔中文〕」倒装，保留外圆内六角嵌套括号体例不变。

#### [批量清单] `sp7-ch15-010` | `P0` | 批量主题：附录一列表词头冒号前括号夹带中文，违背「唯一纯巴利禁区」（`T40-1`）
1. `[附录一 / 遵循道子阶段 1]` `1.  寻求验证（esanā 或 gavesanā，包括 vīmaṁsanā）：实验 = 实验与数据收集。` → `1.  寻求验证（esanā 或 gavesanā）：亦包括审察（vīmaṁsanā）；实验 = 实验与数据收集。`
2. `[附录一 / 遵循道详释 1]` `1.  寻求验证（esanā，即“实验”）：佛陀亲身实践、实验了上述四种寻求苦止息的方法。` → `1.  寻求验证（esanā）：即“实验”。佛陀亲身实践、实验了上述四种寻求苦止息的方法。`
3. `[附录一 / 遵循道详释 2]` `2.  检查（vīmaṁsā，即“分析”）：分析自己观察和实验所得。` → `2.  检查（vīmaṁsā）：即“分析”。分析自己观察和实验所得。`
4. `[附录一 / 遵循道详释 3]` `3.  觉醒（anubodha，即“理解”）：认识到耽溺欲乐和严苛苦行是两个极端（anta），而瑜伽行者之道则停滞在中途，` → `3.  觉醒（anubodha）：即“理解”。认识到耽溺欲乐和严苛苦行是两个极端（anta），而瑜伽行者之道则停滞在中途，`
* **理由**：依 `revision-guide.md` 1.7 `T40-1`（Reader-D 现行口径），列表词头紧邻冒号前的括号为唯一纯巴利禁区，只写 `中文（pali）：`，中文短介绍须移至冒号后（并按 `T40-5` 以“即……”接句号引出详释）。第 1 项移出 `vīmaṁsanā` 时须按 `T40-17` 第 5 类登记 `tools/latin-allow-e.json`。

#### [定点改] `sp7-ch15-011` | `P0` | 位置：脚注 `[3]`
* **原文**：`五盖（nīvaraṇa）：贪欲盖（kāma-chanda，或作贪婪 abhijjhā）、嗔恚盖（byāpāda）、`
* **改为**：`五盖（nīvaraṇa）：贪欲盖（kāma-chanda，或作贪婪〔abhijjhā〕）、嗔恚盖（byāpāda）、`
* **理由**：原括注在中文短语“或作贪婪”后直接悬空附着裸巴利 `abhijjhā`，不合 `T40-1` 与 `T40-18` 规范；按 `1.5` 括号嵌套体例将 `abhijjhā` 纳入内层六角括号 `〔〕`（括号内中文未超 15 字），维持五盖并列结构。

#### [整段改] `sp7-ch15-012` | `P0` | 位置：脚注 `[5]`
* **原文**：`关于 yoniso-manasikāra 定义为 upāya-manasikāra（“有方法地作意”）、patha-manasikāra（“适当的作意”）和 uppādaka-manasikāra（“有效的作意”），参见 SA. III. 165；定义为 upāya-manasikāra 和 patha-manasikāra，参见 DA. II. 459, 643；DA. III. 777 = VbhA. 270 = MA. I. 64, 281；ItA. I. 62；SA. II. 21；仅定义为 upāya-manasikāra，参见 MA. II. 346；SA. I. 171；SA. III. 133；AA. I. 46；AA. II. 23；VinṬ.：Mahāvaggaṭīkā, Mahākhandhakaṁ, Aññatitthiyapubbavatthukathāvaṇṇanā, Dutiyamārakathāvaṇṇanā；定义为 uppādaka-manasikāra，参见 MA. I. 296；定义为 kāraṇa-manasikāra（即作为 patha-manasikāra 定义的阐述），请参见《长部》（Dīgha Nikāya）的复注。关于 yoniso-manasikāra 的值得注意的普遍定义，参见 Vism. 131-132；VinṬ.：Tatiya-pārājikaṁ, Ānāpānassatisamādhikathāvaṇṇanā；VismṬ.：Pathavīkasiṇaniddesavaṇṇanā, Dasavidha-appanākosallavaṇṇanā；对照 Pañcikā Abhidhammatthavibhāvinī-atthayojanā: [1/432；2/115, 267]。这些定义也包括我的一些解释。`
* **要点拆解**：`[P0]` 首句 `yoniso-manasikāra` 悬空未锚定 → `如理作意（yoniso-manasikāra）`；`[P0]` 三项 `upāya-manasikāra（“有方法地作意”）` 等均为「巴利（中文）」倒装 → 改回「中文（巴利）」（`T40-18` 第 1、5、8 款），首句确立同段锚定后，本段后文再次出现该四词的 S3 标本即合法；`[P0]` 后文 `kāraṇa-manasikāra（即作为 patha-manasikāra 定义的阐述）` 本段未锚定 → `探寻原因的作意（kāraṇa-manasikāra），即作为 patha-manasikāra 定义的阐述`，同时避免裸巴利括号放说明语。以上顺序调整按 `T40-17` 第 5 类登记 `tools/latin-allow-e.json`。
* **整段建议稿**：`关于如理作意（yoniso-manasikāra）定义为“有方法地作意”（upāya-manasikāra）、“适当的作意”（patha-manasikāra）和“有效的作意”（uppādaka-manasikāra），参见 SA. III. 165；定义为 upāya-manasikāra 和 patha-manasikāra，参见 DA. II. 459, 643；DA. III. 777 = VbhA. 270 = MA. I. 64, 281；ItA. I. 62；SA. II. 21；仅定义为 upāya-manasikāra，参见 MA. II. 346；SA. I. 171；SA. III. 133；AA. I. 46；AA. II. 23；VinṬ.：Mahāvaggaṭīkā, Mahākhandhakaṁ, Aññatitthiyapubbavatthukathāvaṇṇanā, Dutiyamārakathāvaṇṇanā；定义为 uppādaka-manasikāra，参见 MA. I. 296；定义为探寻原因的作意（kāraṇa-manasikāra），即作为 patha-manasikāra 定义的阐述，请参见《长部》（Dīgha Nikāya）的复注。关于 yoniso-manasikāra 的值得注意的普遍定义，参见 Vism. 131-132；VinṬ.：Tatiya-pārājikaṁ, Ānāpānassatisamādhikathāvaṇṇanā；VismṬ.：Pathavīkasiṇaniddesavaṇṇanā, Dasavidha-appanākosallavaṇṇanā；对照 Pañcikā Abhidhammatthavibhāvinī-atthayojanā: [1/432；2/115, 267]。这些定义也包括我的一些解释。`

#### [定点改] `sp7-ch15-013` | `P0` | 位置：脚注 `[10]`
* **原文**：`以下包含 yoniso-manasikāra 和 ayoniso-manasikāra 术语的段落可以阐明这些术语的含义：`
* **改为**：`以下包含如理作意（yoniso-manasikāra）和不如理作意（ayoniso-manasikāra）这两个术语的段落，可以阐明它们的含义：`
* **理由**：依 `T40-18` 第 4、8 款，脚注说理句首现裸巴利须同段锚定中文，完成锚定后本段后文 `yoniso-manasikāra 一词` 亦同时合法。

#### [定点改] `sp7-ch15-014` | `P0` | 位置：脚注 `[10]`
* **原文**：`例如，遇到 sambhavesī（“受制于再生之众生”）一词时，人们可能会错误地得出佛陀肯定了中间存在状态（antarābhava）的结论——参见 UdA. 93；`
* **改为**：`例如，遇到“受制于再生之众生”（sambhavesī）一词时，人们可能会错误地得出佛陀肯定了中间存在状态（antarābhava）的结论——参见 UdA. 93；`
* **理由**：依 `T40-18` 第 1、5、8 款，消除「巴利（中文）」倒装，改为 S1 形态，按 `T40-17` 第 5 类登记 `tools/latin-allow-e.json`。

#### [定点改] `sp7-ch15-015` | `P0` | 位置：脚注 `[14]`
* **原文**：`彻底了知身体、感受、心和心所法。yoniso-manasikāra 滋养正念并产生智慧（[AN 2.127 / A i 87-88]`
* **改为**：`彻底了知身体、感受、心和心所法。如理作意（yoniso-manasikāra）滋养正念并产生智慧（[AN 2.127 / A i 87-88]`
* **理由**：此句属讲法句且同段无巴利锚定，依 `T40-18` 第 2、3、4、8 款补出“如理作意”。

#### [定点改] `sp7-ch15-016` | `P0` | 位置：脚注 `[27]`
* **原文**：`“在那方面得到寂灭” = tadaṅga-nibbāna（“以对治取代的涅槃”或“暂时性涅槃”）。`
* **改为**：`“在那方面得到寂灭” = “以对治取代的涅槃”或“暂时性涅槃”（tadaṅga-nibbāna）。`
* **理由**：依 `T40-18` 第 1、5、10 款，消除「巴利（中文）」倒装与括号内放译义，改用 S1 形态并保留辞书互训等号（按 `T40-17` 第 5 类登记）。

#### [定点改] `sp7-ch15-017` | `P1` | 位置：脚注 `[30]`
* **原文**：`并参见佛陀论述缘起时所说的、以短语 evametassa dukkhakkhandhassa samudayo hoti 结尾的段落。`
* **改为**：`并参见佛陀论述缘起时所说的、以短语“如此，这是苦蕴的生起”（evametassa dukkhakkhandhassa samudayo hoti）结尾的段落。`
* **理由**：此处长串巴利未附中文造成读者阅读断片，依 `T40-18` 及 `reader-style-guide` #21 参照本书第四章同公式译法补出中文并括注原语。

#### [定点改] `sp7-ch15-018` | `P0` | 位置：脚注 `[32]`
* **原文**：`关于 dhammānudhamma-paṭipatti 术语的定义，参见附录二。`
* **改为**：`关于法随法行（dhammānudhamma-paṭipatti）这一术语的定义，参见附录二。`
* **理由**：本段无巴利锚定，依 `T40-18` 第 3、4、8 款补出词表主译“法随法行”。

#### [定点改] `sp7-ch15-019` | `P0` | 位置：脚注 `[33]`
* **原文**：`对帝王或大王而言，在 dhammaññū 中，dhamma 一词指的是治理原则：`
* **改为**：`对帝王或大王而言，在知法者（dhammaññū）中，法（dhamma）一词指的是治理原则：`
* **理由**：跨段不算锚，本段 `dhammaññū` 与 `dhamma` 均属悬空裸巴利，依 `T40-18` 第 4、8 款补出中文（与正文 `知法者（dhammaññū）` 一致）。

#### [定点改] `sp7-ch15-020` | `P0` | 位置：脚注 `[37]`
* **原文**：`十种不善业道（akusala-kammapatha）定义为 adhamma，十种善业道（kusala-kammapatha）定义为 dhamma。`
* **改为**：`十种不善业道（akusala-kammapatha）定义为非法（adhamma），十种善业道（kusala-kammapatha）定义为法（dhamma）。`
* **理由**：脚注 `[37]` 本段内无 `adhamma`、`dhamma` 锚定（跨正文的引文不算锚），依 `T40-18` 第 2、3、4、8 款补出“非法”“法”。

#### [定点改] `sp7-ch15-021` | `P0` | 位置：脚注 `[39]`
* **原文**：`《名义灯》（Abhidhānappadīpikā）提供了 attha 一词的九种不同定义。`
* **改为**：`《名义灯》（Abhidhānappadīpikā）提供了“义”（attha）一词的九种不同定义。`
* **理由**：前句仅将 `anattha-kusala` 译为“不识善者”，未在同段锚定“义（attha）”，依 `T40-18` 第 4、8 款补足中文锚点。

#### [定点改] `sp7-ch15-022` | `P0` | 位置：脚注 `[47]`
* **原文**：`所表达的原则，此词的含义包含在 yoniso-manasikāra 一词的范围内。`
* **改为**：`所表达的原则，此词的含义包含在如理作意（yoniso-manasikāra）一词的范围内。`
* **理由**：脚注 `[47]` 本段前文未出现 `如理作意（yoniso-manasikāra）`，依 `T40-18` 第 4、8 款补足中文。

#### [定点改] `sp7-ch15-023` | `P0` | 位置：脚注 `[51]`
* **原文**：`chanda；这里，这个词指的是 taṇhā-chanda，即贪欲（rāga）或贪婪（lobha）。`
* **改为**：`欲（chanda）；这里，这个词指的是渴爱之欲（taṇhā-chanda），即贪欲（rāga）或贪婪（lobha）。`
* **理由**：脚注 `[51]` 整段首现两个悬空裸巴利，依 `T40-18` 第 3、4、8 款补出中文（与全书 `chanda = 欲`、`taṇhā = 渴爱` 一致）。

#### [定点改] `sp7-ch15-024` | `P0` | 位置：脚注 `[57]`
* **原文**：`泰语中“情感”一词是 ahrom（อารมณ์），源自巴利语 ārammaṇa（字面意思是“所缘”）。`
* **改为**：`泰语中“情感”一词是 ahrom（อารมณ์），源自字面义为“所缘”的巴利语 ārammaṇa。`
* **理由**：依 `T40-18` 第 5 款，紧跟裸巴利的括号不得放置该词中文译义；改用 S2「裸巴利＋同句中文释义」消除括号内释义，保留泰语词形与泰文标注。

#### [定点改] `sp7-ch15-025` | `P0` | 位置：脚注 `[61]`
* **原文**：`“使用储存的食物被波逸提（Pācittiya）第 38 条所禁止。`
* **改为**：`“使用储存的食物被波逸提（pācittiya）第 38 条所禁止。`
* **理由**：依 `RT19-8`，中文括注中的普通巴利词形一律小写（此处的 `Pācittiya` 指律藏罪名类别而非书名）；须按 `T40-17` 第 3 类登记 `tools/latin-allow-e.json`。

#### [定点改] `sp7-ch15-026` | `P0` | 位置：脚注 `[67]`
* **原文**：`这里所用的原始术语是 vibhaṅga，如 dhātu-vibhaṅga、khandha-vibhaṅga 等。`
* **改为**：`这里所用的原始术语是分别（vibhaṅga），如界分别（dhātu-vibhaṅga）、蕴分别（khandha-vibhaṅga）等。`
* **理由**：全句三处均属悬空裸巴利而无中文，造成中文读者理解障碍；依 `T40-18` 第 3、4、8 款补出南传通行中文并统一为 S1 形态。