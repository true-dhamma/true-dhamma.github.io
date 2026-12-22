
## P-026 落实（用户选定建议 D）

用户答复选项卡：『P-026 选 (d)：正文三处和脚注都改成贴近泰文的「带偏」』。不采用记录里的推荐 B。

- `calm-and-insight.md` L273：4.  心被修行境界引起的掉举所攫时的修行 → 4.  心被修行境界引起的掉举带偏时的修行
- L288 经文：心被修行境界引起的掉举所攫 → 心被修行境界引起的掉举带偏
- L329 小标题：心被修行境界引起的掉举所攫时的修行 → 心被修行境界引起的掉举带偏时的修行
- 脚注 59 L1237：删去「此处英文版将术语 viggahita 翻译为“兴奋激动”……中文正文作“所攫”。」，改为「此处把术语 viggahita 译为“带偏”（被牵引而偏离），依据 VismṬ.：Maggāmaggañāṇadassanavisuddhiniddesavaṇṇanā, Vipassanupakkilesakathāvaṇṇanā。」

四视角：
- TH/Pali：泰文 09 号文件 L142–143、L157 与脚注 881 都用 ชักให้เขว（被牵引而偏离），脚注说依 VismṬ.。
- EN：正文 distorted or misled；脚注 excited and agitated。
- 规范：T40-12 要求正文与脚注译名一致。用户决定正文和脚注都用「带偏」。
- CN 读者：「被……带偏」顺；四处同一说法。

记录：applied.json S6-58。happiness.md L2242「所攫取」不是这个术语，不改。

# S6 应用遍（m-review-reader-S6-t48u）

起点 `5e787c3`（t48u 交付终点）。首遍提交 `c661765`；补充遍提交 `be905b1`；本文件已按父级复核再做**三处书稿修正**（S6-40 改订；脚注 12、167 省略号引语），并把脚注 59 登记为开放待决 P-026（同一分支，本地提交）。只做 S6：全书（43 个顶层 MD，t46u）核查 **T40-11**（并列名相巴利加注对称）和 **T40-12**（正文与脚注译名／说法一致）。**不做 N 校，不打交付包，不生成审阅 HTML，不开 B12，不改图片或 SVG，不 push。** 不回溯 t48u 的四处改动（没有碰到 T40-11／12）。

用户 t48u 原话：『没有异议就继续S和B』；四视角要求（pt48u）：『TH/Pali怎么说；EN怎么说；是否符合reader及全书规范；CN读者视角读起来顺不顺。其中**最后一个是reader批次最重要的**』。

## 1. 统计

**首遍（c661765）**：33 处（T40-11 13，T40-12 20）。

**补充遍（本次）**，书稿新增、改订或改回共 32 处（38 个替换点）：
- T40-11：4 处——新增 3（S6-34 calm L291 补第四无色定；S6-45 path-factors-of-concentration L1612 删 bahussuta；S6-57 wise-reflection L637 删“业（kamma）”），改订 1（S6-13r：撤回所加 āyatana 并删 dhātu）。
- T40-12：27 处——新增 21 条（S6-35～S6-44、S6-46～S6-56；其中 S6-41、S6-46、S6-47 各含多个改动点），改订 5（S6-17r、S6-19r、S6-26r、S6-30r、S6-33r），改回 1（S6-29r 恢复“清净者”）。
- 不顺：1（S6-23r，pvc 脚注 74 删去重复的“本注出自英文译者”）。
- 二次翻译腔：0。
- 新开待决 0（补充遍当时只在记录里写“建议开 P-026”，未写入 pending-items.md）。

**随后修正（本步，对 `be905b1`）**，书稿 3 处，均为 T40-12 改订：
- S6-40r：撤回对正文引文 L1545「善人→善士」的改动，改脚注 203「善士」为「善人」，对齐正文与附录三。
- S6-41r：脚注 167 指向中文正文的引语补回「与这五取蕴相关的」，去掉补充遍新加的省略号；缅甸版译句里同一处新加省略号同样补全，「念头」后基线原有的省略号保留。
- S6-53r：脚注 12「损害……血脉」改为正文连续短语「损害家庭声誉与血脉」。
- P-026：已写入 `pending-items.md` 开放栏（脚注 59 仍不改）。二次翻译腔 0，不顺 0。

合计（对基线 `5e787c3`）：有效条目 56 条（首遍 33 − 改回 1 + 补充遍新增 24）；其中 S6-40 由改正文改为改脚注，净改动位置变化，条目数不变。

**泰文四视角（th_pali）**：首遍 33 条全部重写为真实泰文对照——对上泰文句 29 条，泰文无此译者注 3 条（S6-23、S6-27、S6-28，EN 为 Trans. 注），泰文未找到 1 条（S6-25，awakened 脚注 221）。补充遍新增 24 条：对上泰文句 13，只找到相关段（同一术语或同一套语，非本脚注逐句）6，泰文无此译者注 3，泰文未找到 2（S6-41 fn167、S6-44 pc fn32）。泰文据 `/workspace/bd-package/thai/chapters/`，去除 U+F700–U+F8FF 私用区字符后检索；泰文章号与中文文件名不一一对应（如 calm-and-insight 在泰文 09-principles-attaining-nibbana.txt）。

## 2. 补充遍规则：1.2 与 T40-11 如何并行

- 并列组内括注要么全有、要么全无。
- 选哪一边：组内已带括注的项若都是本章前文已注过的重复（1.2 违例），整组删（如 S6-05 five-aggregates L422、S6-06 happiness L1288）；组内至少有一项是本章首次括注、或这一组是本章对该组的正式列举（读者会在这里查巴利），整组补齐，**即使补的那项前文已注过——此时 1.2 的“同章后文不复注”让位于组内对称**（S6-07 happiness L2406；S6-34 calm L291，前三项均为本章首次括注，第四项 nevasaññānāsaññāyatana 虽在 L145、L238 已注，仍补）。
- 例外不变：主动辨义的核心词（six-sense-spheres L271“触（phoṭṭhabba）”）、罕见单字词（“食（āhāra）”“依（upadhi）”“寻（vitakka）”）、音译词本身（“禅那”“涅槃”）。
- EN 只给其中一项括注、而那是 EN 因意译才加的（如 volitional actions ( kamma )、great learning ( bahussuta )），CN 直译成标准译名时不随 EN。

## 3. 逐条改动与四视角（th_pali／en／norms／cn_reader）

### S6-01 `calm-and-insight.md` L291（T40-11）

- 改前：无常、苦（dukkha）、无我三
- 改后：无常、苦、无我三
- 依据：三法印并列，只有「苦」带括注，其余两项（无常、无我）不带；整组不加。苦（dukkha）在本章第 638 行起仍有首次括注。
- th_pali（对上泰文句）：泰文 09-principles-attaining-nibbana.txt L174–176：「…เกิดปัญญามองเห็นแจ้งซึ่งธรรมทั้งหลายที่เกิดแล้วในสมาธินั้นๆ ว่าเป็นของไม่เที่ยง เป็นทุกข์ เป็นอนัตตา」——无常、苦、无我三项泰文都不附巴利，三项对称；CN 删去只挂在“苦”上的 dukkha 与泰文一致。
- en：EN（al_calm-and-insight.txt E139）：“…impermanent, subject to stress ( dukkha ), and nonself”：EN 也只给 dukkha 括注，属 EN 版式，不是法义；CN 按 T40-11 整组统一。
- norms：T40-11 三法印须整组注或整组不注；本行前后不是辨义语境；删除不损失查找信息（本章后文 638 行等处有 dukkha 括注）。
- cn_reader：「无常、苦、无我三法印」是汉语读者最熟的固定组合，三项并排不带括注读起来最顺；只在中间插一个 Pali 反而打断节奏。

### S6-02 `calm-and-insight.md` L291（T40-11）

- 改前：（viññāṇañcāyatana）；无所有处定；非想
- 改后：（viññāṇañcāyatana）；无所有处定（ākiñcaññāyatana）；非想
- 依据：《无碍解道》所列无色四定里，空无边处定、识无边处定带括注，无所有处定缺；补齐整组（非想非非想处定的 nevasaññānāsaññāyatana 已在本章第 145、238 行首次括注，按 1.2 不在此重复）。
- 补充遍：补充遍：同一组第四项由 S6-34 补齐（nevasaññānāsaññāyatana），四无色定括注对称。
- th_pali（对上泰文句）：泰文 09-principles-attaining-nibbana.txt L174–175：「ด้วยอำนาจปฐมฌาน ทุติยฌาน ตติยฌาน จตุตฌาน ด้วยอำนาจอากาสานัญจายตนสมาบัติ วิญญาณัญจายตนสมาบัติ อากิญจัญญายตนสมาบัติ เนวสัญญานาสัญญายตนสมาบัติ ก็ดี」——四无色定在泰文是同一组四个并列名，彼此完全对称；支持 CN 四项括注一致（补充遍 S6-34 补齐第四项）。
- en：EN E139：“the sphere of infinity of space ( ākāsānañcāyatana ); the sphere of infinity of consciousness ( viññāṇañcāyatana ); the sphere of nothingness; the sphere of neither-perception-nor-non-perception”：EN 也只括注前两项；CN 补第三项，第四项已在本章前文括注。
- norms：T40-11：并列四定整组注；1.2：已在本章前文首次括注的 nevasaññānāsaññāyatana 不重复；新增拉丁词已登记 latin-allow.json；不加“定”字以外的任何内容，「无所有处定」本身已带“定”。
- cn_reader：一串里两个有括注、一个没有，读者会误以为那一个不重要或另有区别；补齐后整串对称，括注只在需要查找的名称上出现。

### S6-03 `calm-and-insight.md` L931（T40-11）

- 改前：初禅中有寻和伺（vitakka、vicāra），更高
- 改后：初禅中有寻和伺，更高
- 依据：五禅支（寻、伺、喜、乐、一境性）并列，只有寻伺带括注；vitakka／vicāra 在本章第 381、914 行已首次括注，此处按 1.2 与 T40-11 一并删除。
- th_pali（对上泰文句）：泰文 09-principles-attaining-nibbana.txt L1685–1687（บันทึกที่ ๒）：「ในปฐมฌาน มีวิตกและวิจาร พอจะคิดอะไรได้บ้าง แต่ฌานสูงขึ้นไปมีอย่างมากก็เพียงปีติ สุข และเอกัคคตา」——寻伺与喜、乐、一境性都以泰文转写名出现，不另加巴利括注，前后两组对称；CN 删去只挂在寻伺上的括注，与泰文一致。
- en：EN E463：“applied and sustained thought ( vitakka and vicāra ), … bliss, joy and one-pointedness”：EN 在此括注寻伺；CN 按 1.2 与 T40-11 在第三次出现时删去。
- norms：T40-11＋1.2：正式并列组不得只注一部分；同章前文已有首次括注，不丢失查找信息。
- cn_reader：同一小节里连续出现三次 vitakka、vicāra 括注，读起来像术语表；此处已经是第三次，删去更顺。

### S6-04 `dependent-origination.md` L2218（T40-11）

- 改前：舍受（upekkhā）。[&nbsp;
- 改后：舍受。[&nbsp;
- 依据：脚注 37 列出三受／五受：乐受、苦受、不苦不乐受，或身乐受、身苦受、心乐受、心苦受和舍受；只有舍受带 upekkhā。整组不加。
- th_pali（对上泰文句）：泰文 04-dependent-origination.txt L813：「เวทนา แบ่งโดยลักษณะเป็น ๓ [สุข ทุกข์ อทุกขมสุข] หรือ ๕ [สุข (ทางกาย) ทุกข์ (ทางกาย) โสมนัส (ทางใจ) โทมนัส (ทางใจ) อุเบกขา]」——五受五项同等列出，只给身／心归属，无单项巴利；CN 删去只挂在舍受上的 upekkhā，与泰文对称。
- en：EN FN37：“…painful mental feeling, and equanimity – upekkhā”：EN 只给舍受标 Pali；CN 脚注删去，保持整组一致。
- norms：T40-11：整组不加；辨义在五蕴章脚注 24，不受影响；upekkhā 在其它章（如慈悲喜舍、五蕴章）有首次括注，查找不受损。
- cn_reader：脚注里的五受并列已够清楚，末尾突然带一个 Pali 括注显得不对称。

### S6-05 `five-aggregates.md` L422（T40-11）

- 改前：心所包括受（vedanā）、想（saññā）和行。
- 改后：心所包括受、想和行。
- 依据：五蕴并列（此处为五蕴中三项：受、想、行），只有受、想带括注、行不带。受（vedanā）、想（saññā）本章第 27、29 行已有首次括注；整组不加。
- th_pali（对上泰文句）：泰文 01-five-aggregates.txt L555–556：「ตามหลักอภิธรรม แบ่งเจตสิกเป็น ๕๒ อย่าง ถ้าเทียบกับการแบ่งแบบขันธ์ ๕ เจตสิกก็ได้แก่ เวทนา สัญญา และสังขารทั้งหมด …」——受、想、行三项同为泰文转写名，对称；CN 统一不注（受、想前文已注，按 1.2）。
- en：EN E206：“feeling ( vedanā ), perception ( saññā ), and volitional formations”：EN 括注受、想；CN 前文第 27、29 行已首次括注，此处删去。
- norms：T40-11＋1.2：五蕴整组统一；不丢失查找信息。
- cn_reader：「受、想和行」是连读的蕴名，并列项不带括注读起来顺；Pali 在上方蕴名列表已经给出。

### S6-06 `happiness.md` L1288（T40-11）

- 改前：乐受、苦受（dukkha-vedanā）、不苦不乐受……但世尊也说过
- 改后：乐受、苦受、不苦不乐受……但世尊也说过
- 依据：三受并列，只有苦受带括注；上一段（第 1286 行）刚给出 sukha-vedanā、dukkha-vedanā、adukkhamasukha-vedanā，经文引文里再注属于同段重复，整组不加。
- th_pali（对上泰文句）：泰文 22-happiness-1.txt L1122：「ตรัสเวทนาไว้ ๓ อย่าง คือ สุขเวทนา ทุกขเวทนา อทุกขมสุขเวทนา...」——三受同列，对称；CN 删去只挂在苦受上的括注。
- en：EN E617：“pleasant feeling, painful feeling (dukkha-vedanā), neither-painful-nor-pleasant feeling”；EN 第二段 E618 同一引文不再括注。CN 前一段已给出 dukkha-vedanā，此处删去。
- norms：T40-11＋1.2；不是辨义语境（此处讨论“凡有所受，皆归于苦”，苦受与苦的区分在第 1286 行及脚注 67 已处理）。
- cn_reader：引文里三个受名连读，不带括注读起来像经文原话。

### S6-07 `happiness.md` L2406（T40-11）

- 改前：禅那之乐、观智之乐（vipassanā-sukha）、道之乐（magga-sukha）、果之乐（phala-sukha）和涅槃之乐。[\[98
- 改后：禅那之乐（jhāna-sukha）、观智之乐（vipassanā-sukha）、道之乐（magga-sukha）、果之乐（phala-sukha）和涅槃之乐（nibbāna-sukha）。[\[98
- 依据：义注七层乐是一个正式并列组，七项中五项带括注，禅那之乐、涅槃之乐缺；这是该章定义该组的地方，补齐整组（两词在本章其它处也带括注，格式一致）。
- th_pali（对上泰文句）：泰文 22-happiness-1.txt L1422–1424：「แบ่งสุขเป็น ๗ ขั้น คือ มนุษยสุข ทิพยสุข ฌานสุข วิปัสสนาสุข มรรคสุข ผลสุข นิพพานสุข」——七种乐同列，对称；CN 补齐“禅那之乐（jhāna-sukha）”，使七项括注一致。
- en：EN E1166：“human happiness ( manussa-sukha ), divine happiness ( divya-sukha ), jhānic happiness, … ( vipassanā-sukha ), … ( magga-sukha ), … ( phala-sukha ), and the happiness of Nibbāna”：EN 同样不对称；CN 补齐。
- norms：T40-11：并列组整组注；删除会丢失本表中其余五项的查找信息，故用“补齐”；新增拉丁词已登记 latin-allow.json；与 1.2 的关系：本句是该章对七层乐的正式定义处，属组内对称优先。
- cn_reader：七项里五项有括注、两项没有，读者会疑心没有括注的两项另有含义；补齐后整串对称、查找无遗漏。

### S6-08 `happiness.md` L2414（T40-11）

- 改前：道之乐（magga-sukha）、果之乐（phala-sukha）和涅槃之乐。[\[100
- 改后：道之乐（magga-sukha）、果之乐（phala-sukha）和涅槃之乐（nibbāna-sukha）。[\[100
- 依据：「出世间之乐」子组三项：道之乐、果之乐带括注，涅槃之乐缺；子组内补齐。
- th_pali（对上泰文句）：泰文 22-happiness-1.txt L1426：「๔. โลกุตรสุข ได้แก่ มรรคสุข ผลสุข และนิพพานสุข」——道、果、涅槃三乐同列；CN 与 S6-07 同组处理。
- en：EN E1170：“Path happiness ( magga-sukha ), fruition happiness ( phala-sukha ), and the happiness of Nibbāna”：EN 同样不对称；CN 子组内补齐。
- norms：T40-11（同一句内不同子组只需组内一致）：此行是出世间乐子组，补齐；新增拉丁词已登记。
- cn_reader：三项并排，整齐。

### S6-09 `happiness.md` L1166（T40-11）

- 改前：——欲乐、增上心之乐（adhicitta-sukha）和出世间之乐（lokuttara-sukha）
- 改后：——欲乐（kāma-sukha）、增上心之乐（adhicitta-sukha）和出世间之乐（lokuttara-sukha）
- 依据：三层乐并列，欲乐缺括注，其余两项有；补齐。
- th_pali（对上泰文句）：泰文 23-happiness-2.txt L1277：「บุคคลโสดาบันเข้าถึงความสุขใน ๓ ภูมินั้น ทั้งกามสุข ทั้งอธิจิตตสุข และโลกุตรสุข」——欲乐、增上心乐、出世间乐三项同列，对称；CN 补齐首项 kāma-sukha。
- en：EN E556：“…of sense pleasure, happiness of the higher mind ( adhicitta-sukha ), and transcendent happiness ( lokuttara-sukha )”：EN 的欲乐无括注；CN 补 kāma-sukha。
- norms：T40-11：并列三层整组注；kāma-sukha 在本章其它处已带括注，格式相同；新增拉丁词已登记。
- cn_reader：三项并列整齐；读者看到 kāma-sukha 也能联系到全章反复出现的同一个词。

### S6-10 `the-buddhist-teachings-on-desire.md` L1332（T40-11）

- 改前：慈、悲（karuṇā）、喜（muditā）和舍（upekkhā）
- 改后：慈（mettā）、悲（karuṇā）、喜（muditā）和舍（upekkhā）
- 依据：四梵住并列，慈缺括注而悲喜舍有；补齐 mettā。
- th_pali（对上泰文句）：泰文 21-the-buddhist-teachings-on-desire.txt L1925（脚注 2077）：「ธรรม ๔ คือ เมตตา กรุณา มุทิตา อุเบกขา นี้ นิยมเรียกชื่อรวมชุดว่า พรหมวิหาร ๔」——慈悲喜舍四项同列；CN 四项括注对称。
- en：EN FN50：“lovingkindness, compassion ( karuṇā ), empathetic joy ( muditā ), and equanimity ( upekkhā )”：EN 的慈无括注；CN 补 mettā。
- norms：T40-11：四梵住为正式并列组，整组注；新增拉丁词已登记。
- cn_reader：四梵住是汉语读者熟悉的组合，括注整齐比缺一项更顺。

### S6-11 `three-characteristics.md` L1794（T40-11）

- 改前：广闻多学（bahussuta）、精进
- 改后：广闻多学、精进
- 依据：七项品质（信、惭、愧、广闻多学、精进、正念、智慧）并列，只有广闻多学带括注，整组不加。
- th_pali（对上泰文句）：泰文 03-three-characteristics.txt L3559：「ผู้เล่าเรียนศึกษามาก (พหูสูต)... เป็นผู้ตั้งหน้าเพียร... เป็นผู้มีสติกำกับตัว... เป็นผู้มีปัญญา」——泰文只给“多闻”一项附名，但这是泰文对释义的附名，CN 的七法清单按 T40-11 组内对称处理（删去单挂的 bahussuta）。
- en：EN E860：“with faith, with modesty, with fear of wrongdoing, with much learning ( bahussuta ), with energetic resolve, with established mindfulness, and with wisdom”：EN 只括注 bahussuta；CN 按整组不加删去。
- norms：T40-11；非辨义语境；词表中 bahussuta 另有多闻者等译法，不在本步范围（本步不改）。
- cn_reader：七项并列无括注，读起来是一串品质；单独一个 Pali 括注突兀。

### S6-12 `law-of-kamma.md` L2036（T40-11）

- 改前：作为业、心（citta）、物理法则（utu）或食物（āhāra）
- 改后：作为业（kamma）、心（citta）、物理法则（utu）或食物（āhāra）
- 依据：五法则（四因）并列：业、心、物理法则、食物，只有业缺括注；补齐 kamma。
- th_pali（对上泰文句）：泰文 05-law-of-kamma.txt L235–237（脚注 401）：「รูปธรรมในร่างกายของเรา อภิธรรมก็แยกว่า เกิดจากกรรมก็มี เกิดจากจิตก็มี เกิดจากอุตุก็มี เกิดจากอาหารก็มี」——业、心、时节、食四种起因同列，对称；CN 四项括注一致。
- en：EN FN5：“…as a consequence of kamma, of mind ( citta ), o[f temperature ( utu ) or food ( āhāra )]”：EN 的 kamma 无括注；CN 补 kamma。
- norms：T40-11：并列四因整组注；kamma 为本章核心词，此行补括注与同行其余三项一致；新增拉丁词已登记。
- cn_reader：四项并列整齐。

### S6-13 `awakened-beings.md` L2733（T40-11）

- 改前：例如作为处、界（dhātu）或缘起
- 改后：例如作为处、界或缘起
- 依据：义注对“已生”的定义列举：五蕴、处、界、缘起因素，处缺括注而界有；补齐。
- 补充遍：补充遍改订（S6-13r）：撤回原 S6-13 所加 āyatana，并删去 dhātu，使“处、界、缘起中的因素”全组不注，与同注中不注的“五蕴”及泰文四项同列一致。原 S6-13 方向（补齐）不当：EN 只注 dhātu 是 EN 版式。
- th_pali（对上泰文句）：泰文 09-principles-attaining-nibbana.txt L1265：「คำบาลีว่า “ภูต” อรรถกถาว่าหมายถึงขันธ์ ๕; … อาจแสดงได้หลายแง่ เช่น ตามแนวขันธ์ ๕ ตามแนวอายตนะ ตามแนวธาตุ และตามแนวปัจจัยหรือปฏิจจสมุปบาท (สํ.อ.๒/๗๘)」——五蕴、处、界、缘起四项同列，均为泰文转写名、无单项巴利；补充遍据此改为“处、界或缘起中的因素”全组不注（与同注里不注的“五蕴”一致），撤回原 S6-13 所加 āyatana 并删 dhātu。
- en：EN FN162：'…for example as the sense spheres, the elements ( dhātu ), or as the factors in Dependent Origination'——EN 只注 dhātu；CN 按 T40-11 整组统一，取“全组不注”。
- norms：T40-11（组内对称；同注中“五蕴”本就不注）。拉丁词变化已在 latin-allow.json 更新 awakened L2733 条。
- cn_reader：“处、界或缘起中的因素”三项都是读者熟悉的词，全不带括注读起来最顺；只给“界”挂 dhātu，像是特别强调。

### S6-14 `path-factors-of-wisdom.md` L89（T40-12）

- 改前：十种业行（kamma-patha）
- 改后：十种业道（kamma-patha）
- 依据：正文把 kamma-patha 写成「业行」，同章脚注 5 与词表均作「业道」；业行（kamma）是另一个词。改正文对齐脚注。
- th_pali（对上泰文句）：泰文 14-path-factors-of-wisdom.txt L131：「ในกรรมบถ ท่านจัดทิฏฐิเข้าเป็นมโนกรรม…」；L158 脚注：「เป็นมโนกรรม ในกรรมบถ…」——身、语、意三业同列；CN 括注对称。
- en：EN 正文 "ten courses of action (kamma-patha)"；本书词表 kusala-kammapatha＝十善业道。
- norms：T40-12：正文与脚注同词；词表一致（业道）。
- cn_reader：「十种业道」是读者熟悉的说法；「业行」反而容易与「业」混淆。

### S6-15 `awakened-beings.md` L2415（T40-12）

- 改前：警惕将“不净（paṭikkūla）”一词解释得过于狭隘，只理解为“肮脏”或“令人厌恶”。经文中在不净中观见非不净的例子
- 改后：警惕将“可厌（paṭikkūla）”一词解释得过于狭隘，只理解为“肮脏”或“令人恶心”。经文中在可厌中观见不可厌的例子
- 同条另一处：同样，从无常的角度或通过分析其组成元素来看待通常被认为是美丽的人或物，则是在非不净中观见不净的例子 → 同样，从无常的角度或通过分析其组成元素来看待通常被认为是美丽的人或物，则是在不可厌中观见可厌的例子
- 依据：正文引文为「可厌／不可厌」（如愿我在可厌的事物中，作不可厌想而住），脚注 56 却用「不净／非不净」，并把可厌的释义写成「令人厌恶」（与可厌同义反复）；脚注改用正文词，并把「disgusting」译为「令人恶心」。
- 补充遍：补充遍复核（不改）：“令人恶心”保留——对齐为“可厌”之后若仍写“令人厌恶”，就成了“可厌……只理解为令人厌恶”的同义反复；EN 为 disgusting；泰文只举 สกปรก（肮脏），没有第二个词，CN 跟 EN 补出的这一项用“令人恶心”最贴。
- th_pali（对上泰文句）：泰文 06-nibbana-supreme-peace.txt L1330–1333 正文用 ปฏิกูล／ไม่ปฏิกูล；L1357 脚注：「คำว่า “ปฏิกูล” ไม่พึงมองความหมายแคบๆ อย่างที่มักเข้าใจทำนองว่าสกปรก …」——泰文脚注与正文用同一个词 ปฏิกูล，支持 CN 脚注与正文统一用“可厌”；泰文只举“肮脏”（สกปรก），CN 的“令人恶心”跟 EN 'disgusting'。
- en：EN fn56：repulsive／non-repulsive，“dirty”“disgusting”；CN 版把 repulsive 译作「可厌」。
- norms：T40-12：正文与脚注译名一致；脚注数量、编号、锚点不变；glossary 中 paṭikkūla-manasikāra 为厌逆作意，与「可厌」同系。
- cn_reader：「可厌」对「不可厌」与上方引文一一对应；「不净」会让读者以为是在讲不净观。

### S6-16 `calm-and-insight.md` L1336（T40-12）

- 改前：（不包括空间遍处）
- 改后：（不包括虚空遍处）
- 依据：正文说「光遍处和虚空遍处以外的八种遍处禅」，脚注 92 却写「空间遍处」；改脚注对齐正文。
- th_pali（对上泰文句）：泰文 09-principles-attaining-nibbana.txt L586 正文：「(คือยกเว้นอาโลกกสิณและอากาสกสิณ)923」；脚注 923（L608–610）：「วิสุทฺธิ.ฏีกา ๒/๒๔๘ แสดงเหตุผลว่า ไม่ใช้อากาสกสิณ … เว้นอากาสกสิณ ดู วิสุทฺธิ.๒/๑๓๒」——正文与脚注用同一个“虚空遍”（อากาสกสิณ），支持 CN 脚注对齐正文译名。
- en：EN fn92 为 "(excluding the space kasiṇa)"；CN 正文已作虚空遍处。
- norms：T40-12：脚注对齐正文；虚空与无色界「空无边处」的「空」对应关系不改。
- cn_reader：「虚空遍处」是读者在正文刚读到的词。

### S6-17 `the-supernatural-and-the-divine.md` L797（T40-12）

- 改前：魔罗的领域或帝国 = māra-dheyya
- 改后：魔罗的势力范围 = māra-dheyya
- 依据：正文已译「势力范围」，脚注 43 保留英文版的「领域或帝国」，两者对不上；脚注先用正文词，再说明英文版用词。
- 补充遍：补充遍改订（S6-17r）：删去“（英文版作‘领域或帝国’）”。泰文脚注本身就是“魔的势力范围”（เขตอำนาจของมาร），与 CN 正文一致，无须再交代英文版的说法。
- th_pali（对上泰文句）：泰文 20-the-supernatural-and-the-divine.txt L686：「เขตอำนาจของมาร เรียกว่า มารไธย (มารเธยฺย); ดู ม.อ.๑/๔๕; สุตฺต.อ.๑/๕๔」——“魔的势力范围”，与 CN 正文“势力范围”相合；补充遍据此删去“英文版作‘领域或帝国’”的附注，脚注直接用正文词。
- en：EN FN43：'Māra’s domain or empire = māra-dheyya'——EN 说法与泰文“势力范围”同义；CN 不需另注英文版。
- norms：T40-12；不新增拉丁词。
- cn_reader：脚注直接用正文词“势力范围”，读者不必再读一段关于英文版的说明。

### S6-18 `wise-reflection.md` L1980（T40-12）

- 改前：“日日吉祥之人”是对 bhaddekaratta 的翻译
- 改后：“日日吉祥者”是对 bhaddekaratta 的翻译
- 依据：正文偈颂译作「日日吉祥者」，脚注 58 第一处写「日日吉祥之人」；改脚注。后两处「一夜吉祥之人」「每夜都带来好运之人」为字面义与另译，不改。
- th_pali（对上泰文句）：泰文 13-wise-reflection.txt L1956–1957：「(ผู้มีแต่ละวันเจริญดี แปลจาก ภทฺเทกรตฺต ซึ่งแปลโดยพยัญชนะว่า ผู้มีราตรีเดียวเจริญ จะแปลว่า ผู้มีแต่ละราตรีนำโชค ก็ได้)」——泰文脚注先给正文用的译名（ผู้มีแต่ละวันเจริญดี），再给字面义；CN 脚注首个引语对齐正文“日日吉祥者”。
- en：EN fn58："One who prospers each and every day" is a translation of bhaddekaratta。
- norms：T40-12：脚注所引的译名与正文一致；字面义与另译保留。
- cn_reader：正文是「日日吉祥者」，脚注同词，读者不必停下来比对。

### S6-19 `awakened-beings.md` L2583（T40-12）

- 改前：请注意，这里的“随顺忍（anulomikā khanti）”被翻译为“有助于证悟真理的考察”。
- 改后：请注意，正文“导向证悟真理的随顺忍（anulomikā khanti）”一语，原书译作“有助于证悟真理的考察”。
- 依据：正文引文是「导向证悟真理的随顺忍」，并没有「有助于证悟真理的考察」这一译法；脚注原句读起来像是在说正文译法，其实是英文版译法。改成明示「英文版译为」。
- 补充遍：补充遍改订（S6-19r）：泰文脚注说明这是作者本人的译法（ในที่นี้แปลคำ “อนุโลมิกา ขนฺติ” ว่า ข้อพินิจที่เกื้อแก่การบรรลุสัจจะ），“英文版译为”不准确；改为“原书译作”，并点明 CN 正文写作“导向证悟真理的随顺忍”。
- th_pali（对上泰文句）：泰文 06-nibbana-supreme-peace.txt L2003 正文：「พินิจที่เกื้อแก่การบรรลุสัจจะ (อนุโลมิกาขันติ)」；L2059 脚注：「พึงสังเกตว่า ในที่นี้แปลคำ “อนุโลมิกา ขนฺติ” ว่า ข้อพินิจที่เกื้อแก่การบรรลุสัจจะ…」——这是作者本人的译法，不是英文版的；补充遍把“英文版译为”改为“原书译作”，并点明正文写作“导向证悟真理的随顺忍”。
- en：EN FN112：'Note that anulomikā khanti is translated here as ’investigation conducive to the realisation of truth’.'——EN 跟随原书译法。
- norms：T40-12；不新增拉丁词。
- cn_reader：读者在正文看到的是“导向证悟真理的随顺忍”，脚注先指出这一语，再说原书怎么译，前后对得上。

### S6-20 `calm-and-insight.md` L1237（T40-12）

- 改前：此处将术语 viggahita 翻译为“兴奋激动”，与 VismṬ.
- 改后：此处英文版将术语 viggahita 翻译为“兴奋激动”，与 VismṬ.
- 同条另一处：Maggāmaggañāṇadassanavisuddhiniddesavaṇṇanā, Vipassanupakkilesakathāvaṇṇanā 一致。 → Maggāmaggañāṇadassanavisuddhiniddesavaṇṇanā, Vipassanupakkilesakathāvaṇṇanā 一致。中文正文作“所攫”。
- 依据：正文已译「被……掉举所攫」（viggahita＝所攫），脚注 59 却说本书把 viggahita 翻译为「兴奋激动」。脚注改为「英文版」的译法并保留与 VismṬ. 一致；另在句末补「中文正文作“所攫”」。
- 补充遍：补充遍后已将脚注 59 写入 pending-items.md 开放栏为 P-026；书稿仍不改。推荐为只改脚注的短写法（「此处正文将术语 viggahita 译为“所攫”」），不另加解释，不把 VismṬ. 说成「所攫」的依据。选项全文与推荐见第 6 节及 pending-items.md。推荐在用户确认前不得写入书稿。
- th_pali（对上泰文句）：泰文 09-principles-attaining-nibbana.txt L142–143 正文：「๔. ธัมมุทธัจจวิคคหิตมานัส วิธีปฏิบัติเมื่อจิตถูกชักให้เขวด้วยธรรมุธัจจ์ คือความฟุ้งซ่านธรรม หรือตื่นธรรม …881」；脚注 881（L165–166）：「…คำว่า “วิคคหิต” ได้แปลว่า ชักให้เขว หรือเขว ตามแนววิสุทฺธิ.ฏีกา ๓/๕๑๐」——泰文正文和脚注都用“被牵引而偏离”（ชักให้เขว），两处一致。本条（第四种修习的正文标题与脚注 59）列为方向性选择，见 increment.md 第 6 节，不改。
- en：EN fn59："The term viggahita is here translated as ’excited and agitated’ in line with VismṬ."
- norms：T40-12：脚注与正文对齐，不动正文（B09 已定的「所攫」）；是否改回「兴奋掉举」见本步说明（备选 B，未开 P）。
- cn_reader：正文「被……掉举所攫」读起来自然；脚注老实说明英文版用词，读者不会以为正文里有“兴奋激动”四字。

### S6-21 `happiness.md` L2599（T40-12）

- 改前：“束缚于世间的系缚”是 visattikā 的翻译
- 改后：“束缚众生于世间的羁绊”是 visattikā 的翻译
- 依据：正文作「束缚众生于世间的羁绊」，脚注 57 引成「束缚于世间的系缚」，缺「众生」且「羁绊／系缚」不同；改脚注对齐正文。
- th_pali（对上泰文句）：泰文 22-happiness-1.txt L1004 正文：「พ้นโยงใยที่เหนี่ยวพันให้ติดอยู่ในโลกไปได้แล้ว2126」；L1017 脚注：「(โยงใยที่เหนี่ยวพันให้ติดอยู่ แปลเอาความจากคำว่า “วิสัตติกา” …)」——脚注直接重复正文词，支持 CN 脚注对齐正文。
- en：EN fn57：’The bonds that bind one to the world’ is a translation of visattikā。
- norms：T40-12：脚注引用词与正文逐字一致。
- cn_reader：读者能在正文里直接找到脚注所说的词。

### S6-22 `wise-reflection.md` L1926（T40-12）

- 改前：“事物之源”是 yoniso 的翻译。义注以崇高、理想化的角度解释《巴利三藏》中的这段话，指出此处的“调查事物”指的是
- 改后：“事物的根源”是 yoniso 的翻译。义注以崇高、理想化的角度解释《巴利三藏》中的这段话，指出此处的“考察事物”指的是
- 依据：正文引文为「应当考察事物的根源」，脚注 40 写「事物之源」「调查事物」；改成「事物的根源」「考察事物」。
- th_pali（对上泰文句）：泰文 13-wise-reflection.txt L1316 正文：「“พึงวิจัยธรรมให้ถึงต้นเค้า จึงจะเข้าใจอรรถแจ้งชัดด้วยปัญญา”1339」；脚注 1339：「(ให้ถึงต้นเค้า แปลจาก โยนิโส) …」——脚注重复正文词“到根源”，支持 CN 对齐。
- en：EN fn40："’The source of things’ is a translation of yoniso… an investigation of things here refers to…"
- norms：T40-12：脚注引用的词与正文一致；不改脚注结构与出处。
- cn_reader：正文是「考察事物的根源」，脚注同词，更贴。

### S6-23 `path-factors-of-virtuous-conduct.md` L2101（不顺）

- 改前：译者注：本注出自英文译者。我在此将“法”（Dhamma）翻译为“究竟真理”，因此指 paramattha-sacca
- 改后：译者注：英文译者在此把“法”（Dhamma）译为“究竟真理”，中文正文作“法”。这里指 paramattha-sacca
- 依据：正文是「普遍层面，即法的层面」，脚注 74 的第一人称「我在此将“法”翻译为“究竟真理”」说的是英文译者的译法，与中文正文不符，读者会以为正文用了「究竟真理」；改成明示英文版译法，并交代中文正文作「法」。
- 补充遍：补充遍改订（S6-23r，不顺）：原 S6-23 留下“译者注：本注出自英文译者。英文版……”两处重复交代来源；合并为一句“英文译者在此把……”，句中只用一个冒号。
- th_pali（泰文无此译者注）：泰文无此译者注（EN 原文为 'Trans.:' 英译者注）。对应泰文正文 15-path-factors-of-virtuous-conduct.txt L474：「๑) ศีลในระดับที่เป็นธรรม (ธรรมขั้นศีล) …」——泰文正文作“法”（ธรรม），与 CN 正文“法”一致。
- en：EN FN74：'Trans.: note that I am translating Dhamma here as ’absolute truth’, thus referring to paramattha-sacca …'——第一人称“我”是英译者。
- norms：CN 读者视角优先；不新增拉丁词；冒号只用一个。
- cn_reader：“本注出自英文译者”与“英文版”说的是同一件事，读者会觉得啰嗦；一句交代清楚。

### S6-24 `awakened-beings.md` L3009（T40-12）

- 改前：“家族领袖”译自 kula-pati
- 改后：“家长”译自 kula-pati
- 依据：正文引文作「虔诚的家长」，脚注 254 写「家族领袖」；脚注与正文同词。
- th_pali（对上泰文句）：泰文 18-a-noble-life-essay1.txt L1362 正文：「หัวหน้าครอบครัว หัวหน้าวงศ์ตระกูล หัวหน้าสถาบันและกิจการต่างๆ…」；L1385–1388 脚注：「คำว่าหัวหน้าตระกูล มาจาก กุลปติ คือ กุลบดี; …」——脚注重复正文词“家族之长”，支持 CN 对齐。
- en：EN fn254："’Family leader’ is translated from kula-pati"。
- norms：T40-12：脚注引用词与正文一致；其余说明不变。
- cn_reader：读者在脚注里看到的词与正文引文一致。

### S6-25 `awakened-beings.md` L2910（T40-12）

- 改前：在“尚未达到觉醒阶段的圣弟子”或“未觉悟的圣弟子”
- 改后：在“尚未达到觉悟阶段的圣弟子”或“未觉悟的圣弟子”
- 依据：正文作「尚未达到觉悟阶段的“圣”弟子」，脚注 221 引成「觉醒阶段」；书中统一用「觉悟」，改脚注。
- th_pali（泰文未找到）：泰文未找到对应句：已在 06–09 章及全书检索 อริยสาวก 相关表述，未找到与 EN FN221 对应的脚注；本条只按 EN 与 CN 正文判断。
- en：EN fn221："noble disciples who have not yet reached a stage of awakening"；CN 书中「awakening」多作觉悟。
- norms：T40-12：脚注引用词与正文一致；脚注二次括注不改。
- cn_reader：「觉悟」是全书用词。

### S6-26 `calm-and-insight.md` L1231（T40-12）

- 改前：此处的“从禅那中出离”，与义注
- 改后：此处的“出定”，与义注
- 依据：脚注 57 所说的「从……出」对应正文「每个禅那出定后」，用词应为「出定」；脚注原作「出离」。后面引义注的“出离由该等至所增强的心识状态”是义注引文，不改。
- 补充遍：补充遍改订（S6-26r）：原改为“从禅那中出定”，但锚点正文是“每个禅那出定后”，引语并非原样；改为正文原词“出定”。
- th_pali（对上泰文句）：泰文 09-principles-attaining-nibbana.txt L102–104 正文：「…จะออกจากฌานสมาบัตินั้นๆ ก่อนแล้ว จึงพิจารณาสังขารธรรม…879」；脚注 879（L124 起）：「คำว่าออกจากสมาบัติในกรณีนี้ เทียบกับความหมายชั้นอรรถกถา หมายถึง…」——泰文脚注引的是“出定”（ออกจากสมาบัติ）这个词本身；补充遍把引语改为正文用词“出定”。
- en：EN FN57：'’Emerging from the jhānas’ here corresponds with the commentarial explanation…'
- norms：T40-12。
- cn_reader：引号里的词要能在正文原样找到，读者才知道注的是哪一个词。

### S6-27 `dependent-origination.md` L2245（T40-12）

- 改前：这里的“外部名色”代表了意识可体验的整个领域
- 改后：这里的“外在的名色”代表了意识可体验的整个领域
- 依据：正文引文为「此身与外在的名色」，脚注 46 写「外部名色」；改脚注。
- th_pali（泰文无此译者注）：泰文无此译者注（EN 'Trans.' 注）。对应泰文正文 04-dependent-origination.txt L1028：「กายนี้นั้นเอง กับนามรูปภายนอก จึงมีเป็น ๒ อย่าง」。
- en：EN fn46：’external name-and-form’。
- norms：T40-12：脚注引用的词与正文一致；译者注与出处不变。
- cn_reader：读者可直接把脚注与正文引文对上。

### S6-28 `dependent-origination.md` L2266（T40-12）

- 改前：这里的“通过眼睛所知”指的是直接的看这个动作。在这种情况下，它指的是看到玫瑰的颜色、形状等，而不将所见解释为“玫瑰”。“通过意门”指的是
- 改后：这里的“经由眼睛所认识”指的是直接的看这个动作。在这种情况下，它指的是看到玫瑰的颜色、形状等，而不将所见解释为“玫瑰”。“经由意门”指的是
- 依据：正文作「经由眼睛或“意门”所认识的玫瑰」，脚注 53 引成「通过眼睛所知」「通过意门」；改脚注对齐正文。
- th_pali（泰文无此译者注）：泰文无此译者注（EN 'Trans.' 注）。对应泰文正文 04-dependent-origination.txt L1306–1307：「ดอกกุหลาบที่มีอยู่ ก็คือดอกกุหลาบที่กำลังถูกรับรู้ทางจักษุประสาท หรือทางมโนทวารในขณะนั้นๆ」。
- en：EN fn53："’known through the eye’… ’by way of the mind-door’"。
- norms：T40-12：脚注引用词与正文一致。
- cn_reader：读者可以在正文里直接看到同样的两个词。

### S6-29 `dependent-origination.md` L2494（T40-12）〔补充遍改回（S6-29r）〕

- 改前：“清净者”一词是巴利语 brāhmaṇa 的翻译
- 改后：“清净者”一词是巴利语 brāhmaṇa 的翻译
- 依据：正文引文作「真理向清净、精进而禅修的人显现」，脚注 129 的锚点紧跟在「清净」之后，脚注却写「清净者」；改成「清净」。
- 补充遍：补充遍撤回原 S6-29，恢复基线“清净者”：泰文偈颂和脚注都用名词 วิสุทธชน（清净之人），EN 'purified one'；锚点偈颂 CN 为“清净……的人”，本身就是名词义，“清净者”与之对应。原 S6-29 删“者”不当。
- th_pali（对上泰文句）：泰文 04-dependent-origination.txt L2700 偈颂：「ธรรมทั้งหลายปรากฏแก่วิสุทธชน ผู้มีความเพียรเพ่งอยู่」；脚注 390（L2726）：「คำบาลีเดิมว่า “พฺราหฺมณ” … ใช้คำแปลว่า “วิสุทธชน” …」——泰文偈颂和脚注都用名词“清净之人”（วิสุทธชน）；EN 'purified one'。补充遍据此撤回 S6-29，恢复脚注“清净者”。
- en：EN FN129：'’Purified one’ is a translation of the Pali brāhmaṇa…'——名词。
- norms：T40-12；对基线零改动。
- cn_reader：“‘清净’一词是 brāhmaṇa 的翻译”读起来像形容词；brāhmaṇa 是人，“清净者”才对。

### S6-30 `nibbana-supreme-peace.md` L1516（T40-12）

- 改前：此处的“自我教义”正是对自我信念的执取
- 改后：此处所说对自我见的执着，就是执取自我见（attavādupādāna）。
- 依据：正文引文为「我未曾见过任何自我见」，脚注 94 写「自我教义」（来自英文 doctrine of self）；改成正文词「自我见」。
- 补充遍：补充遍改订（S6-30r）：原 S6-30 只把“自我教义”改为“自我见”，后半“对自我信念的执取”仍是本章没有的译法；泰文脚注说正文这一说法“就是 อัตตวาทุปาทาน”，本章 L969 已用“执取自我见（attavādupādāna）”，整句对齐。
- th_pali（对上泰文句）：泰文 10-conclusion-nibbana.txt L663–664 正文：「“เรามองไม่เห็นความยึดถือวาทะว่ามีว่าเป็นอัตตา อย่างใด ที่เมื่อยึดติดถือมั่นเข้าแล้ว …”1024」；脚注 1024：「…ความยึดถือวาทะว่ามีว่าเป็นอัตตา คือ อัตตวาทุปาทาน แปลสั้นว่า ลัทธิอัตตา…」——脚注直接说“正文这个‘执持自我之说’就是 attavādupādāna”；补充遍把 CN 脚注改成“此处所说对自我见的执着，就是执取自我见（attavādupādāna）”，用词与正文及本章 L969 一致。
- en：EN FN94：'Here, the ’doctrine of self’ is precisely an attachment to the belief in self ( attavādupādāna ).'
- norms：T40-12；与本章 L969 术语一致；不新增拉丁词。
- cn_reader：正文说“执着于它（自我见）”，脚注说“这就是执取自我见”，读者一眼看出两者是同一回事。

### S6-31 `wise-reflection.md` L1869（T40-12）

- 改前：yoniso-upaparikkhā（“彻底调查”）
- 改后：yoniso-upaparikkhā（“仔细考察”）
- 依据：正文引文作「仔细考察它」，脚注 21 用「彻底调查」；改脚注对齐正文。
- th_pali（对上泰文句）：泰文 13-wise-reflection.txt L932：「ในสูตรนี้ใช้คำ โยนิโสอุปปริกขา แทน โยนิโสมนสิการ = ตรวจดูโดยตลอด」——脚注释义与正文“仔细考察”对应，支持 CN 对齐。
- en：EN fn21："yoniso-upaparikkhā (’thorough investigation’)"。
- norms：T40-12：脚注与正文同词。
- cn_reader：读者读到脚注，对应上方「仔细考察」。

### S6-32 `calm-and-insight.md` L1219（T40-12）

- 改前：“若他安住（于初禅）”译自巴利文：so tattha ṭhito
- 改后：“如果他安住于此”译自巴利文：so tattha ṭhito
- 依据：正文引文为「如果他安住于此〔初禅〕」，脚注 53 引成「若他安住（于初禅）」（S5 已记为留给 S6 的 T40-12）；改成正文的词。「于初禅」的说明由其后义注引文承担。
- th_pali（对上泰文句）：泰文 09-principles-attaining-nibbana.txt L75：「“เธอดำรงอยู่ใน (ปฐมฌาน) นั้น” แปลจากบาลีว่า “โส ตตฺถ ฐิโต” แปลตามตัวว่า “เธอดำรงอยู่ในนั้น” …」——脚注先重复正文译文再给字面义，支持 CN 对齐正文。
- en：EN fn53："’If he sustains (the first jhāna)’ is translated from the Pali: so tattha ṭhito"。
- norms：T40-12；T40-10 的〔〕只用于正文引文中的编辑增补，脚注引用词用正文词。
- cn_reader：读者可对应正文的「如果他安住于此」，脚注后文立即说明「此」是初禅。

### S6-33 `awakened-beings.md` L2394（T40-12）

- 改前：代替“已修习者（bhāvitatta）”
- 改后：来代替 bhāvitatta，特别是
- 依据：正文第 231 行把 bhāvitatta 译作「已修习自身者」，脚注 49 写「已修习者」；改脚注对齐正文。
- 补充遍：补充遍改订（S6-33r）：原 S6-33 把“已修习者”改为“已修习自身者”，是对齐到 fn43 的锚点 L231，锚点错位；fn49 锚点在 L294，该处正文只写 bhāvitatta。改为不挂任何汉译名，直接用 bhāvitatta。
- th_pali（对上泰文句）：泰文 06-nibbana-supreme-peace.txt L973–974（脚注 597）：「บางทีใช้คำอื่นที่มีความหมายเหมือนกัน โดยเฉพาะ “อตฺตทนฺต” (ผู้ฝึกตนแล้ว) …」——泰文本脚注不给 bhāvitatta 任何汉译式标签；锚点所在正文 L294 的 CN 也只写 bhāvitatta。补充遍据此改为“来代替 bhāvitatta”，不再挂“已修习自身者”（原 S6-33 对齐到了 fn43 的锚点 L231，锚点错位）。
- en：EN FN49：'Occasionally other terms with similar meanings are used instead of bhāvitatta, in particular attadanta…'——EN 也只用巴利。
- norms：T40-12（以本脚注自己的锚点 L294 为准）；不新增拉丁词。
- cn_reader：锚点正文只写 bhāvitatta，脚注再造一个汉译名会让读者以为前文提过；直接用原词最清楚。

### S6-34 `calm-and-insight.md` L291（T40-11）〔补充遍〕

- 改前：无所有处定（ākiñcaññāyatana）；非想非非想处定；十遍处禅
- 改后：无所有处定（ākiñcaññāyatana）；非想非非想处定（nevasaññānāsaññāyatana）；十遍处禅
- 依据：四无色定是同一组四个正式名；补充遍前前三项带括注、第四项“非想非非想处定”因本章 L238 已注而按 1.2 不复注，组内不对称。按补充遍确定的规则（正式并列组内对称优先于 1.2 的不复注，与 happiness L2406 同一标准）补齐第四项。
- th_pali（对上泰文句）：泰文 09-principles-attaining-nibbana.txt L174–175：「…ด้วยอำนาจอากาสานัญจายตนสมาบัติ วิญญาณัญจายตนสมาบัติ อากิญจัญญายตนสมาบัติ เนวสัญญานาสัญญายตนสมาบัติ ก็ดี」——四项同列、完全对称；巴利 nevasaññānāsaññāyatana 与本章 L238 已用拼写一致。
- en：EN E139 只给前两项括注（ākāsānañcāyatana、viññāṇañcāyatana），后两项不注；EN 本身不对称，CN 不随 EN。
- norms：T40-11 并列名相加注对称；1.2 首次括注同章后文不复注——两条在正式并列组内冲突时，组内对称优先（与 S6-07 happiness L2406 同一标准）。新增拉丁词已在 latin-allow.json 更新 calm L291 条。
- cn_reader：读者在一行里看到三个定名带巴利、第四个不带，会以为第四项不同类或漏注；补齐后四项一眼对称。

### S6-35 `awakened-beings.md` L2376（T40-12）〔补充遍〕

- 改前：“已修习者（bhāvitatta）”指已发展自身并安住于此修习的人
- 改后：bhāvitatta 指已发展自身、安住于这种修习的人
- 依据：fn43 锚点在 L231，正文给的是“已修习自身者”或“自我修习者”两个译名；脚注后半句却用第三个译名“已修习者（bhāvitatta）”。改为直接用巴利 bhāvitatta 作主语，与 EN 'A bhāvitatta refers to…' 同构，不再引入正文没有的译名。
- th_pali（对上泰文句）：泰文 06-nibbana-supreme-peace.txt L801 正文：「“ภาวิตัตต์” ซึ่งแปลได้ตรงตัวว่า “ผู้มีตนที่พัฒนาแล้ว” หรือ “ผู้ได้พัฒนาตนแล้ว”590」；脚注 590（L812–813）：「…จากคำบาลีว่า “ภาวิตตฺโต” = อตฺตานํ ภาเวตฺวา วฑฺเฒตฺวา ฐิโต (“ภาวิตัตต์” หมายความว่า ผู้ได้เจริญ คือได้พัฒนาตน ดำรงอยู่แล้ว), สํ.อ.๑/๑๙๖」——泰文脚注用原词 ภาวิตัตต์ 作主语解释，不另造译名。
- en：EN FN43：'A bhāvitatta refers to one who has developed oneself and abides in this development; SA. I. 207.' 以巴利作主语。
- norms：T40-12 脚注与正文译名一致；不新增拉丁词（bhāvitatta 原有）。
- cn_reader：正文刚给了两个译名，脚注再冒出“已修习者”会让读者以为是第三种说法；直接写 bhāvitatta 指什么，读起来清楚。

### S6-36 `awakened-beings.md` L2733（T40-12）〔补充遍〕

- 改前：义注将这里的“已生（bhūta）”定义为五蕴。义注师声称这只是描述有学和无学修行方式的一种方法。事实上，“已生（bhūta）”在这里
- 改后：义注将这里的“已生成的（bhūta）”定义为五蕴。义注师声称这只是描述有学和无学修行方式的一种方法。事实上，“已生成的”在这里
- 依据：fn162 锚点正文引语是“这是已生成的。”，脚注却写“已生（bhūta）”，两处译名不同；第二处又重复挂 bhūta。改为“已生成的（bhūta）”，第二处只写“已生成的”。
- th_pali（对上泰文句）：泰文 09-principles-attaining-nibbana.txt L1265：「คำบาลีว่า “ภูต” อรรถกถาว่าหมายถึงขันธ์ ๕; …」——泰文脚注以巴利 ภูต 起头，不另造汉译式标签；CN 用正文同一译名。
- en：EN FN162：'The commentaries define bhūta (’has come to be’) here as…; In fact, bhūta here can be defined in many ways…'——EN 第二处只写 bhūta，不再加注释义。
- norms：T40-12；1.2 同一脚注内不重复括注。拉丁词减少一处 bhūta，已在 latin-allow.json 更新 awakened L2733 条。
- cn_reader：读者从正文“已生成的”跳到脚注，看到同一个词，才知道注的是哪一句。

### S6-37 `awakened-beings.md` L2406（T40-12）〔补充遍〕

- 改前：这里的“身修习（kāya-bhāvanā）”指观禅（vipassanā）的修习，而“心修习（citta-bhāvanā）”
- 改后：这里的“身的修习（kāya-bhāvanā）”指观禅（vipassanā）的修习，而“心的修习（citta-bhāvanā）”
- 依据：fn53 锚点正文 L447–451 作“身的修习（kāya-bhāvanā）”“心的修习（citta-bhāvanā）”，脚注作“身修习”“心修习”，对齐正文。
- th_pali（只找到相关段）：泰文 06-nibbana-supreme-peace.txt L953–954：「…ภาวนา ๔ อันได้แก่ กายภาวนา (การพัฒนากาย) ศีลภาวนา (การพัฒนาศีล) จิตตภาวนา (การพัฒนาจิต) และ ปัญญาภาวนา (การพัฒนาปัญญา)」——“身的发展／心的发展”，泰文本脚注（义注 MA. II. 285）未找到逐句对应。
- en：EN FN53：'kāya-bhāvanā here refers to insight meditation ( vipassanā ), while citta-bhāvanā refers to concentration…'。
- norms：T40-12。
- cn_reader：正文“身的修习”在脚注里变成“身修习”，读者会以为是另一个术语；统一后不再分心。

### S6-38 `awakened-beings.md` L2790（T40-12）〔补充遍〕

- 改前：关于“多闻者（sutavant）”、“圣弟子（ariya-sāvaka）”
- 改后：关于“闻法者（sutavant）”、“圣弟子（ariya-sāvaka）”
- 依据：fn181 锚点正文 L1408 作“闻：‘闻法者’”，脚注作“多闻者（sutavant）”，对齐正文。
- th_pali（只找到相关段）：泰文未找到逐句对应：本注对应泰文附录（00-front-matter.txt L833 目录：「บันทึกที่ ๑: ความหมายของ สุตวา อริยสาวก และอริยธรรม เป็นต้น」）；18-a-noble-life-essay1.txt L109：「…เป็นสุตวา อริยสาวก หรืออริยสาวกผู้มีสุตะ คือได้เรียนรู้อริยธรรม…」——sutavant 取“闻、有所闻”之义。
- en：EN FN181：'On ’learned ones’ ( sutavant ), ’noble disciples’ ( ariya-sāvaka ), and the ’noble Dhamma’…'。EN 用 learned，CN 正文已译“闻法者”。
- norms：T40-12。
- cn_reader：正文说“闻法者”，脚注叫“多闻者”，读者会疑心是两种人。

### S6-39 `awakened-beings.md` L2832（T40-12）〔补充遍〕

- 改前：关于多闻圣弟子是善凡夫（kalyāṇa-puthujjana）的
- 改后：关于多闻圣弟子是贤善凡夫（kalyāṇa-puthujjana）的
- 依据：fn195 锚点正文 L1501 作“贤善凡夫（kalyāṇa-puthujjana）”，脚注作“善凡夫”，对齐。
- th_pali（只找到相关段）：泰文 18-a-noble-life-essay1.txt L250：「…เรียกว่าเป็นกัลยาณปุถุชน1793 เป็นผู้มีศีล มีกัลยาณธรรม…」；17-four-noble-truths.txt L756：「…ก็ได้ชื่อว่าเป็น กัลยาณปุถุชน คือ…」——泰文本脚注未找到逐句对应；术语 กัลยาณปุถุชน 全书一致。
- en：EN FN195：'For learned noble disciples who are kalyāṇa-puthujjana…'。
- norms：T40-12；附注 7.6 标题即“贤善凡夫”。
- cn_reader：正文与附注都叫“贤善凡夫”，脚注少一个字，读者会以为是别的说法。

### S6-40 `awakened-beings.md` L1545（T40-12）〔补充遍〕〔改订（撤回正文，改脚注）〕

- 改前：他遇到了善人（sappurisa），并善于修习其法。
- 改后：他遇到了善人（sappurisa），并善于修习其法。（正文恢复基线，本条对正文无净改动）
- 同条另一处 L2856：和善士（sappurisa）的信息 → 和善人（sappurisa）的信息
- 依据：补充遍把经文引文「善人」改成「善士」去迁就脚注 203，却与本章附录三散文「善人」不一致。词表是「正人（善士亦可，依所在章节）」，并未规定本章必须用「善士」。T40-12 应以正文与附录为准，改脚注去对齐，不改正文引文。
- 补充遍：改订：撤回补充遍对正文引文 L1545 的改动，恢复基线「他遇到了善人（sappurisa）」；改脚注 203「善士（sappurisa）」为「善人（sappurisa）」，对齐正文与本章附录三（L2043、L2047 散文用「善人」）。不改链接里的经名，不改附录三。
- th_pali（只找到相关段）：泰文未找到本经引文的逐句对应；03-three-characteristics.txt L2907 同一经文套语：「…ได้พบเห็นสัตบุรุษทั้งหลาย ฉลาดในสัปปุริสธรรม…」——泰文统一用 สัตบุรุษ，不区分「善人／善士」。
- en：EN FN203：'For more information on sutavā ariyasāvaka , ariya-dhamma , and sappurisa , see Appendix 3.'——EN 脚注不给 sappurisa 的英译；附录三的中文散文用「善人」。
- norms：T40-12：脚注对齐正文；经文引文不迁就脚注。词表 sappurisa：正人（善士亦可，依所在章节）〔B10 用户确认〕，没有规定本章必须用「善士」。不改链接经名，不改附录三。
- cn_reader：读者从引文跳到附录三，两处都是「善人」，脚注也说「善人」，才对得上；改经文去迁就脚注，反而和附录对不上。

### S6-41 `awakened-beings.md` L2748（T40-12）〔补充遍〕〔改订〕

- 改前：巴利语“我仍然体验到‘我是’的念头”是 asmīti adhigataṁ，而“但我没有将〔其中任何东西〕视为‘此我是’”是
- 改后：巴利语“我心中仍有与这五取蕴相关的‘我是’的念头”是 asmīti adhigataṁ，而“但我没有将〔它们中的任何一个〕视为‘我就是这个’”是
- 同条另一处 L2748：这句话被翻译为：我仍然体验到“我是”的念头……而且我尚未停止将〔它们〕视为“此我是”。 → 这句话被翻译为：我心中仍有与这五取蕴相关的“我是”的念头……而且我尚未停止将〔它们〕视为“我就是这个”。
- 依据：fn167 锚点正文 L1326：「贤友们，我心中仍有与这五取蕴相关的“我是”的念头，但我没有将〔它们中的任何一个〕视为“我就是这个”。」脚注里指向中文正文的引语应是连续原句，不得用省略号拆开。
- 补充遍：改订：补充遍把指向中文正文的引语用省略号略去「与这五取蕴相关的」。对照基线 5e787c3／c661765：首句原无省略号；缅甸版译句里「念头」后的省略号是原有的（「我仍然体验到“我是”的念头……而且……」）。指向正文的那句补回「与这五取蕴相关的」，去掉这个新加的省略号。缅甸版译句里同一处省略号也是补充遍新加、原意是引中文正文，同样补全；「念头」后的原有省略号保留，后半「而且我尚未停止将〔它们〕视为“我就是这个”」仍是转述缅甸版译法，不改成中文正文全句。
- th_pali（泰文未找到）：泰文未找到本脚注的逐句对应（已检索 อสฺมิ／อัสมิ 等；只见 03、04 章论“我慢”的段落）。
- en：EN FN167：'The Pali for ’I still experience [the notion] “I am” ’ is asmīti adhigataṁ , and for ’but I do not regard [anything among them] as “this I am” ’ is…'——EN 引语与 EN 正文一致；CN 正文已另译，脚注应随 CN 正文。
- norms：T40-12；指向正文的引语用连续原句，不用省略号拆开一个连续短语。缅甸版译句是转述，只补全补充遍新加的、原意引正文的那一处省略号。方括号补字按 CN 正文用〔〕。
- cn_reader：脚注要指出正文哪一句对应哪段巴利，引语必须能在正文原样找到；略去「与这五取蕴相关的」会对不上。

### S6-42 `awakened-beings.md` L2979（T40-12）〔补充遍〕

- 改前：\[244\] “世间的快乐”（upadhi-sukha）是被烦恼染污的快乐，或三界（欲界、色界、无色界）的快乐。这里的 upadhi 被翻译为烦恼。
- 改后：\[244\] “世间安乐”（upadhi-sukha）是被烦恼染污的快乐，或三界（欲界、色界、无色界）的快乐。这里的 upadhi 指烦恼。
- 依据：fn244 锚点正文作“世间安乐（upadhi-sukha）”，脚注作“世间的快乐”；末句“这里的 upadhi 被翻译为烦恼”与 CN 正文（并未把 upadhi 译成“烦恼”）不符，改为“这里的 upadhi 指烦恼”。
- th_pali（对上泰文句）：泰文 18-a-noble-life-essay1.txt L1110：「“บัณฑิตทั้งหลาย ย่อมไม่ให้ทานเพราะเห็นแก่อุปธิสุข (สุขเจือกิเลส คือโลกิยสุข หรือสุขใน…」——泰文用“掺杂烦恼的乐（สุขเจือกิเลส）”解释 upadhi-sukha，即 upadhi 指烦恼。
- en：EN FN244：'’Worldly happiness’ ( upadhi-sukha ) is happiness tainted by defilement…; Upadhi here is translated as defilement.'——EN 正文把 upadhi 译成 defilement 系；CN 正文译“世间安乐”，故说“指”。
- norms：T40-12。
- cn_reader：CN 正文里看不到“烦恼”这个译法，“被翻译为烦恼”会让读者困惑；“指烦恼”直接说明含义。

### S6-43 `path-factors-of-concentration.md` L2673（T40-12）〔补充遍〕

- 改前：也将不净想（asubha-saññā）归类为遍一切处业处（sabbatthaka-kammaṭṭhāna）
- 改后：也将不净观（asubha-saññā）归类为适用于所有情况的禅修（sabbatthaka-kammaṭṭhāna）
- 依据：pc fn159 锚点正文 L1686 作“不净观（asubha-saññā）”“适用于所有情况的禅修（sabbatthaka-kammaṭṭhāna…）”，脚注作“不净想”“遍一切处业处”，对齐正文。
- th_pali（对上泰文句）：泰文 16-path-factors-of-concentration.txt L2121：「…คนควรเจริญอยู่เสมอ ได้แก่ เมตตา และมรณสติ (บางท่านจัด อสุภสัญญา เข้าด้วย)」——正文与此注同一处；泰文无另造名。
- en：EN FN159：'some groups of teachers also classify the perception of foulness ( asubha-saññā ) as sabbatthaka-kammaṭṭhāna.'
- norms：T40-12；本章 asubha 译“不净观”8 处。
- cn_reader：正文刚说“不净观”“适用于所有情况的禅修”，脚注换成“不净想”“遍一切处业处”，读者会以为另有所指。

### S6-44 `path-factors-of-concentration.md` L2292（T40-12）〔补充遍〕

- 改前：\[32\] 义注声称，“舍弃”在这里是指涅槃
- 改后：\[32\] 义注声称，“舍离”在这里是指涅槃
- 依据：pc fn32 锚点正文：“以舍离为专注的所缘”，脚注作“‘舍弃’在这里是指涅槃”，对齐为“舍离”。
- th_pali（泰文未找到）：泰文未找到本脚注的逐句对应（已检索 โวสสัคค 等）。
- en：EN FN32：'here ’relinquishment’ refers to Nibbāna'——与 EN 正文 relinquishment 同词。
- norms：T40-12。
- cn_reader：脚注引的词要能在正文找到。

### S6-45 `path-factors-of-concentration.md` L1612（T40-11）〔补充遍〕

- 改前：背诵三藏者或多闻者（bahussuta）。
- 改后：背诵三藏者或多闻者。
- 依据：五类善友名单（阿罗汉、较低层次的圣者、已证得禅那者、背诵三藏者、多闻者）只有末项带巴利；删去 bahussuta 使组内对称。
- th_pali（对上泰文句）：泰文 16-path-factors-of-concentration.txt L2028：「ท่านผู้ได้ฌาน ผู้ทรงพระไตรปิฎก จนถึงท่านที่เป็นพหูสูตลดหลั่นกันลงมา」——泰文“多闻”（พหูสูต）与前几项同为普通称谓，不附巴利。
- en：EN E820：'…one who has memorized the Tipiṭaka, or someone who is of great learning ( bahussuta )'——EN 因意译 great learning 才括注；CN“多闻者”本身就是标准译名。
- norms：T40-11；与 S6-11（three L1794 删 bahussuta）同一处理。拉丁词删除已登记 latin-allow.json。
- cn_reader：一串人名中只有最后一个挂巴利，像是特别强调；删去后读起来平。

### S6-46 `six-sense-spheres.md` L802（T40-12）〔补充遍〕

- 改前：智慧（paññā）、信心（saddhā）、见（diṭṭhi）和痴（moha）是“心所”
- 改后：智慧（paññā）、信（saddhā）、见（diṭṭhi）和痴（moha）是“心所”
- 同条另一处 L805：\[20\] 关于信心（saddhā）的更多内容 → \[20\] 关于信（saddhā）的更多内容
- 依据：six fn19、fn20 锚点正文作“信（saddhā）”，两个脚注作“信心（saddhā）”，对齐；fn20 末尾指向的章名“第十四章‘信心’”是标题，不改。
- th_pali（对上泰文句）：泰文 02-six-sense-spheres.txt L432：「ศรัทธา ทิฏฐิ โมหะ และปัญญา เป็นเจตสิก อยู่ในหมวดสังขาร ตามหลักฝ่ายอภิธรรม ดู สงฺคห.๗」——同一个 ศรัทธา，与正文同词。
- en：EN FN19：'wisdom ( paññā ), faith ( saddhā ), view ( diṭṭhi ), and delusion ( moha )…'；FN20：'For more on the subject of faith ( saddhā ), see Chapter 14.'
- norms：T40-12。
- cn_reader：正文“信”，脚注“信心”，读者会以为是两个心所。

### S6-47 `virtuous-friendship.md` L742（T40-12）〔补充遍〕

- 改前：另一组包含八个因素的正直之人品德出现在
- 改后：另一组包含八个因素的正人品德出现在
- 同条另一处 L742：有时被称为善士法（sappurisa-dhamma）（ → 有时被称为正人法（sappurisa-dhamma）（
- 同条另一处 L742：被称为善士法（[AN 10.148 → 被称为正人法（[AN 10.148
- 同条另一处 L742：有时，善士（sappurisa）被定义为 → 有时，正人（sappurisa）被定义为
- 同条另一处 L742：关于正直之人与非正直之人（asappurisa）的佛教教导 → 关于正人与非正人（asappurisa）的佛教教导
- 依据：vf fn15 锚点正文作“正人有七种显著的品德（sappurisa-dhamma）”，本章 sappurisa 一律作“正人”（附注 13.1“正人与智者”）；脚注却混用“正直之人”“善士法”“善士”“非正直之人”。正文外文字统一为“正人品德／正人法／正人／非正人”；链接锚文本（经名“善士法经”等）不动。
- th_pali（对上泰文句）：泰文 12-virtuous-friendship.txt L79：「…เรียกว่า สัตบุรุษ1143 บ้าง บัณฑิตบ้าง…」——泰文本章统一用 สัตบุรุษ 一个词。
- en：EN FN15：'another group of qualities for a righteous person…; …are sometimes referred to as sappurisa-dhamma…; sometimes a sappurisa is defined as…; a righteous person and an unrighteous person ( asappurisa )…'——EN 的 righteous person = sappurisa。
- norms：T40-12；词表 sappurisa：正人（善士亦可，依所在章节），本章用“正人”。
- cn_reader：同一脚注里“正直之人”“善士”“正人”三个说法轮换，读者会以为是不同的人；统一后清楚。

### S6-48 `introduction-to-the-middle-way.md` L913（T40-12）〔补充遍〕

- 改前：其中指出自利（attattha）与智慧（paññā）的关系，以及利他（parattha）与慈悲（karuṇā）的关系
- 改后：其中指出自身利益（attattha）与智慧（paññā）的关系，以及他人利益（parattha）与慈悲（karuṇā）的关系
- 依据：itmw fn19 锚点正文 L372/374 作“自身利益（attattha）”“他人利益（parattha）”，脚注作“自利”“利他”，对齐。
- th_pali（对上泰文句）：泰文 11-introduction-to-the-middle-way.txt L1142–1143：「…จักรู้ได้ซึ่งประโยชน์ตน (อัตตัตถะ) จักรู้ได้ซึ่งประโยชน์ผู้อื่น (ปรัตถะ) …」——“自己的利益／他人的利益”。
- en：EN FN19：'pointing out the relationship between attattha and paññā , and between parattha and karuṇā'。
- norms：T40-12。
- cn_reader：正文“自身利益、他人利益”，脚注“自利、利他”，读者要自己换算。

### S6-49 `dependent-origination.md` L2587（T40-12）〔补充遍〕

- 改前：\[160\] “存在状态” = bhūta；义注说这指的是五蕴。“如实见存在状态” = “如实见事物”。
- 改后：\[160\] “存在状态” = bhūta；义注说这指的是五蕴。“见存在状态就是存在状态” = “如实见事物”。
- 依据：dep fn160 锚点正文 L2019：“比丘见存在状态就是存在状态”；脚注写“如实见存在状态”，引语与正文不符，对齐。
- th_pali（对上泰文句）：泰文 04-dependent-origination.txt L3104：「…สภาพภพ (ภูต อรรถกถาว่า = ขันธ์ ๕) โดยความเป็นสภาพภพ (คือเห็นตามสภาวะที่เป็นจริง)…」——“见存在状态为存在状态（即如实见）”。
- en：EN FN160：'’Sees the state of being as the state of being’ = ’sees things as they really are’'。
- norms：T40-12。
- cn_reader：脚注引语与正文一致，读者才知道“=”左边是哪一句。

### S6-50 `dependent-origination.md` L2257（T40-12）〔补充遍〕

- 改前：\[50\] “由过去所造之因”（pubbekata-hetu）。
- 改后：\[50\] “由过去所做之业造成的”（pubbekata-hetu）。
- 依据：dep fn50 锚点正文 L664：“……都是由过去所做之业造成的”（pubbekata-hetu）；脚注作“由过去所造之因”，对齐。
- th_pali（只找到相关段）：泰文本章未找到该脚注的逐句对应；同一术语见 05-law-of-kamma.txt L2118：「๑. ปุพเพกตเหตุวาท การถือว่าสุขทุกข์ทั้งปวง เป็นเพราะกรรมเก่า」——“皆因旧业”。
- en：EN FN50：'’Caused by what was done in the past’: pubbekata-hetu'。
- norms：T40-12。
- cn_reader：读者在正文读到“由过去所做之业造成的”，脚注应是同一句。

### S6-51 `faith-and-confidence.md` L651（T40-12）〔补充遍〕

- 改前：此处“有之止息”（bhava-nirodha）指的是涅槃
- 改后：此处“存在止息”（bhava-nirodha）指的是涅槃
- 依据：faith fn7 锚点正文 L169 作“最终的存在止息”，脚注作“有之止息”，对齐。
- th_pali（泰文无此译者注）：泰文无此译者注（EN 'Trans.:' 英译者注）；术语参照 04-dependent-origination.txt L3117：「…กับ ภวนิโรธ (ความดับภพ) …」。
- en：EN FN7：'Trans.: … ’cessation of being’ ( bhava-nirodha ) here refers to Nibbāna.'
- norms：T40-12。
- cn_reader：正文用“存在止息”，脚注换“有之止息”，偏文且对不上。

### S6-52 `path-factors-of-virtuous-conduct.md` L2044（T40-12）〔补充遍〕

- 改前：译者注：这里的“世俗之事”用于涵盖
- 改后：译者注：这里的“世俗事物”用于涵盖
- 依据：pvc fn55 锚点正文 L1094：“接触世俗事物”，脚注作“世俗之事”，对齐。
- th_pali（泰文无此译者注）：泰文无此译者注（EN 'Trans.:'）；对应泰文正文 15-path-factors-of-virtuous-conduct.txt L1540：「…โลกธรรมฉาบไม่ติด โลกามิสถูกไม่เปื้อน…」——正是注中说的 loka-dhamma 与 loka-āmisa。
- en：EN FN55：'Trans.: ’worldly things’ here is used to cover two expressions used by the author: loka-dhamma and loka-āmisa .'
- norms：T40-12。
- cn_reader：脚注引的词应能在正文原样找到。

### S6-53 `path-factors-of-virtuous-conduct.md` L1915（T40-12）〔补充遍〕〔改订〕

- 改前：译者注：“破坏家族血统”指的是非婚生子女的出生
- 改后：译者注：“损害家庭声誉与血脉”指的是非婚生子女的出生
- 依据：pvc 脚注 12 锚点正文 L305：「……也不从事损害家庭声誉与血脉的性行为。」脚注应引这段连续短语，不得用省略号拆开。
- 补充遍：改订：补充遍用「损害……血脉」把正文里的连续短语拆开。改为引正文原句「损害家庭声誉与血脉」，不用省略号。
- th_pali（泰文无此译者注）：泰文无此译者注（EN 'Trans.:'）。
- en：EN FN12：'Trans.: ’damaging a family’s lineage’ refers to the birth of a non-marital child…'。
- norms：T40-12；指向正文的引语用连续原句，不用省略号拆开一个连续短语。
- cn_reader：读者在正文里看到的是「损害家庭声誉与血脉」，脚注原样引用，一眼对得上。

### S6-54 `path-factors-of-virtuous-conduct.md` L2326（T40-12）〔补充遍〕

- 改前：\[149\] “圣律”（ariya-vinaya）一词出现在
- 改后：\[149\] “圣者律”（ariya-vinaya）一词出现在
- 依据：pvc fn149 锚点正文作“圣者律（ariya-vinaya）”，脚注首句作“圣律”，对齐；脚注后文的“圣者的律”（ariyassa vinaya）是另一短语，保留。
- th_pali（只找到相关段）：泰文 15-path-factors-of-virtuous-conduct.txt L82：「…ตัวให้สะอาดในอริยวินัย…」——泰文只用 อริยวินัย 一词，无另造名；本脚注未找到逐句对应。
- en：EN FN149：'The term ariya-vinaya appears in a verse at…; apart from this, it appears in the phrase ariyassa vinaya…'。
- norms：T40-12。
- cn_reader：正文“圣者律”、脚注“圣律”，读者会以为两个词。

### S6-55 `nibbana-supreme-peace.md` L1480（T40-12）〔补充遍〕

- 改前：泰文译本将“一种解脱与另一种相同”译为
- 改后：泰文译本将“两者的解脱是相同的”译为
- 依据：nibbana fn82 锚点正文：“两者的解脱是相同的”，脚注引作“一种解脱与另一种相同”，对齐。
- th_pali（对上泰文句）：泰文 10-conclusion-nibbana.txt L77–78：「…ข้อความว่า คือวิมุตติกับวิมุตติเหมือนกัน พระไตรปิฎกแปลฉบับภาษาไทยว่า “คือหลุดพ้นด้วยวิมุตติเหมือนกัน” ทั้งนี้เพราะบาลีฉบับอักษรไทยเป็น ยทิทํ วิมุตฺติยา วิมุตฺตนฺติ…」——作者先引正文句“解脱与解脱相同”，再说泰译本的译法。
- en：EN FN82：'The Thai translated edition renders the phrase ’the one liberation is the same as the other’ as…'。
- norms：T40-12。
- cn_reader：脚注说“泰文译本将某句译为……”，这句必须是正文那句，读者才看得懂比较。

### S6-56 `wise-reflection.md` L2061（T40-12）〔补充遍〕

- 改前：\[85\] “个体存在的形式”是对 attabhāva-paṭilābha 的翻译。
- 改后：\[85\] “各种个体存在”是对 attabhāva-paṭilābha 的翻译。
- 依据：wise fn85 锚点正文：“对现在各种个体存在的欢喜和执着”，脚注作“个体存在的形式”，对齐。
- th_pali（对上泰文句）：泰文 13-wise-reflection.txt L2720：「สํ.นิ.๑๖/๗๑๖/๓๒๘ (การได้เป็นตัวตนต่างๆ แปลจาก อตฺตภาวปฏิลาภ)」——“种种成为自体”，脚注重复正文词。
- en：EN FN85：'’Forms of individual existence’ is a translation of attabhāva-paṭilābha.'
- norms：T40-12。
- cn_reader：脚注要指出正文哪个词是 attabhāva-paṭilābha 的翻译，必须原样引。

### S6-57 `wise-reflection.md` L637（T40-11）〔补充遍〕

- 改前：思惟无明、渴爱、执取、业（kamma）和食（āhāra）；
- 改后：思惟无明、渴爱、执取、业和食（āhāra）；
- 依据：“无明、渴爱、执取、业（kamma）和食（āhāra）”五项中只有两项带巴利；“业”是全书高频基本词，无须括注；“食”作“食素”义是罕见单字词，属 T40-11 例外保留。删去“业（kamma）”。同句后文“业（kamma）及其果报（vipāka）”是成对词组，内部一致，不动。
- th_pali（对上泰文句）：泰文 13-wise-reflection.txt L994：「…พิจารณาตามแนวอวิชชาตัณหาอุปาทานกรรมและอาหาร…」——五项连写同列，均不附巴利。
- en：EN E300：'ignorance, craving, grasping, volitional actions ( kamma ), and nourishment ( āhāra )'——EN 因意译 volitional actions 才括注 kamma；CN 直译“业”，括注失去意义。
- norms：T40-11（例外：罕见单字词“食”）；拉丁词删除已登记 latin-allow.json。
- cn_reader：“业”谁都认识，挂个 kamma 反而像在强调；只留“食（āhāra）”，读者知道这个“食”是术语。

## 4. 补充遍：看过不改（四视角）

### NC-01 `six-sense-spheres.md` L271（T40-11）

- 候选：识包括颜色在内的色、声、香、味和触（phoṭṭhabba）
- 结论：不改（保留 phoṭṭhabba）。
- th_pali：泰文 02-six-sense-spheres.txt L498–499：「ความรู้ (ที่ได้) ทางปัญจทวาร … คือ ความรู้รูป (สี) เสียง กลิ่น รส และโผฏฐัพพะ (สิ่งต้องกายทั้งหลาย ซึ่งสรุปลงได้ใน ปฐวี-…)」——泰文同样只给第五项“触”加释义（สิ่งต้องกาย），前四项不加。
- en：EN E125：'…forms (including colours), sounds, odours, tastes, and tangibles ( phoṭṭhabba ; …)'——EN 也只注第五项。
- norms：T40-11 例外：主动辨义的核心词。本段 L262–267 刚用过“触（phassa）”，CN 单字“触”同时对应 phassa（根境识和合的触）与 phoṭṭhabba（所触境），这里必须标出是后者。
- cn_reader：读者刚读到“触（phassa）”，紧接着又见“触”，没有括注会混为一谈；括注是帮读者分辨，不是打断节奏。

### NC-02 `awakened-beings.md` L2415（二次翻译腔/T40-12）

- 候选：脚注 56“只理解为‘肮脏’或‘令人恶心’”（S6-15 已把“令人厌恶”改为“令人恶心”）
- 结论：不改回，保留“令人恶心”。
- th_pali：泰文 06-nibbana-supreme-peace.txt L1357：「คำว่า “ปฏิกูล” ไม่พึงมองความหมายแคบๆ อย่างที่มักเข้าใจทำนองว่าสกปรก …」——泰文只举“肮脏”。
- en：EN FN56：'…narrowly as ’dirty’ or ’disgusting’'。
- norms：T40-12 对齐后译名为“可厌”；“令人恶心”不是超出对齐范围的润色，而是避免同义反复的必要连带改动。
- cn_reader：“可厌……只理解为‘肮脏’或‘令人厌恶’”是同义反复，读者会觉得在说废话；“令人恶心”与 disgusting 一致，句意清楚。

### NC-03 `path-factors-of-wisdom.md` L327（T40-11）

- 候选：思（takka）、寻（vitakka）、意图（saṅkappa）、专注思惟（appanā）、坚固思惟（byappanā）、专注注意、语行（vacī-saṅkhāra）
- 结论：不改：不补“专注注意”的巴利。
- th_pali：泰文 14-path-factors-of-wisdom.txt L608–609：「…ความตรึก (ตักกะ) ความนึกคิด (วิตักกะ) ความดําริ (สังกัปป์) ความคิดแนบแน่ว (อัปปนา) ความคิดปักแน่นแฟ้น (พยัปปนา) ความเอาใจจดจ่อลง วจีสังขาร …」——泰文同样在“专注注意”（ความเอาใจจดจ่อลง）处不附巴利。
- en：EN E167：'…firmly established thought ( byappanā ), focused attention, and the prerequisites for speech ( vacī-saṅkhāra )'——EN 同样不注。
- norms：T40-11 原则上应补，但补的巴利（cetaso abhiniropanā）泰文、EN 都没有，要从 VRI 新引入；作者本人在此不给，属作者版式。记录在案，不在润校中新增。
- cn_reader：七项里一项不带括注，略有不对称；但“专注注意”汉语意思自明，读者不会误读。

### NC-04 `calm-and-insight.md` L871（T40-11）

- 候选：十二处（āyatana）、十二缘起支（paṭiccasamuppāda）、三有（bhava）、四禅那、四无量心（appamaññā）
- 结论：不改。
- th_pali：泰文 09-principles-attaining-nibbana.txt L1553：「…แล้วพิจารณาข้อธรรมอื่นๆ เช่น ในหมวดอายตนะ ๑๒ ปฏิจจสมุป-…」——泰文以转写名列举，不附巴利。
- en：EN E435 同段只给部分项括注。
- norms：T40-11 例外：“禅那”本身就是 jhāna 的音译，括注多余。
- cn_reader：“四禅那（jhāna）”等于重复同一个音，读者不需要。

### NC-05 `calm-and-insight.md` L506（T40-11）

- 候选：天耳通、他心通、宿命通、天眼通（cutūpapāta-ñāṇa）
- 结论：不改（P-018 已决）。
- th_pali：泰文 09-principles-attaining-nibbana.txt L536：「…แต่ก็ไม่สามารถแสดงฤทธิ์ต่างๆ ไม่มีทิพยโสต ไม่มีเจโตปริยญาณ…」——泰文用转写名，不附巴利。
- en：EN E244：'…the divine ear, telepathy, recollection of past lives, the divine eye ( cutūpapāta-ñāṇa )…'。
- norms：P-018 已由用户决定保留；“天眼通”的巴利 cutūpapāta-ñāṇa 与通常的 dibbacakkhu 不同，属主动辨义。
- cn_reader：括注告诉读者这里的“天眼通”是“生死智”这一说法，有用。

### NC-06 `the-buddhist-teachings-on-desire.md` L360（T40-11）

- 候选：六内处、六外处、六识、六触、六受、六想、六思、六爱、六寻（vitakka）
- 结论：不改。
- th_pali：泰文 21-the-buddhist-teachings-on-desire.txt L608–609：「…อายตนะภายใน ๖ อารมณ์ ๖ วิญญาณ ๖ สัมผัส ๖ เวทนา ๖ สัญญา ๖ สัญเจตนา ๖ ตัณหา ๖ วิตก ๖ และวิจาร ๖」。
- en：EN 同处给 vitakka 括注。
- norms：T40-11 例外：罕见单字词“寻”。
- cn_reader：单字“寻”在汉语里很容易读成“寻找”，括注帮读者认出术语。

### NC-07 `four-noble-truths.md` L175（T40-11）

- 候选：一切行止息、舍弃一切依（upadhi）、渴爱尽、离贪、灭、涅槃
- 结论：不改。
- th_pali：泰文 17-four-noble-truths.txt L296：「…แห่งสังขารทั้งปวง ความสลัดอุปธิทั้งปวง ความสิ้นตัณหา วิราคะ นิโรธ นิพพาน”」。
- en：EN 同处只注 upadhi。
- norms：T40-11 例外：罕见单字词“依”。
- cn_reader：“舍弃一切依”的“依”不加括注几乎读不懂。

### NC-08 `dependent-origination.md` L2494（T40-12）

- 候选：脚注 129“清净者”与锚点偈颂“清净……的人”
- 结论：改回基线（见 S6-29 补充遍改回），不再列为待改。
- th_pali：泰文 04-dependent-origination.txt L2700、L2726：วิสุทธชน（清净之人）。
- en：EN FN129 'purified one'。
- norms：T40-12：名词对名词。
- cn_reader：“清净者”与“清净……的人”同为名词。

## 5. 候选范围与批量结论

- T40-11 扫描器 172 个候选（cand11 133 + cand11d 新增 39）逐条看过：其余候选为整组已注、括注挂在整组或谓语上（如 dependent-origination L351、L470 愁悲苦忧恼整串巴利）、非正式并列（happiness L1764“欲乐（kāma-sukha）、社会层面的乐和修行培育中的乐”后两项是描述而非名目）、辨义（six-sense-spheres L168“思量（vitakka）”是非常规译名需查对；awakened-beings L2107“命（jīva）”为外道学说专名）、音译核心词（six-sense-spheres L448“涅槃”）、或 P-018 已决项，均不改。
- T40-12 旧模式候选 187 个（sel12）逐条看过：除上列已改者外，其余为另译／字面义／英文释义（如“也可译为……”“字面意思是……”“作者附用的英语……”）、引用其他章节标题、脚注说明与正文分工不同（supernatural fn50 明说正文改用“责任”）、或引语已与正文一致（如 law-of-kamma fn84、fn11），均不改。
- 补充的锚点检查（scan12g.py，全书 43 个顶层 MD 的全部脚注）：A 类——脚注里“汉译（巴利）”的汉译，与锚点前 12 行至后 4 行内同一巴利词的汉译不同（78 条）；B 类——脚注在“译为／此处的／这里的／指的是”等语境中引用、但全章正文找不到的引号词，排除“也可译／字面／英文”等另译语境（63 条）。逐条对照锚点正文判断后，本遍新改 21 处（S6-35～S6-44、S6-46～S6-56）。不改的典型：awakened-beings fn229（“不可能之处”是义注概括，正文是“六种不可能”的引文）、happiness fn50（威仪相成套列表）、three-characteristics fn5（英译者第一人称说明英文译法）、dependent-origination fn65、virtuous-friendship fn39（明说“英译本中的……”）、calm-and-insight fn137（髻智比丘英译，与正文并列说明）、wise-reflection fn20（给出其他名称）、path-factors-of-wisdom fn8（给出义注名称）。

## 6. calm-and-insight 脚注 59（用户 task-6 例子）：已登记为开放待决 P-026

本遍**不改书稿**。已写入 `pending-items.md`「开放」栏，编号 P-026。推荐在用户确认前不得写入书稿。

**涉及的正文三处**（同一术语，必须同进退）：L273 “4.  心被修行境界引起的掉举所攫时的修行（dhammuddhaccaviggahita-mānasa）。”；L288 经文 “> 或者，诸位贤友，一位比丘的心被修行境界引起的掉举所攫，但有时他的心向内安住……”；L329 小标题 “心被修行境界引起的掉举所攫时的修行：《无碍解道》解释道，……”。

**四视角**
- th_pali：泰文 09-principles-attaining-nibbana.txt L142–143 正文：「๔. ธัมมุทธัจจวิคคหิตมานัส วิธีปฏิบัติเมื่อจิตถูกชักให้เขวด้วยธรรมุธัจจ์ คือความฟุ้งซ่านธรรม หรือตื่นธรรม (ความเข้าใจผิดยึดเอาผลที่ประสบในระหว่างว่าเป็นมรรคผลนิพพาน)881」；L157 经文：「ภิกษุใจถูกชักให้เขวไปด้วยธรรมุธัจจ์」；脚注 881（L165–166）：「…คำว่า “วิคคหิต” ได้แปลว่า ชักให้เขว หรือเขว ตามแนววิสุทฺธิ.ฏีกา ๓/๕๑๐」。作者本人把 viggahita 译作“被牵引而偏离”（ชักให้เขว），并说这是依 VismṬ.；正文、经文、脚注三处一致。
- en：EN 正文 E130 “when the mind is distorted or misled by an excitement or agitation in regard to the Dhamma”（与泰文“被带偏”一致）；EN 脚注 FN59 “The term viggahita is here translated as ’excited and agitated’ in line with VismṬ.…”（与 EN 自己的正文不一致）。EN 内部就不统一，CN 的“兴奋激动”来自 EN 脚注。
- norms：T40-12 要求脚注所说译名与正文一致；正文“所攫”已在三处使用，是 B09 以后定下的正文。
- cn_reader：现状脚注先说“英文版译为‘兴奋激动’”，再说“中文正文作‘所攫’”，读者要同时消化两种说法，而且看不出哪个对；只说“此处译为‘所攫’”最直接。

**选项（全文）**

- (a) 现状（不改）：正文三处“……掉举所攫……”不变；脚注：\[59\] 义注将法掉举（dhammuddhacca）归类为“观的染污”（vipassanūpakilesa）：AA. III. 143；Vism. 634。此处英文版将术语 viggahita 翻译为“兴奋激动”，与 VismṬ.：Maggāmaggañāṇadassanavisuddhiniddesavaṇṇanā, Vipassanupakkilesakathāvaṇṇanā 一致。中文正文作“所攫”。
- (b) 只改脚注，用正文「所攫」，不另加解释，不把 VismṬ. 说成「所攫」的依据：正文三处不变；脚注改为：\[59\] 义注将法掉举（dhammuddhacca）归类为“观的染污”（vipassanūpakilesa）：AA. III. 143；Vism. 634。此处正文将术语 viggahita 译为“所攫”。
- (c) 正文改回接近脚注的旧说法（“兴奋激动”），脚注恢复为本书译名：L273 改为“4.  心因修行境界而兴奋激动时的修行（dhammuddhaccaviggahita-mānasa）。”；L288 改为“> 或者，诸位贤友，一位比丘的心因修行境界而兴奋激动，但有时他的心向内安住……”；L329 改为“心因修行境界而兴奋激动时的修行：《无碍解道》解释道，……”；脚注改为：\[59\] 义注将法掉举（dhammuddhacca）归类为“观的染污”（vipassanūpakilesa）：AA. III. 143；Vism. 634。此处将术语 viggahita 译为“兴奋激动”，与 VismṬ.：Maggāmaggañāṇadassanavisuddhiniddesavaṇṇanā, Vipassanupakkilesakathāvaṇṇanā 一致。
- (d) 正文与脚注都改为贴近泰文作者的“带偏”：L273 改为“4.  心被修行境界引起的掉举带偏时的修行（dhammuddhaccaviggahita-mānasa）。”；L288 改为“> 或者，诸位贤友，一位比丘的心被修行境界引起的掉举带偏，但有时他的心向内安住……”；L329 改为“心被修行境界引起的掉举带偏时的修行：《无碍解道》解释道，……”；脚注改为：\[59\] 义注将法掉举（dhammuddhacca）归类为“观的染污”（vipassanūpakilesa）：AA. III. 143；Vism. 634。此处把术语 viggahita 译为“带偏”（被牵引而偏离），依据 VismṬ.：Maggāmaggañāṇadassanavisuddhiniddesavaṇṇanā, Vipassanupakkilesakathāvaṇṇanā。

**推荐：(b)。** 理由：只改脚注、用正文「所攫」、不另加解释、不把 VismṬ. 说成「所攫」的依据。正文三处（含一段经文引文）不动，改动最小，在润校范围内。「兴奋激动」只出自 EN 脚注，与 EN 自己的正文都不一致，不宜当作本书译名。先前较长的 (b) 写法加了「指心被掉举攫住而偏离正道，依据 VismṬ.」，会让读者以为 VismṬ. 用的就是「所攫」；泰文脚注 881 说的是 viggahita 译作「被牵引而偏离」（ชักให้เขว）并依 VismṬ.，那个依据不能接到中文「所攫」上，这段解释也不是原脚注的话，故收窄为上面的短写法。(c)、(d) 都要改正文三处，超出「脚注对齐正文」的范围。推荐在用户确认前不得写入书稿。

## 7. 判断说明

- **首遍 th_pali 作废重写**：首遍 30 条写的“泰文章节资料未逐句对照”不满足四视角要求，已全部换成引用泰文原句（注明文件与行号）；没有对应的写“泰文无此译者注”或“泰文未找到”，不编造。
- **锚点错位的教训（S6-33）**：fn43 与 fn49 都谈 bhāvitatta，但锚点不同（L231 正文给“已修习自身者”“自我修习者”；L294 正文只写 bhāvitatta）。T40-12 一律以**该脚注自己的锚点**所在正文为准。
- **S6-29 改回**：泰文偈颂与脚注都用名词 วิสุทธชน，EN 为 purified one，CN 偈颂为“清净……的人”，“清净者”本来就对；首遍删“者”不当。
- **S6-32** 兑现 S5 记录的遗留项（calm 正文“安住于此〔初禅〕”与脚注 53 不一致）。
- **本步不改**（首遍记录，仍有效）：calm-and-insight L1004、L1006 等处 nevasaññānāsaññāyatana 的后文重复括注（1.2 旧文，不在组内对称范围，全书 1.2 后文重复未回溯）；glossary 中 bahussuta 同时有“多闻者”与“广闻多学”（词表问题）；happiness 脚注 35、awakened 脚注 221 引用另一章或英文版说法，保留。

## 8. 校验（输出见本目录；随后修正后重跑并覆盖）

- check_punctuation：方引号 0；分号 7297→7297（0）（`punct-check.txt`、`corner-quotes.txt`）。
- frozen_check（对 `5e787c3`，带 latin-allow.json）：无违规；脚注 2120／2120、AIPali 3300、内部链接 4325、硬换行 1540、列表项 2485，均未变（`frozen_check.txt`）。拉丁词变化共 14 行已登记 `tools/latin-allow.json`（轮次 m-review-reader-S6-t48u；补充遍更新 calm L291、awakened L2733 两条，新增 path-factors-of-concentration L1612、wise-reflection L637 两条）。
- check-kramdown：0 警告（`check-kramdown.txt`）。
- dom_skeleton：对基线有改动的 18 个书稿文件，标签骨架与 `5e787c3` 一致（`dom-skeleton.txt`）。
- check_list_patterns：与基线同为 42 行，无新增（`list-patterns.txt`）。
- wenyan_scan：3 个候选（S6-18“者”、S6-28“所”、S6-38“者”）均为脚注对齐正文已有用词，不新增文言（`wenyan.txt`）。
