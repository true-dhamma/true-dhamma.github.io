# S6 N1 校（m-review-reader-S6-t48u）

起点：应用遍终点 `0bebde8`（基线 `5e787c3`；应用遍 c661765、补充遍 be905b1、随后修正 6ed0799、P-026 建议 D 0bebde8）。范围锁定为这整段应用遍改过的书稿内容及其必要句子上下文、附近脚注（T40-12）；不扩大为全书重新润色或 B 批次全文润色。只做 N1，不做 N2，不打包，不生成审阅 HTML，不开 B12。

校对用完整的 reader 规范加完整的全书规范（workflow 第〇节含四视角、style-guide 全部有效规则、revision-guide 现行条文及 1.7 T40-1～T40-14）。结论以中文母语读者读来顺为先，法义不偏离 TH／EN。泰文据 `/workspace/bd-package/thai/chapters/`，检索前去掉 U+F700–U+F8FF；英文据 `/workspace/bd-package/al_*.txt`。没有对应时写「泰文无此句」或「泰文无此译者注」或「泰文未找到」。

已决保留：P-026 建议 D，止观章正文三处与脚注 59「带偏」不改回；happiness.md「所攫取」不改。6ed0799：awakened L1545 与脚注 203「善人」；pvc 脚注 12「损害家庭声誉与血脉」；脚注 167 指向正文的引语含「与这五取蕴相关的」。

## 统计

**N1 改动 1 处**（措辞 1；二次翻译腔 0，不顺 0，翻译腔 0，标点 0，其他 0）。新开待决 0，开放待决仍为空。因有新行文，N 校未结束，但本派工只做 N1，不做 N2。

锁定范围内共审 58 条（applied.json S6-01～S6-58，含多点改动的上下文），每条均有四视角结论。其中 57 条不改，1 条改（S6-41 缅甸版转述）。

## 改动

### S6-N1-41（对应 S6-41）`awakened-beings.md` L2748　是否改：**是**（措辞）

- 范围：awakened-beings.md 脚注 167 L2748 全文；锚点正文 L1326。N1 只改缅甸版转述句，指向正文的引语不改。
- 改前：根据缅甸版，这句话被翻译为：我心中仍有与这五取蕴相关的“我是”的念头……而且我尚未停止将〔它们〕视为“我就是这个”。
- 改后：根据缅甸版，这句话被翻译为：我心中仍有“我是”的念头……而且我尚未停止将〔它们〕视为“我就是这个”。
- th_pali：泰文未找到本脚注的逐句对应（已检索 07-awakened-beings.txt、08-additional-notes.txt 及 อสฺมิ／อัสมิ／อธิคต／เขมาก 等；泰文资料里没有对应句）。
- en：al_awakened-beings.txt E1266 FN167：The Pali for 'I still experience [the notion] “I am”' is asmīti adhigataṁ, and for 'but I do not regard [anything among them] as “this I am”' is ayamahamasmīti ca na samanupassāmīti. The second phrase in the Burmese edition is: ayamasmīti na ca na samanupassāmīti. Following the Burmese edition, this sentence is rendered: I still experience [the notion] “I am”… and I have not yet stopped regarding [them] as “this I am”. EN 正文 E616 才有 in relation to these five aggregates subject to clinging；脚注里对 asmīti adhigataṁ 的引语和缅甸版转述都不带这截。
- norms：完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）逐项过。T40-12：指向中文正文的引语应对齐正文，6ed0799 已补回「与这五取蕴相关的」，N1 保留这一句不动。缅甸版转述是翻译另一传本的读法，不是引中文正文；EN 转述同样只用 I still experience [the notion] “I am”…，不把 in relation to these five aggregates 写进缅甸版译句。把正文语境短语写入缅甸版转述，等于把缅甸版改写成了中文正文，T40-12 用过了。不补译（RB01-1）；不新增文言；无方引号；无一句多冒号；无英文式分号；「念头」后基线原有的省略号仍保留。
- cn_reader：两版差异只在后半（「但我没有将……视为」对「而且我尚未停止将……视为」）。缅甸版转述若整句套用正文前半「与这五取蕴相关的」，读者会误以为缅甸巴利也多了这截。前半改回与正文同一说法「我心中仍有“我是”的念头」，但不带那一截语境短语，后半仍作缅甸版读法，对比清楚。后半「我就是这个」与正文、与本注第一句的引语一致，保留。
- 脚注对齐（T40-12）：锚点 L1326 正文：「贤友们，我心中仍有与这五取蕴相关的“我是”的念头，但我没有将〔它们中的任何一个〕视为“我就是这个”。」第一句指向正文的引语仍是这句连续原句（含「与这五取蕴相关的」）。缅甸版转述不再复制该语境短语。

说明：6ed0799 把指向正文的引语补回「与这五取蕴相关的」，这一句 N1 保留。同一提交把缅甸版转述的前半也写成了中文正文。N1 核对后，这一句确实不对：缅甸版与罗马字版的差异只在第二句巴利（ayamasmīti na ca na samanupassāmīti），前半仍是 asmīti adhigataṁ，并不含「与这五取蕴相关的」（对应 pañcasu upādānakkhandhesu，是经文里另一截，EN 脚注的缅甸版转述也不带）。故只改转述句，不新开待决。

## 未改各处的四视角结论

### S6-N1-01（对应 S6-01）`calm-and-insight.md` L291　是否改：**否**

- 范围：calm-and-insight.md L291 段（三法印并列），及同段四无色定、脚注 60–63
- 现文：以止为先导修观：《无碍解道》（Paṭisambhidāmagga）对此解释道，首先，心专一而不散乱，这就是定。[\[60\]](#fn-fn60){:id="fr-fn60"}这种定可由以下任何原因生起：出离（nekkhamma）之力；无嗔（abyāpāda）之力；光明想（āloka-saññā），它能对抗昏沉；无掉举（avikkhepa）；思惟佛法（dhamma-vavatthāna），它能遣除疑惑；智（ñāṇa）；悦（pāmojja）；[\[61\]](#fn-fn61){:id="fr-fn61"}初禅；二禅；三禅；四禅；空无边处定（ākāsānañcāyatana）；识无边处定（viññāṇañcāyatana）；无所有处定（ākiñcaññāyatana）；非想非非想处定（nevasaññānāsaññāyatana）；十遍处禅；十随念（anussati）禅修；十不净（asubh……
- th_pali：泰文 09-principles-attaining-nibbana.txt L174–176：「…เกิดปัญญามองเห็นแจ้งซึ่งธรรมทั้งหลายที่เกิดแล้วในสมาธินั้นๆ ว่าเป็นของไม่เที่ยง เป็นทุกข์ เป็นอนัตตา」——无常、苦、无我三项泰文都不附巴利，三项对称；CN 删去只挂在“苦”上的 dukkha 与泰文一致。
- en：EN（al_calm-and-insight.txt E139）：“…impermanent, subject to stress ( dukkha ), and nonself”：EN 也只给 dukkha 括注，属 EN 版式，不是法义；CN 按 T40-11 整组统一。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-11 三法印须整组注或整组不注；本行前后不是辨义语境；删除不损失查找信息（本章后文 638 行等处有 dukkha 括注）。
- cn_reader：「无常、苦、无我三法印」三项并排不带括注，读来最顺；只给「苦」加注会打断节奏。N1 不改。
- 脚注对齐（T40-12）：本组是 T40-11 正文／列举改动；附近脚注用语与正文无新的失配，未动。

### S6-N1-02（对应 S6-02）`calm-and-insight.md` L291　是否改：**否**

- 范围：calm-and-insight.md L291 段四无色定并列（与 S6-01、S6-34 同段）
- 现文：以止为先导修观：《无碍解道》（Paṭisambhidāmagga）对此解释道，首先，心专一而不散乱，这就是定。[\[60\]](#fn-fn60){:id="fr-fn60"}这种定可由以下任何原因生起：出离（nekkhamma）之力；无嗔（abyāpāda）之力；光明想（āloka-saññā），它能对抗昏沉；无掉举（avikkhepa）；思惟佛法（dhamma-vavatthāna），它能遣除疑惑；智（ñāṇa）；悦（pāmojja）；[\[61\]](#fn-fn61){:id="fr-fn61"}初禅；二禅；三禅；四禅；空无边处定（ākāsānañcāyatana）；识无边处定（viññāṇañcāyatana）；无所有处定（ākiñcaññāyatana）；非想非非想处定（nevasaññānāsaññāyatana）；十遍处禅；十随念（anussati）禅修；十不净（asubh……
- th_pali：泰文 09-principles-attaining-nibbana.txt L174–175：「ด้วยอำนาจปฐมฌาน ทุติยฌาน ตติยฌาน จตุตฌาน ด้วยอำนาจอากาสานัญจายตนสมาบัติ วิญญาณัญจายตนสมาบัติ อากิญจัญญายตนสมาบัติ เนวสัญญานาสัญญายตนสมาบัติ ก็ดี」——四无色定在泰文是同一组四个并列名，彼此完全对称；支持 CN 四项括注一致（补充遍 S6-34 补齐第四项）。
- en：EN E139：“the sphere of infinity of space ( ākāsānañcāyatana ); the sphere of infinity of consciousness ( viññāṇañcāyatana ); the sphere of nothingness; the sphere of neither-perception-nor-non-perception”：EN 也只括注前两项；CN 补第三项，第四项已在本章前文括注。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-11：并列四定整组注；1.2：已在本章前文首次括注的 nevasaññānāsaññāyatana 不重复；新增拉丁词已登记 latin-allow.json；不加“定”字以外的任何内容，「无所有处定」本身已带“定”。
- cn_reader：四无色定括注对称（S6-34 已补第四项），一串里不再缺项。N1 不改。
- 脚注对齐（T40-12）：本组是 T40-11 正文／列举改动；附近脚注用语与正文无新的失配，未动。

### S6-N1-03（对应 S6-03）`calm-and-insight.md` L931　是否改：**否**

- 范围：calm-and-insight.md L931 及随后段（五禅支：寻、伺、喜、乐、心一境性）
- 现文：关于在禅那中是否可以修观或运用正思惟，存在很多争议。主张不可能的人往往以禅那的“禅支”为据：初禅中有寻和伺，更高的禅那最多只有喜、乐和心一境性，在这种状态下怎能思考或省察呢？其实，这些禅支只是用来判定是否已证得禅那、属于哪一层禅那的标准，并不表示禅那中只有这些心所。
- th_pali：泰文 09-principles-attaining-nibbana.txt L1685–1687（บันทึกที่ ๒）：「ในปฐมฌาน มีวิตกและวิจาร พอจะคิดอะไรได้บ้าง แต่ฌานสูงขึ้นไปมีอย่างมากก็เพียงปีติ สุข และเอกัคคตา」——寻伺与喜、乐、一境性都以泰文转写名出现，不另加巴利括注，前后两组对称；CN 删去只挂在寻伺上的括注，与泰文一致。
- en：EN E463：“applied and sustained thought ( vitakka and vicāra ), … bliss, joy and one-pointedness”：EN 在此括注寻伺；CN 按 1.2 与 T40-11 在第三次出现时删去。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-11＋1.2：正式并列组不得只注一部分；同章前文已有首次括注，不丢失查找信息。
- cn_reader：「初禅中有寻和伺，更高的禅那最多只有喜、乐和心一境性」五禅支全组不注，读来顺。vitakka／vicāra 本章前文已注。N1 不改。
- 脚注对齐（T40-12）：本组是 T40-11 正文／列举改动；附近脚注用语与正文无新的失配，未动。

### S6-N1-04（对应 S6-04）`dependent-origination.md` L2218　是否改：**否**

- 范围：dependent-origination.md 脚注 37 L2218（三受／五受列举）
- 现文：\[37\] 受可以分为三种：乐受、苦受和不苦不乐受，或者分为五种：身乐受、身苦受、心乐受、心苦受和舍受。[&nbsp;↩&nbsp;](#fr-fn37)
- th_pali：泰文 04-dependent-origination.txt L813：「เวทนา แบ่งโดยลักษณะเป็น ๓ [สุข ทุกข์ อทุกขมสุข] หรือ ๕ [สุข (ทางกาย) ทุกข์ (ทางกาย) โสมนัส (ทางใจ) โทมนัส (ทางใจ) อุเบกขา]」——五受五项同等列出，只给身／心归属，无单项巴利；CN 删去只挂在舍受上的 upekkhā，与泰文对称。
- en：EN FN37：“…painful mental feeling, and equanimity – upekkhā”：EN 只给舍受标 Pali；CN 脚注删去，保持整组一致。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-11：整组不加；辨义在五蕴章脚注 24，不受影响；upekkhā 在其它章（如慈悲喜舍、五蕴章）有首次括注，查找不受损。
- cn_reader：三受、五受列举都不带括注，舍受不再单独加 upekkhā。N1 不改。
- 脚注对齐（T40-12）：本组是 T40-11 正文／列举改动；附近脚注用语与正文无新的失配，未动。

### S6-N1-05（对应 S6-05）`five-aggregates.md` L422　是否改：**否**

- 范围：five-aggregates.md L422 及随后句（心所与受、想、行）
- 现文：阿毗达摩将心所（cetasika）分为五十二种。如果把这一划分与五蕴（khandha）的教导对照，心所包括受、想和行。在这五十二种心所中，一个是受，一个是想；其余五十种都是行。这五十种心所又细分为：
- th_pali：泰文 01-five-aggregates.txt L555–556：「ตามหลักอภิธรรม แบ่งเจตสิกเป็น ๕๒ อย่าง ถ้าเทียบกับการแบ่งแบบขันธ์ ๕ เจตสิกก็ได้แก่ เวทนา สัญญา และสังขารทั้งหมด …」——受、想、行三项同为泰文转写名，对称；CN 统一不注（受、想前文已注，按 1.2）。
- en：EN E206：“feeling ( vedanā ), perception ( saññā ), and volitional formations”：EN 括注受、想；CN 前文第 27、29 行已首次括注，此处删去。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-11＋1.2：五蕴整组统一；不丢失查找信息。
- cn_reader：「心所包括受、想和行」三项对称，读来顺。N1 不改。
- 脚注对齐（T40-12）：本组是 T40-11 正文／列举改动；附近脚注用语与正文无新的失配，未动。

### S6-N1-06（对应 S6-06）`happiness.md` L1288　是否改：**否**

- 范围：happiness.md L1288 经文引文（乐受、苦受、不苦不乐受）
- 现文：> 〔比丘：〕尊者，我独自静处时，心中生起这样的思惟：“世尊曾说到三种受：乐受、苦受、不苦不乐受……但世尊也说过：‘凡有所受，皆归于苦。’”世尊是针对什么而说的呢？
- th_pali：泰文 22-happiness-1.txt L1122：「ตรัสเวทนาไว้ ๓ อย่าง คือ สุขเวทนา ทุกขเวทนา อทุกขมสุขเวทนา...」——三受同列，对称；CN 删去只挂在苦受上的括注。
- en：EN E617：“pleasant feeling, painful feeling (dukkha-vedanā), neither-painful-nor-pleasant feeling”；EN 第二段 E618 同一引文不再括注。CN 前一段已给出 dukkha-vedanā，此处删去。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-11＋1.2；不是辨义语境（此处讨论“凡有所受，皆归于苦”，苦受与苦的区分在第 1286 行及脚注 67 已处理）。
- cn_reader：经文三种受并举，中间不再单独给苦受加注。N1 不改。
- 脚注对齐（T40-12）：本组是 T40-11 正文／列举改动；附近脚注用语与正文无新的失配，未动。

### S6-N1-07（对应 S6-07）`happiness.md` L2406　是否改：**否**

- 范围：happiness.md L2406（义注七层乐正式列举）
- 现文：义注中最详细的乐分类见于《增支部》义注，它将乐分为七个层次：人类之乐（manussa-sukha）、天人之乐（divya-sukha）、禅那之乐（jhāna-sukha）、观智之乐（vipassanā-sukha）、道之乐（magga-sukha）、果之乐（phala-sukha）和涅槃之乐（nibbāna-sukha）。[\[98\]](#fn-fn98){:id="fr-fn98"}这七种乐可以浓缩为四种：
- th_pali：泰文 22-happiness-1.txt L1422–1424：「แบ่งสุขเป็น ๗ ขั้น คือ มนุษยสุข ทิพยสุข ฌานสุข วิปัสสนาสุข มรรคสุข ผลสุข นิพพานสุข」——七种乐同列，对称；CN 补齐“禅那之乐（jhāna-sukha）”，使七项括注一致。
- en：EN E1166：“human happiness ( manussa-sukha ), divine happiness ( divya-sukha ), jhānic happiness, … ( vipassanā-sukha ), … ( magga-sukha ), … ( phala-sukha ), and the happiness of Nibbāna”：EN 同样不对称；CN 补齐。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-11：并列组整组注；删除会丢失本表中其余五项的查找信息，故用“补齐”；新增拉丁词已登记 latin-allow.json；与 1.2 的关系：本句是该章对七层乐的正式定义处，属组内对称优先。
- cn_reader：七层乐在定义处整组加注，查找方便，一组对称。N1 不改。
- 脚注对齐（T40-12）：本组是 T40-11 正文／列举改动；附近脚注用语与正文无新的失配，未动。

### S6-N1-08（对应 S6-08）`happiness.md` L2414　是否改：**否**

- 范围：happiness.md L2414（道之乐、果之乐、涅槃之乐）
- 现文：4.  出世间之乐（lokuttara-sukha）：道之乐（magga-sukha）、果之乐（phala-sukha）和涅槃之乐（nibbāna-sukha）。[\[100\]](#fn-fn100){:id="fr-fn100"}果之乐一词包括果定之乐（phalasamāpatti-sukha），而果定之乐本身也包含解脱之乐（vimutti-sukha）。[\[101\]](#fn-fn101){:id="fr-fn101"}
- th_pali：泰文 22-happiness-1.txt L1426：「๔. โลกุตรสุข ได้แก่ มรรคสุข ผลสุข และนิพพานสุข」——道、果、涅槃三乐同列；CN 与 S6-07 同组处理。
- en：EN E1170：“Path happiness ( magga-sukha ), fruition happiness ( phala-sukha ), and the happiness of Nibbāna”：EN 同样不对称；CN 子组内补齐。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-11（同一句内不同子组只需组内一致）：此行是出世间乐子组，补齐；新增拉丁词已登记。
- cn_reader：道、果、涅槃之乐三项都带括注，与 L2406 一致。N1 不改。
- 脚注对齐（T40-12）：本组是 T40-11 正文／列举改动；附近脚注用语与正文无新的失配，未动。

### S6-N1-09（对应 S6-09）`happiness.md` L1166　是否改：**否**

- 范围：happiness.md L1166（欲乐、增上心之乐、出世间之乐）
- 现文：天人众生以感官所缘和活动自娱。梵天神则满足于一种精细的心理乐，包括禅那之乐。阿罗汉，已经超越欲乐的束缚，完全证悟了涅槃之乐。须陀洹则可体验所有三个层面的乐——欲乐（kāma-sukha）、增上心之乐（adhicitta-sukha）和出世间之乐（lokuttara-sukha）——因为他们尚未放弃其中任何一种。
- th_pali：泰文 23-happiness-2.txt L1277：「บุคคลโสดาบันเข้าถึงความสุขใน ๓ ภูมินั้น ทั้งกามสุข ทั้งอธิจิตตสุข และโลกุตรสุข」——欲乐、增上心乐、出世间乐三项同列，对称；CN 补齐首项 kāma-sukha。
- en：EN E556：“…of sense pleasure, happiness of the higher mind ( adhicitta-sukha ), and transcendent happiness ( lokuttara-sukha )”：EN 的欲乐无括注；CN 补 kāma-sukha。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-11：并列三层整组注；kāma-sukha 在本章其它处已带括注，格式相同；新增拉丁词已登记。
- cn_reader：欲乐、增上心之乐、出世间之乐三项都带括注。N1 不改。
- 脚注对齐（T40-12）：本组是 T40-11 正文／列举改动；附近脚注用语与正文无新的失配，未动。

### S6-N1-10（对应 S6-10）`the-buddhist-teachings-on-desire.md` L1332　是否改：**否**

- 范围：the-buddhist-teachings-on-desire.md L1332（四梵住：慈、悲、喜、舍）
- 现文：\[50\] 四梵住（brahmavihāra）：慈（mettā）、悲（karuṇā）、喜（muditā）和舍（upekkhā）。[&nbsp;↩&nbsp;](#fr-fn50)
- th_pali：泰文 21-the-buddhist-teachings-on-desire.txt L1925（脚注 2077）：「ธรรม ๔ คือ เมตตา กรุณา มุทิตา อุเบกขา นี้ นิยมเรียกชื่อรวมชุดว่า พรหมวิหาร ๔」——慈悲喜舍四项同列；CN 四项括注对称。
- en：EN FN50：“lovingkindness, compassion ( karuṇā ), empathetic joy ( muditā ), and equanimity ( upekkhā )”：EN 的慈无括注；CN 补 mettā。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-11：四梵住为正式并列组，整组注；新增拉丁词已登记。
- cn_reader：慈、悲、喜、舍四梵住都带括注，对称。N1 不改。
- 脚注对齐（T40-12）：本组是 T40-11 正文／列举改动；附近脚注用语与正文无新的失配，未动。

### S6-N1-11（对应 S6-11）`three-characteristics.md` L1794　是否改：**否**

- 范围：three-characteristics.md L1794（广闻多学等并列）
- 现文：> 比丘们，只要比丘们具足信、惭、愧、广闻多学、精进的决心、安住的正念和智慧，他们就可望繁荣而不衰退。〔参见附注 3.4“无常与履行职责”〕  
- th_pali：泰文 03-three-characteristics.txt L3559：「ผู้เล่าเรียนศึกษามาก (พหูสูต)... เป็นผู้ตั้งหน้าเพียร... เป็นผู้มีสติกำกับตัว... เป็นผู้มีปัญญา」——泰文只给“多闻”一项附名，但这是泰文对释义的附名，CN 的七法清单按 T40-11 组内对称处理（删去单挂的 bahussuta）。
- en：EN E860：“with faith, with modesty, with fear of wrongdoing, with much learning ( bahussuta ), with energetic resolve, with established mindfulness, and with wisdom”：EN 只括注 bahussuta；CN 按整组不加删去。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-11；非辨义语境；词表中 bahussuta 另有多闻者等译法，不在本步范围（本步不改）。
- cn_reader：并列项不再只给「广闻多学」加 bahussuta。N1 不改。
- 脚注对齐（T40-12）：本组是 T40-11 正文／列举改动；附近脚注用语与正文无新的失配，未动。

### S6-N1-12（对应 S6-12）`law-of-kamma.md` L2036　是否改：**否**

- 范围：law-of-kamma.md L2036（业、心、物理法则、食物）
- 现文：\[5\] 阿毗达摩学者会指出，虽然由五蕴组成的人类受制于所有自然法则，但五蕴中只有部分是作为业的结果而生起并直接受业支配的。例如，阿毗达摩区分了我们身体的物质形式（rūpa-dhamma）可能作为业（kamma）、心（citta）、物理法则（utu）或食物（āhāra）的结果而生起。[&nbsp;↩&nbsp;](#fr-fn5)
- th_pali：泰文 05-law-of-kamma.txt L235–237（脚注 401）：「รูปธรรมในร่างกายของเรา อภิธรรมก็แยกว่า เกิดจากกรรมก็มี เกิดจากจิตก็มี เกิดจากอุตุก็มี เกิดจากอาหารก็มี」——业、心、时节、食四种起因同列，对称；CN 四项括注一致。
- en：EN FN5：“…as a consequence of kamma, of mind ( citta ), o[f temperature ( utu ) or food ( āhāra )]”：EN 的 kamma 无括注；CN 补 kamma。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-11：并列四因整组注；kamma 为本章核心词，此行补括注与同行其余三项一致；新增拉丁词已登记。
- cn_reader：业、心、物理法则、食物四项都带括注。N1 不改。
- 脚注对齐（T40-12）：本组是 T40-11 正文／列举改动；附近脚注用语与正文无新的失配，未动。

### S6-N1-13（对应 S6-13）`awakened-beings.md` L2733　是否改：**否**

- 范围：awakened-beings.md 脚注 162 L2733（处、界、缘起；与 S6-36 同行）
- 现文：\[162\] 义注将这里的“已生成的（bhūta）”定义为五蕴。义注师声称这只是描述有学和无学修行方式的一种方法。事实上，“已生成的”在这里可以通过多种方式定义，例如作为处、界或缘起中的因素（SA. II. 61）。[&nbsp;↩&nbsp;](#fr-fn162)
- th_pali：泰文 09-principles-attaining-nibbana.txt L1265：「คำบาลีว่า “ภูต” อรรถกถาว่าหมายถึงขันธ์ ๕; … อาจแสดงได้หลายแง่ เช่น ตามแนวขันธ์ ๕ ตามแนวอายตนะ ตามแนวธาตุ และตามแนวปัจจัยหรือปฏิจจสมุปบาท (สํ.อ.๒/๗๘)」——五蕴、处、界、缘起四项同列，均为泰文转写名、无单项巴利；补充遍据此改为“处、界或缘起中的因素”全组不注（与同注里不注的“五蕴”一致），撤回原 S6-13 所加 āyatana 并删 dhātu。
- en：EN FN162：'…for example as the sense spheres, the elements ( dhātu ), or as the factors in Dependent Origination'——EN 只注 dhātu；CN 按 T40-11 整组统一，取“全组不注”。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-11（组内对称；同注中“五蕴”本就不注）。拉丁词变化已在 latin-allow.json 更新 awakened L2733 条。
- cn_reader：「处、界或缘起中的因素」全组不注，与同注「五蕴」及泰文四项同列一致。N1 不改。
- 脚注对齐（T40-12）：本组是 T40-11 正文／列举改动；附近脚注用语与正文无新的失配，未动。

### S6-N1-14（对应 S6-14）`path-factors-of-wisdom.md` L89　是否改：**否**

- 范围：path-factors-of-wisdom.md L89 及附近（十种业道）
- 现文：见地、个人理解和珍视的信念对人们的生活方式以及整个社会都发挥着巨大的影响和控制作用。在十种业道（kamma-patha）的教导中，diṭṭhi 被归类为意业，其后果比身业和语业都更为严重。[\[5\]](#fn-fn5){:id="fr-fn5"}这是因为意业是身业和语业的根本原因。见地能够引导个人、社会或全人类走向繁荣和自由，或者走向衰落和毁灭。
- th_pali：泰文 14-path-factors-of-wisdom.txt L131：「ในกรรมบถ ท่านจัดทิฏฐิเข้าเป็นมโนกรรม…」；L158 脚注：「เป็นมโนกรรม ในกรรมบถ…」——身、语、意三业同列；CN 括注对称。
- en：EN 正文 "ten courses of action (kamma-patha)"；本书词表 kusala-kammapatha＝十善业道。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12：正文与脚注同词；词表一致（业道）。
- cn_reader：「十种业道（kamma-patha）」是通行说法，与脚注／正文对齐。N1 不改。
- 脚注对齐（T40-12）：T40-12：业道与正文／脚注用语对齐。

### S6-N1-15（对应 S6-15）`awakened-beings.md` L2415　是否改：**否**

- 范围：awakened-beings.md 脚注 56 L2415 及正文「可厌」锚点
- 现文：\[56\] 警惕将“可厌（paṭikkūla）”一词解释得过于狭隘，只理解为“肮脏”或“令人恶心”。经文中在可厌中观见不可厌的例子包括以慈爱心看待身体不具吸引力的人，或从构成元素的角度看待不愉快的物质对象，从而将其视为可取或悦目的。同样，从无常的角度或通过分析其组成元素来看待通常被认为是美丽的人或物，则是在不可厌中观见可厌的例子。更多解释请参见：Ps. II. 212.[&nbsp;↩&nbsp;](#fr-fn56)
- th_pali：泰文 06-nibbana-supreme-peace.txt L1330–1333 正文用 ปฏิกูล／ไม่ปฏิกูล；L1357 脚注：「คำว่า “ปฏิกูล” ไม่พึงมองความหมายแคบๆ อย่างที่มักเข้าใจทำนองว่าสกปรก …」——泰文脚注与正文用同一个词 ปฏิกูล，支持 CN 脚注与正文统一用“可厌”；泰文只举“肮脏”（สกปรก），CN 的“令人恶心”跟 EN 'disgusting'。
- en：EN fn56：repulsive／non-repulsive，“dirty”“disgusting”；CN 版把 repulsive 译作「可厌」。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12：正文与脚注译名一致；脚注数量、编号、锚点不变；glossary 中 paṭikkūla-manasikāra 为厌逆作意，与「可厌」同系。
- cn_reader：正文作「可厌」，脚注「令人恶心」避免与「可厌／厌恶」同义反复，读来清楚。N1 不改回。
- 脚注对齐（T40-12）：T40-12：脚注与正文「可厌」对齐；「令人恶心」为避免同义反复的连带改动。

### S6-N1-16（对应 S6-16）`calm-and-insight.md` L1336　是否改：**否**

- 范围：calm-and-insight.md L1336（虚空遍处）及正文用语
- 现文：\[92\] VismṬ.：Iddhividhaniddesavaṇṇanā, Abhiññākathāvaṇṇanā 解释说，无色禅不能通过观想空间而证得。尽管观想光明有助于证得“天眼”，但在这里，它等同于观想白色（odāta），因此无需区分。在义注中，证得无色禅的人必须通过观想九遍处中的某一个（不包括虚空遍处）来证得四禅（参见：Vism. 326）。[&nbsp;↩&nbsp;](#fr-fn92)
- th_pali：泰文 09-principles-attaining-nibbana.txt L586 正文：「(คือยกเว้นอาโลกกสิณและอากาสกสิณ)923」；脚注 923（L608–610）：「วิสุทฺธิ.ฏีกา ๒/๒๔๘ แสดงเหตุผลว่า ไม่ใช้อากาสกสิณ … เว้นอากาสกสิณ ดู วิสุทฺธิ.๒/๑๓๒」——正文与脚注用同一个“虚空遍”（อากาสกสิณ），支持 CN 脚注对齐正文译名。
- en：EN fn92 为 "(excluding the space kasiṇa)"；CN 正文已作虚空遍处。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12：脚注对齐正文；虚空与无色界「空无边处」的「空」对应关系不改。
- cn_reader：「虚空遍处」与正文用语一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「虚空遍处」对齐。

### S6-N1-17（对应 S6-17）`the-supernatural-and-the-divine.md` L797　是否改：**否**

- 范围：the-supernatural-and-the-divine.md 脚注 43 L797 及正文「魔罗的势力范围」
- 现文：\[43\] 魔罗的势力范围 = māra-dheyya；参见：MA. I. 34；SnA. I. 44。[&nbsp;↩&nbsp;](#fr-fn43)
- th_pali：泰文 20-the-supernatural-and-the-divine.txt L686：「เขตอำนาจของมาร เรียกว่า มารไธย (มารเธยฺย); ดู ม.อ.๑/๔๕; สุตฺต.อ.๑/๕๔」——“魔的势力范围”，与 CN 正文“势力范围”相合；补充遍据此删去“英文版作‘领域或帝国’”的附注，脚注直接用正文词。
- en：EN FN43：'Māra’s domain or empire = māra-dheyya'——EN 说法与泰文“势力范围”同义；CN 不需另注英文版。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12；不新增拉丁词。
- cn_reader：「魔罗的势力范围」与正文、泰文一致；不需再交代英文「领域或帝国」。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「势力范围」对齐。

### S6-N1-18（对应 S6-18）`wise-reflection.md` L1980　是否改：**否**

- 范围：wise-reflection.md 脚注 58 L1980，正文锚点 L1163「日日吉祥者」
- 现文：\[58\] 另参见 [MN 132–134 / M iii 189-202](https://aipali.true-dhamma.com/sutta/mn/pannasa-3-upari/vagga-04-vibhanga/mn-132-anandabhaddekaratta/){: target="_blank" rel="noopener"} 中紧随其后的经文。“日日吉祥者”是对 bhaddekaratta 的翻译，字面意思是“一夜吉祥之人”；它也可以翻译为“每夜都带来好运之人”。[&nbsp;↩&nbsp;](#fr-fn58)
- th_pali：泰文 13-wise-reflection.txt L1956–1957：「(ผู้มีแต่ละวันเจริญดี แปลจาก ภทฺเทกรตฺต ซึ่งแปลโดยพยัญชนะว่า ผู้มีราตรีเดียวเจริญ จะแปลว่า ผู้มีแต่ละราตรีนำโชค ก็ได้)」——泰文脚注先给正文用的译名（ผู้มีแต่ละวันเจริญดี），再给字面义；CN 脚注首个引语对齐正文“日日吉祥者”。
- en：EN fn58："One who prospers each and every day" is a translation of bhaddekaratta。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12：脚注所引的译名与正文一致；字面义与另译保留。
- cn_reader：正文 L1163 作「日日吉祥者」，脚注引语已对齐。同注「一夜吉祥之人」「每夜都带来好运之人」是字面／别译说明，不是正文引语，保留「之人」无碍。N1 不改。
- 脚注对齐（T40-12）：T40-12：引语与正文「日日吉祥者」对齐。

### S6-N1-19（对应 S6-19）`awakened-beings.md` L2583　是否改：**否**

- 范围：awakened-beings.md 脚注 112 L2583，正文 L789「导向证悟真理的随顺忍」
- 现文：\[112\] 请注意，正文“导向证悟真理的随顺忍（anulomikā khanti）”一语，原书译作“有助于证悟真理的考察”。“忍（khanti）”在此用作智慧的一个方面，而不仅仅指忍耐；可将此意义与：Ps. I. 123-124；Ps. II. 236, 238；Vbh. 324-325, 340 相比较。（VbhA. 411 指出，“忍〔khanti〕”是“慧〔paññā〕”的同义词；VbhA. 459 指出，“随顺忍〔anulomikā khanti〕”是观智〔vipassanā-ñāṇa〕；此意义上的“忍〔khanti〕”有时被翻译为“忍智〔khanti-ñāṇa〕”。）[&nbsp;↩&nbsp;](#fr-fn112)
- th_pali：泰文 06-nibbana-supreme-peace.txt L2003 正文：「พินิจที่เกื้อแก่การบรรลุสัจจะ (อนุโลมิกาขันติ)」；L2059 脚注：「พึงสังเกตว่า ในที่นี้แปลคำ “อนุโลมิกา ขนฺติ” ว่า ข้อพินิจที่เกื้อแก่การบรรลุสัจจะ…」——这是作者本人的译法，不是英文版的；补充遍把“英文版译为”改为“原书译作”，并点明正文写作“导向证悟真理的随顺忍”。
- en：EN FN112：'Note that anulomikā khanti is translated here as ’investigation conducive to the realisation of truth’.'——EN 跟随原书译法。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12；不新增拉丁词。
- cn_reader：「正文……一语，原书译作……」把中文正文与作者原译分开，泰文是作者本人的译法，用「原书」准确。读来清楚。N1 不改。
- 脚注对齐（T40-12）：T40-12：点明正文用语，并交代原书译法。

### S6-N1-20（对应 S6-20）`calm-and-insight.md` L1237　是否改：**否**

- 范围：calm-and-insight.md 脚注 59 L1237（已被 S6-58／P-026 取代；按当前「带偏」文本审）
- 现文：\[59\] 义注将法掉举（dhammuddhacca）归类为“观的染污”（vipassanūpakilesa）：AA. III. 143；Vism. 634。此处把术语 viggahita 译为“带偏”（被牵引而偏离），依据 VismṬ.：Maggāmaggañāṇadassanavisuddhiniddesavaṇṇanā, Vipassanupakkilesakathāvaṇṇanā。[&nbsp;↩&nbsp;](#fr-fn59)
- th_pali：泰文 09-principles-attaining-nibbana.txt L142–143 正文：「๔. ธัมมุทธัจจวิคคหิตมานัส วิธีปฏิบัติเมื่อจิตถูกชักให้เขวด้วยธรรมุธัจจ์ คือความฟุ้งซ่านธรรม หรือตื่นธรรม …881」；脚注 881（L165–166）：「…คำว่า “วิคคหิต” ได้แปลว่า ชักให้เขว หรือเขว ตามแนววิสุทฺธิ.ฏีกา ๓/๕๑๐」——泰文正文和脚注都用“被牵引而偏离”（ชักให้เขว），两处一致。本条（第四种修习的正文标题与脚注 59）列为方向性选择，见 increment.md 第 6 节，不改。
- en：EN fn59："The term viggahita is here translated as ’excited and agitated’ in line with VismṬ."
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12：脚注与正文对齐，不动正文（B09 已定的「所攫」）；是否改回「兴奋掉举」见本步说明（备选 B，未开 P）。
- cn_reader：当前脚注已按 P-026 建议 D 写「带偏」，见 S6-58。N1 不改回。
- 脚注对齐（T40-12）：见 S6-58。

### S6-N1-21（对应 S6-21）`happiness.md` L2599　是否改：**否**

- 范围：happiness.md 脚注 L2599 及正文「束缚众生于世间的羁绊」
- 现文：\[57\] 参见：[AN 9.38 / A iv 430](https://aipali.true-dhamma.com/sutta/an/nipata-09/an-09-032-041-maha/#7-an-938-顺世婆罗门经-lokāyatikasutta){: target="_blank" rel="noopener"}。“束缚众生于世间的羁绊”是 visattikā 的翻译，通常等同于 taṇhā（“渴爱”）；有时被翻译为“渴爱之桎梏”。[&nbsp;↩&nbsp;](#fr-fn57)
- th_pali：泰文 22-happiness-1.txt L1004 正文：「พ้นโยงใยที่เหนี่ยวพันให้ติดอยู่ในโลกไปได้แล้ว2126」；L1017 脚注：「(โยงใยที่เหนี่ยวพันให้ติดอยู่ แปลเอาความจากคำว่า “วิสัตติกา” …)」——脚注直接重复正文词，支持 CN 脚注对齐正文。
- en：EN fn57：’The bonds that bind one to the world’ is a translation of visattikā。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12：脚注引用词与正文逐字一致。
- cn_reader：脚注引语与正文「束缚众生于世间的羁绊」一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文引语对齐。

### S6-N1-22（对应 S6-22）`wise-reflection.md` L1926　是否改：**否**

- 范围：wise-reflection.md 脚注 40 L1926 及正文「事物的根源」「考察事物」
- 现文：\[40\] “事物的根源”是 yoniso 的翻译。义注以崇高、理想化的角度解释《巴利三藏》中的这段话，指出此处的“考察事物”指的是对四圣谛的如理作意，通过道智（magga-paññā）和观（vipassanā）来证悟实相——AA. IV. 1。[&nbsp;↩&nbsp;](#fr-fn40)
- th_pali：泰文 13-wise-reflection.txt L1316 正文：「“พึงวิจัยธรรมให้ถึงต้นเค้า จึงจะเข้าใจอรรถแจ้งชัดด้วยปัญญา”1339」；脚注 1339：「(ให้ถึงต้นเค้า แปลจาก โยนิโส) …」——脚注重复正文词“到根源”，支持 CN 对齐。
- en：EN fn40："’The source of things’ is a translation of yoniso… an investigation of things here refers to…"
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12：脚注引用的词与正文一致；不改脚注结构与出处。
- cn_reader：「事物的根源」「考察事物」与正文一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文用语对齐。

### S6-N1-23（对应 S6-23）`path-factors-of-virtuous-conduct.md` L2101　是否改：**否**

- 范围：path-factors-of-virtuous-conduct.md 脚注 74 L2101 及正文「法」
- 现文：\[74\] 译者注：英文译者在此把“法”（Dhamma）译为“究竟真理”，中文正文作“法”。这里指 paramattha-sacca，与世俗谛（sammati-sacca）形成对比。关于 paramattha-sacca（究竟真理）的更多信息，请参阅第二章“六处”。[&nbsp;↩&nbsp;](#fr-fn74)
- th_pali：泰文无此译者注（EN 原文为 'Trans.:' 英译者注）。对应泰文正文 15-path-factors-of-virtuous-conduct.txt L474：「๑) ศีลในระดับที่เป็นธรรม (ธรรมขั้นศีล) …」——泰文正文作“法”（ธรรม），与 CN 正文“法”一致。
- en：EN FN74：'Trans.: note that I am translating Dhamma here as ’absolute truth’, thus referring to paramattha-sacca …'——第一人称“我”是英译者。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：CN 读者视角优先；不新增拉丁词；冒号只用一个。
- cn_reader：「英文译者在此把“法”译为“究竟真理”，中文正文作“法”」一句说清来源与正文用词，不再重复「本注出自英文译者」。N1 不改。
- 脚注对齐（T40-12）：T40-12：正文作「法」，脚注说明英文译者的译法。

### S6-N1-24（对应 S6-24）`awakened-beings.md` L3009　是否改：**否**

- 范围：awakened-beings.md 脚注 254 L3009 及正文「家长」
- 现文：\[254\] “家长”译自 kula-pati。kula 通常译作“家族”或“血统”，但此词最初意为“团体”“伙伴”或“党派”。它可以指同等社会地位的人，其定义可以扩展到从事相同活动或有共同利益的人：一个组织、机构或企业。例如，印度那烂陀大学（Nālandā University）于公元 1193 年被毁，其校长就被称为 kula-pati。[&nbsp;↩&nbsp;](#fr-fn254)
- th_pali：泰文 18-a-noble-life-essay1.txt L1362 正文：「หัวหน้าครอบครัว หัวหน้าวงศ์ตระกูล หัวหน้าสถาบันและกิจการต่างๆ…」；L1385–1388 脚注：「คำว่าหัวหน้าตระกูล มาจาก กุลปติ คือ กุลบดี; …」——脚注重复正文词“家族之长”，支持 CN 对齐。
- en：EN fn254："’Family leader’ is translated from kula-pati"。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12：脚注引用词与正文一致；其余说明不变。
- cn_reader：「家长」与正文一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「家长」对齐。

### S6-N1-25（对应 S6-25）`awakened-beings.md` L2910　是否改：**否**

- 范围：awakened-beings.md 脚注 221 L2910 及正文「尚未达到觉悟阶段的圣弟子」
- 现文：\[221\] 在“尚未达到觉悟阶段的圣弟子”或“未觉悟的圣弟子”这一表达中，“圣弟子”（ariya-sāvaka）一词在此指的是“佛陀，这位圣者的弟子”，而不是指“一位圣者弟子”。[&nbsp;↩&nbsp;](#fr-fn221)
- th_pali：泰文未找到对应句：已在 06–09 章及全书检索 อริยสาวก 相关表述，未找到与 EN FN221 对应的脚注；本条只按 EN 与 CN 正文判断。
- en：EN fn221："noble disciples who have not yet reached a stage of awakening"；CN 书中「awakening」多作觉悟。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12：脚注引用词与正文一致；脚注二次括注不改。
- cn_reader：「尚未达到觉悟阶段的圣弟子」与正文「觉悟」统一。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「觉悟」对齐。

### S6-N1-26（对应 S6-26）`calm-and-insight.md` L1231　是否改：**否**

- 范围：calm-and-insight.md 脚注 57 L1231 及正文「出定」
- 现文：\[57\] 此处的“出定”，与义注所说“出离由该等至所增强的心识状态”相符，也就是不以禅那为基础。[&nbsp;↩&nbsp;](#fr-fn57)
- th_pali：泰文 09-principles-attaining-nibbana.txt L102–104 正文：「…จะออกจากฌานสมาบัตินั้นๆ ก่อนแล้ว จึงพิจารณาสังขารธรรม…879」；脚注 879（L124 起）：「คำว่าออกจากสมาบัติในกรณีนี้ เทียบกับความหมายชั้นอรรถกถา หมายถึง…」——泰文脚注引的是“出定”（ออกจากสมาบัติ）这个词本身；补充遍把引语改为正文用词“出定”。
- en：EN FN57：'’Emerging from the jhānas’ here corresponds with the commentarial explanation…'
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12。
- cn_reader：脚注引正文原词「出定」，对得上。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「出定」对齐。

### S6-N1-27（对应 S6-27）`dependent-origination.md` L2245　是否改：**否**

- 范围：dependent-origination.md 脚注 46 L2245 及正文「外在的名色」
- 现文：\[46\] 译者注：菩提比丘（Bhikkhu Bodhi）认为，这里的“外在的名色”代表了意识可体验的整个领域；见《佛陀的相应部经文》（The Connected Discourses of the Buddha），Wisdom Press，第 740 页，注 48。[&nbsp;↩&nbsp;](#fr-fn46)
- th_pali：泰文无此译者注（EN 'Trans.' 注）。对应泰文正文 04-dependent-origination.txt L1028：「กายนี้นั้นเอง กับนามรูปภายนอก จึงมีเป็น ๒ อย่าง」。
- en：EN fn46：’external name-and-form’。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12：脚注引用的词与正文一致；译者注与出处不变。
- cn_reader：「外在的名色」与正文一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「外在的名色」对齐。

### S6-N1-28（对应 S6-28）`dependent-origination.md` L2266　是否改：**否**

- 范围：dependent-origination.md 脚注 53 L2266 及正文「经由眼睛所认识」「经由意门」
- 现文：\[53\] 译者注：这里的“经由眼睛所认识”指的是直接的看这个动作。在这种情况下，它指的是看到玫瑰的颜色、形状等，而不将所见解释为“玫瑰”。“经由意门”指的是下一个阶段，即认知该对象。此时才将视觉对象识别为“玫瑰”。[&nbsp;↩&nbsp;](#fr-fn53)
- th_pali：泰文无此译者注（EN 'Trans.' 注）。对应泰文正文 04-dependent-origination.txt L1306–1307：「ดอกกุหลาบที่มีอยู่ ก็คือดอกกุหลาบที่กำลังถูกรับรู้ทางจักษุประสาท หรือทางมโนทวารในขณะนั้นๆ」。
- en：EN fn53："’known through the eye’… ’by way of the mind-door’"。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12：脚注引用词与正文一致。
- cn_reader：「经由眼睛所认识」「经由意门」与正文一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「经由眼睛所认识」「经由意门」对齐。

### S6-N1-29（对应 S6-29）`dependent-origination.md` L2494　是否改：**否**

- 范围：dependent-origination.md 脚注 129 L2494（补充遍已改回「清净者」）及偈颂锚点
- 现文：\[129\] “清净者”一词是巴利语 brāhmaṇa 的翻译，这里指的是阿罗汉，即漏尽者（khīṇāsava）。婆罗门用 brāhmaṇa 一词来描述那些已净化并超越诸恶的人。[&nbsp;↩&nbsp;](#fr-fn129)
- th_pali：泰文 04-dependent-origination.txt L2700 偈颂：「ธรรมทั้งหลายปรากฏแก่วิสุทธชน ผู้มีความเพียรเพ่งอยู่」；脚注 390（L2726）：「คำบาลีเดิมว่า “พฺราหฺมณ” … ใช้คำแปลว่า “วิสุทธชน” …」——泰文偈颂和脚注都用名词“清净之人”（วิสุทธชน）；EN 'purified one'。补充遍据此撤回 S6-29，恢复脚注“清净者”。
- en：EN FN129：'’Purified one’ is a translation of the Pali brāhmaṇa…'——名词。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12；对基线零改动。
- cn_reader：偈颂作「清净……的人」，脚注「清净者」本来就对；已改回，N1 维持。
- 脚注对齐（T40-12）：T40-12：脚注「清净者」与偈颂「清净……的人」相符，维持改回。

### S6-N1-30（对应 S6-30）`nibbana-supreme-peace.md` L1516　是否改：**否**

- 范围：nibbana-supreme-peace.md 脚注 94 L1516，正文 L975「自我见」「执着于它」
- 现文：\[94\] 此处所说对自我见的执着，就是执取自我见（attavādupādāna）。[&nbsp;↩&nbsp;](#fr-fn94)
- th_pali：泰文 10-conclusion-nibbana.txt L663–664 正文：「“เรามองไม่เห็นความยึดถือวาทะว่ามีว่าเป็นอัตตา อย่างใด ที่เมื่อยึดติดถือมั่นเข้าแล้ว …”1024」；脚注 1024：「…ความยึดถือวาทะว่ามีว่าเป็นอัตตา คือ อัตตวาทุปาทาน แปลสั้นว่า ลัทธิอัตตา…」——脚注直接说“正文这个‘执持自我之说’就是 attavādupādāna”；补充遍把 CN 脚注改成“此处所说对自我见的执着，就是执取自我见（attavādupādāna）”，用词与正文及本章 L969 一致。
- en：EN FN94：'Here, the ’doctrine of self’ is precisely an attachment to the belief in self ( attavādupādāna ).'
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12；与本章 L969 术语一致；不新增拉丁词。
- cn_reader：正文 L975「凡执着于它的人」的「它」即自我见；脚注说明这种执着就是执取自我见（attavādupādāna），与本章 L959、L969 用语衔接，并不把「执着」「执取」混成一个词。读来清楚。N1 不改。
- 脚注对齐（T40-12）：T40-12：对应正文「自我见」「执着于它」；术语对齐本章「执取自我见」。

### S6-N1-31（对应 S6-31）`wise-reflection.md` L1869　是否改：**否**

- 范围：wise-reflection.md 脚注 21 L1869 及正文「仔细考察」
- 现文：\[21\] 在经中，术语 yoniso-upaparikkhā（“仔细考察”）被用作 yoniso-manasikāra 的替代词。[&nbsp;↩&nbsp;](#fr-fn21)
- th_pali：泰文 13-wise-reflection.txt L932：「ในสูตรนี้ใช้คำ โยนิโสอุปปริกขา แทน โยนิโสมนสิการ = ตรวจดูโดยตลอด」——脚注释义与正文“仔细考察”对应，支持 CN 对齐。
- en：EN fn21："yoniso-upaparikkhā (’thorough investigation’)"。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12：脚注与正文同词。
- cn_reader：「仔细考察」与正文一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「仔细考察」对齐。

### S6-N1-32（对应 S6-32）`calm-and-insight.md` L1219　是否改：**否**

- 范围：calm-and-insight.md 脚注 53 L1219，正文「如果他安住于此〔初禅〕」
- 现文：\[53\] “如果他安住于此”译自巴利文：so tattha ṭhito。AA. IV. 196 解释为：“若他安住于初禅（或依次的每个禅那），他便修习出强有力的观并证得阿罗汉果。”另一个定义是：“他以三法印（tilakkhaṇa）为禅修所缘来安住于观”（MA. III. 188）。MA. III. 14 和 AA. V. 85 解释为：“他安住于止（samatha）与观（vipassanā）。”[&nbsp;↩&nbsp;](#fr-fn53)
- th_pali：泰文 09-principles-attaining-nibbana.txt L75：「“เธอดำรงอยู่ใน (ปฐมฌาน) นั้น” แปลจากบาลีว่า “โส ตตฺถ ฐิโต” แปลตามตัวว่า “เธอดำรงอยู่ในนั้น” …」——脚注先重复正文译文再给字面义，支持 CN 对齐正文。
- en：EN fn53："’If he sustains (the first jhāna)’ is translated from the Pali: so tattha ṭhito"。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12；T40-10 的〔〕只用于正文引文中的编辑增补，脚注引用词用正文词。
- cn_reader：正文「如果他安住于此〔初禅〕」，脚注引连续前半「如果他安住于此」，对应 so tattha ṭhito。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「如果他安住于此」对齐。

### S6-N1-33（对应 S6-33）`awakened-beings.md` L2394　是否改：**否**

- 范围：awakened-beings.md 脚注 49 L2394，锚点正文 L294（只写 bhāvitatta）
- 现文：\[49\] 偶尔会使用具有类似含义的其他术语来代替 bhāvitatta，特别是“调伏自心者（atta-danta）”，如赞颂佛陀的偈颂：“manussabhūtaṁ sambuddhaṁ attadantaṁ samāhitaṁ ... devāpi taṁ namassanti”（“诚然，虽然是人，但圆满正觉者已证得调伏自心，其心善修习……甚至天人也敬仰他。”）——[AN 6.43 / A iii 345-346](https://aipali.true-dhamma.com/sutta/an/nipata-06/an-06-043-054-dhammika/#1-an-643-象经-nāgasutta){: target="_blank" rel="noopener"}.[&nbsp;↩&nbsp;](#fr-fn49)
- th_pali：泰文 06-nibbana-supreme-peace.txt L973–974（脚注 597）：「บางทีใช้คำอื่นที่มีความหมายเหมือนกัน โดยเฉพาะ “อตฺตทนฺต” (ผู้ฝึกตนแล้ว) …」——泰文本脚注不给 bhāvitatta 任何汉译式标签；锚点所在正文 L294 的 CN 也只写 bhāvitatta。补充遍据此改为“来代替 bhāvitatta”，不再挂“已修习自身者”（原 S6-33 对齐到了 fn43 的锚点 L231，锚点错位）。
- en：EN FN49：'Occasionally other terms with similar meanings are used instead of bhāvitatta, in particular attadanta…'——EN 也只用巴利。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12（以本脚注自己的锚点 L294 为准）；不新增拉丁词。
- cn_reader：锚点 L294 正文只写 bhāvitatta，脚注不再另挂汉译名，避免对错锚点。N1 不改。
- 脚注对齐（T40-12）：T40-12：以本注锚点 L294 为准。

### S6-N1-34（对应 S6-34）`calm-and-insight.md` L291　是否改：**否**

- 范围：calm-and-insight.md L291 第四项非想非非想处定（与 S6-02 同组）
- 现文：以止为先导修观：《无碍解道》（Paṭisambhidāmagga）对此解释道，首先，心专一而不散乱，这就是定。[\[60\]](#fn-fn60){:id="fr-fn60"}这种定可由以下任何原因生起：出离（nekkhamma）之力；无嗔（abyāpāda）之力；光明想（āloka-saññā），它能对抗昏沉；无掉举（avikkhepa）；思惟佛法（dhamma-vavatthāna），它能遣除疑惑；智（ñāṇa）；悦（pāmojja）；[\[61\]](#fn-fn61){:id="fr-fn61"}初禅；二禅；三禅；四禅；空无边处定（ākāsānañcāyatana）；识无边处定（viññāṇañcāyatana）；无所有处定（ākiñcaññāyatana）；非想非非想处定（nevasaññānāsaññāyatana）；十遍处禅；十随念（anussati）禅修；十不净（asubh……
- th_pali：泰文 09-principles-attaining-nibbana.txt L174–175：「…ด้วยอำนาจอากาสานัญจายตนสมาบัติ วิญญาณัญจายตนสมาบัติ อากิญจัญญายตนสมาบัติ เนวสัญญานาสัญญายตนสมาบัติ ก็ดี」——四项同列、完全对称；巴利 nevasaññānāsaññāyatana 与本章 L238 已用拼写一致。
- en：EN E139 只给前两项括注（ākāsānañcāyatana、viññāṇañcāyatana），后两项不注；EN 本身不对称，CN 不随 EN。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-11 并列名相加注对称；1.2 首次括注同章后文不复注——两条在正式并列组内冲突时，组内对称优先（与 S6-07 happiness L2406 同一标准）。新增拉丁词已在 latin-allow.json 更新 calm L291 条。
- cn_reader：四无色定第四项已补括注，组内对称。N1 不改。
- 脚注对齐（T40-12）：本组是 T40-11 正文／列举改动；附近脚注用语与正文无新的失配，未动。

### S6-N1-35（对应 S6-35）`awakened-beings.md` L2376　是否改：**否**

- 范围：awakened-beings.md 脚注 43 L2376，锚点正文 L231「已修习自身者／自我修习者」
- 现文：\[43\] 这些译文是巴利语“bhāvitatto”一词的翻译，其意义等同于“attānaṁ bhāvetvā vaḍḍhetvā ṭhito”这个短语。bhāvitatta 指已发展自身、安住于这种修习的人；SA. I. 207.[&nbsp;↩&nbsp;](#fr-fn43)
- th_pali：泰文 06-nibbana-supreme-peace.txt L801 正文：「“ภาวิตัตต์” ซึ่งแปลได้ตรงตัวว่า “ผู้มีตนที่พัฒนาแล้ว” หรือ “ผู้ได้พัฒนาตนแล้ว”590」；脚注 590（L812–813）：「…จากคำบาลีว่า “ภาวิตตฺโต” = อตฺตานํ ภาเวตฺวา วฑฺเฒตฺวา ฐิโต (“ภาวิตัตต์” หมายความว่า ผู้ได้เจริญ คือได้พัฒนาตน ดำรงอยู่แล้ว), สํ.อ.๑/๑๙๖」——泰文脚注用原词 ภาวิตัตต์ 作主语解释，不另造译名。
- en：EN FN43：'A bhāvitatta refers to one who has developed oneself and abides in this development; SA. I. 207.' 以巴利作主语。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12 脚注与正文译名一致；不新增拉丁词（bhāvitatta 原有）。
- cn_reader：脚注用 bhāvitatta 作主语，不再引入正文没有的「已修习者」。与 L231 两个译名、与 EN 同构。N1 不改。
- 脚注对齐（T40-12）：T40-12：不以正文没有的「已修习者」作本注用语。

### S6-N1-36（对应 S6-36）`awakened-beings.md` L2733　是否改：**否**

- 范围：awakened-beings.md 脚注 162 L2733「已生成的（bhūta）」（与 S6-13 同行）
- 现文：\[162\] 义注将这里的“已生成的（bhūta）”定义为五蕴。义注师声称这只是描述有学和无学修行方式的一种方法。事实上，“已生成的”在这里可以通过多种方式定义，例如作为处、界或缘起中的因素（SA. II. 61）。[&nbsp;↩&nbsp;](#fr-fn162)
- th_pali：泰文 09-principles-attaining-nibbana.txt L1265：「คำบาลีว่า “ภูต” อรรถกถาว่าหมายถึงขันธ์ ๕; …」——泰文脚注以巴利 ภูต 起头，不另造汉译式标签；CN 用正文同一译名。
- en：EN FN162：'The commentaries define bhūta (’has come to be’) here as…; In fact, bhūta here can be defined in many ways…'——EN 第二处只写 bhūta，不再加注释义。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12；1.2 同一脚注内不重复括注。拉丁词减少一处 bhūta，已在 latin-allow.json 更新 awakened L2733 条。
- cn_reader：「已生成的（bhūta）」与正文一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「已生成的」对齐。

### S6-N1-37（对应 S6-37）`awakened-beings.md` L2406　是否改：**否**

- 范围：awakened-beings.md 脚注 53 L2406「身的修习／心的修习」及正文
- 现文：\[53\] 义注解释说，这里的“身的修习（kāya-bhāvanā）”指观禅（vipassanā）的修习，而“心的修习（citta-bhāvanā）”指禅定（samādhi），即止禅（samatha）的修习——MA. II. 285.[&nbsp;↩&nbsp;](#fr-fn53)
- th_pali：泰文 06-nibbana-supreme-peace.txt L953–954：「…ภาวนา ๔ อันได้แก่ กายภาวนา (การพัฒนากาย) ศีลภาวนา (การพัฒนาศีล) จิตตภาวนา (การพัฒนาจิต) และ ปัญญาภาวนา (การพัฒนาปัญญา)」——“身的发展／心的发展”，泰文本脚注（义注 MA. II. 285）未找到逐句对应。
- en：EN FN53：'kāya-bhāvanā here refers to insight meditation ( vipassanā ), while citta-bhāvanā refers to concentration…'。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12。
- cn_reader：「身的修习」「心的修习」与正文一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「身的修习／心的修习」对齐。

### S6-N1-38（对应 S6-38）`awakened-beings.md` L2790　是否改：**否**

- 范围：awakened-beings.md 脚注 181 L2790「闻法者（sutavant）」及正文／附录三
- 现文：\[181\] 圣者的教导；善法。关于“闻法者（sutavant）”、“圣弟子（ariya-sāvaka）”和“圣法（ariya-dhamma）”，请参阅附录三。[&nbsp;↩&nbsp;](#fr-fn181)
- th_pali：泰文未找到逐句对应：本注对应泰文附录（00-front-matter.txt L833 目录：「บันทึกที่ ๑: ความหมายของ สุตวา อริยสาวก และอริยธรรม เป็นต้น」）；18-a-noble-life-essay1.txt L109：「…เป็นสุตวา อริยสาวก หรืออริยสาวกผู้มีสุตะ คือได้เรียนรู้อริยธรรม…」——sutavant 取“闻、有所闻”之义。
- en：EN FN181：'On ’learned ones’ ( sutavant ), ’noble disciples’ ( ariya-sāvaka ), and the ’noble Dhamma’…'。EN 用 learned，CN 正文已译“闻法者”。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12。
- cn_reader：「闻法者（sutavant）」与正文／附录指向一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「闻法者」对齐。

### S6-N1-39（对应 S6-39）`awakened-beings.md` L2832　是否改：**否**

- 范围：awakened-beings.md 脚注 195 L2832「贤善凡夫」及正文 L1501、附注 7.6
- 现文：\[195\] 关于多闻圣弟子是贤善凡夫（kalyāṇa-puthujjana）的，请参见：[MN 2 / M i 8](https://aipali.true-dhamma.com/sutta/mn/pannasa-1-mula/vagga-01-mulapariyaya/mn-002-sabbasava/){: target="_blank" rel="noopener"}；MA. I. 72；关于须陀洹或更高阶位的，请参阅下文。[&nbsp;↩&nbsp;](#fr-fn195)
- th_pali：泰文 18-a-noble-life-essay1.txt L250：「…เรียกว่าเป็นกัลยาณปุถุชน1793 เป็นผู้มีศีล มีกัลยาณธรรม…」；17-four-noble-truths.txt L756：「…ก็ได้ชื่อว่าเป็น กัลยาณปุถุชน คือ…」——泰文本脚注未找到逐句对应；术语 กัลยาณปุถุชน 全书一致。
- en：EN FN195：'For learned noble disciples who are kalyāṇa-puthujjana…'。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12；附注 7.6 标题即“贤善凡夫”。
- cn_reader：「贤善凡夫」与正文、附注标题一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「贤善凡夫」对齐。

### S6-N1-40（对应 S6-40）`awakened-beings.md` L1545　是否改：**否**

- 范围：awakened-beings.md 经文引文 L1545；脚注 203 L2856；附录三 L2043、L2047（不改附录与链接经名）
- 现文：> 一位多闻圣弟子（sutavā ariyasāvaka），他遇到了圣者，并善于修习其法（ariya-dhamma），他遇到了善人（sappurisa），并善于修习其法。[\[203\]](#fn-fn203){:id="fr-fn203"}
- th_pali：泰文未找到本经引文的逐句对应；03-three-characteristics.txt L2907 同一经文套语：「…ได้พบเห็นสัตบุรุษทั้งหลาย ฉลาดในสัปปุริสธรรม…」——泰文统一用 สัตบุรุษ，不区分「善人／善士」。
- en：EN FN203：'For more information on sutavā ariyasāvaka , ariya-dhamma , and sappurisa , see Appendix 3.'——EN 脚注不给 sappurisa 的英译；附录三的中文散文用「善人」。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12：脚注对齐正文；经文引文不迁就脚注。词表 sappurisa：正人（善士亦可，依所在章节）〔B10 用户确认〕，没有规定本章必须用「善士」。不改链接经名，不改附录三。
- cn_reader：正文引文、脚注 203、附录三散文都是「善人」，对得上。N1 不改。
- 脚注对齐（T40-12）：T40-12：脚注改从正文与附录三，不改正文引文。

### S6-N1-42（对应 S6-42）`awakened-beings.md` L2979　是否改：**否**

- 范围：awakened-beings.md 脚注 244 L2979，正文 L1849「世间安乐（upadhi-sukha）」
- 现文：\[244\] “世间安乐”（upadhi-sukha）是被烦恼染污的快乐，或三界（欲界、色界、无色界）的快乐。这里的 upadhi 指烦恼。[&nbsp;↩&nbsp;](#fr-fn244)
- th_pali：泰文 18-a-noble-life-essay1.txt L1110：「“บัณฑิตทั้งหลาย ย่อมไม่ให้ทานเพราะเห็นแก่อุปธิสุข (สุขเจือกิเลส คือโลกิยสุข หรือสุขใน…」——泰文用“掺杂烦恼的乐（สุขเจือกิเลส）”解释 upadhi-sukha，即 upadhi 指烦恼。
- en：EN FN244：'’Worldly happiness’ ( upadhi-sukha ) is happiness tainted by defilement…; Upadhi here is translated as defilement.'——EN 正文把 upadhi 译成 defilement 系；CN 正文译“世间安乐”，故说“指”。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12。
- cn_reader：「世间安乐」对齐正文。解释里用「快乐」说明这一安乐的性质（被烦恼染污、三界中的），读来可懂，并不另立译名。末句「指烦恼」清楚。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「世间安乐」对齐；「指烦恼」说明含义，不是说正文把 upadhi 译成「烦恼」。

### S6-N1-43（对应 S6-43）`path-factors-of-concentration.md` L2673　是否改：**否**

- 范围：path-factors-of-concentration.md 脚注 159 L2673，正文 L1686「不净观」「适用于所有情况的禅修」
- 现文：\[159\] Vism. 97；VinA. II. 416；SnA. I. 53。《清净道论》指出，有些教师群体也将不净观（asubha-saññā）归类为适用于所有情况的禅修（sabbatthaka-kammaṭṭhāna）。[&nbsp;↩&nbsp;](#fr-fn159)
- th_pali：泰文 16-path-factors-of-concentration.txt L2121：「…คนควรเจริญอยู่เสมอ ได้แก่ เมตตา และมรณสติ (บางท่านจัด อสุภสัญญา เข้าด้วย)」——正文与此注同一处；泰文无另造名。
- en：EN FN159：'some groups of teachers also classify the perception of foulness ( asubha-saññā ) as sabbatthaka-kammaṭṭhāna.'
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12；本章 asubha 译“不净观”8 处。
- cn_reader：脚注与正文同作「不净观」「适用于所有情况的禅修」，读者不会当成另一套名。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「不净观」「适用于所有情况的禅修」对齐。

### S6-N1-44（对应 S6-44）`path-factors-of-concentration.md` L2292　是否改：**否**

- 范围：path-factors-of-concentration.md 脚注 32 L2292 及正文「舍离」
- 现文：\[32\] 义注声称，“舍离”在这里是指涅槃，即以涅槃为觉知对象（SA. III. 234）。[&nbsp;↩&nbsp;](#fr-fn32)
- th_pali：泰文未找到本脚注的逐句对应（已检索 โวสสัคค 等）。
- en：EN FN32：'here ’relinquishment’ refers to Nibbāna'——与 EN 正文 relinquishment 同词。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12。
- cn_reader：「舍离」与正文一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「舍离」对齐。

### S6-N1-45（对应 S6-45）`path-factors-of-concentration.md` L1612　是否改：**否**

- 范围：path-factors-of-concentration.md L1612 善友名单（背诵三藏者或多闻者）
- 现文：理想情况下，这位善友应该是佛陀；如果不可能，那么依次应是阿罗汉、较低层次的圣者、已证得禅那者、背诵三藏者或多闻者。
- th_pali：泰文 16-path-factors-of-concentration.txt L2028：「ท่านผู้ได้ฌาน ผู้ทรงพระไตรปิฎก จนถึงท่านที่เป็นพหูสูตลดหลั่นกันลงมา」——泰文“多闻”（พหูสูต）与前几项同为普通称谓，不附巴利。
- en：EN E820：'…one who has memorized the Tipiṭaka, or someone who is of great learning ( bahussuta )'——EN 因意译 great learning 才括注；CN“多闻者”本身就是标准译名。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-11；与 S6-11（three L1794 删 bahussuta）同一处理。拉丁词删除已登记 latin-allow.json。
- cn_reader：善友名单末项不再单独挂 bahussuta，读来平。N1 不改。
- 脚注对齐（T40-12）：本组是 T40-11 正文／列举改动；附近脚注用语与正文无新的失配，未动。

### S6-N1-46（对应 S6-46）`six-sense-spheres.md` L802　是否改：**否**

- 范围：six-sense-spheres.md 脚注 19 L802、脚注 20 L805；正文「信（saddhā）」；章名「信心」不改
- 现文：\[19\] 根据《阿毗达摩》，智慧（paññā）、信（saddhā）、见（diṭṭhi）和痴（moha）是“心所”（cetasika），属于行蕴（参见：Comp.: Cetasikaparicchedo）。关于此分类的原因，请参阅第一章“五蕴”。[&nbsp;↩&nbsp;](#fr-fn19)
- th_pali：泰文 02-six-sense-spheres.txt L432：「ศรัทธา ทิฏฐิ โมหะ และปัญญา เป็นเจตสิก อยู่ในหมวดสังขาร ตามหลักฝ่ายอภิธรรม ดู สงฺคห.๗」——同一个 ศรัทธา，与正文同词。
- en：EN FN19：'wisdom ( paññā ), faith ( saddhā ), view ( diṭṭhi ), and delusion ( moha )…'；FN20：'For more on the subject of faith ( saddhā ), see Chapter 14.'
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12。
- cn_reader：脚注 19、20 与正文同作「信（saddhā）」；章名「信心」是标题，不动。N1 不改。
- 脚注对齐（T40-12）：T40-12：脚注 19、20 与正文「信」对齐；章名不改。

### S6-N1-47（对应 S6-47）`virtuous-friendship.md` L742　是否改：**否**

- 范围：virtuous-friendship.md 脚注 15 L742「正人品德／正人法／正人」及正文用语
- 现文：\[15\] [DN 33 / D iii 252](https://aipali.true-dhamma.com/sutta/dn/vagga-03-pathika/dn-33-sangiti/){: target="_blank" rel="noopener"}；[DN 34 / D iii 283](https://aipali.true-dhamma.com/sutta/dn/vagga-03-pathika/dn-34-dasuttara/){: target="_blank" rel="noopener"}；[AN 7.68 / A iv 113-114](https://aipali.true-dhamma.com/sutta/an/nipata-07/an-07-065-074-maha/#4-an-768-善知法经-dhammaññūsutta){: target="_b……
- th_pali：泰文 12-virtuous-friendship.txt L79：「…เรียกว่า สัตบุรุษ1143 บ้าง บัณฑิตบ้าง…」——泰文本章统一用 สัตบุรุษ 一个词。
- en：EN FN15：'another group of qualities for a righteous person…; …are sometimes referred to as sappurisa-dhamma…; sometimes a sappurisa is defined as…; a righteous person and an unrighteous person ( asappurisa )…'——EN 的 righteous person = sappurisa。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12；词表 sappurisa：正人（善士亦可，依所在章节），本章用“正人”。
- cn_reader：「正人品德／正人法／正人」与正文、词表一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「正人」用语对齐。

### S6-N1-48（对应 S6-48）`introduction-to-the-middle-way.md` L913　是否改：**否**

- 范围：introduction-to-the-middle-way.md 脚注 19 L913「自身利益／他人利益」及正文
- 现文：\[19\] 此信息的来源与第一组三种利益：现法利益（diṭṭhadhammikattha）、后世利益（samparāyikattha）和究竟利益（paramattha）的来源相同；参见上文所引经文出处。另请参见 VismṬ.：Cha-anussatiniddesavaṇṇanā, Buddhānussatikathāvaṇṇanā（两处）和 VinṬ.：Paṭhamo Bhāgo, Verañjakaṇḍavaṇṇanā 中关于佛陀功德（buddha-guṇa）的解释，其中指出自身利益（attattha）与智慧（paññā）的关系，以及他人利益（parattha）与慈悲（karuṇā）的关系。[&nbsp;↩&nbsp;](#fr-fn19)
- th_pali：泰文 11-introduction-to-the-middle-way.txt L1142–1143：「…จักรู้ได้ซึ่งประโยชน์ตน (อัตตัตถะ) จักรู้ได้ซึ่งประโยชน์ผู้อื่น (ปรัตถะ) …」——“自己的利益／他人的利益”。
- en：EN FN19：'pointing out the relationship between attattha and paññā , and between parattha and karuṇā'。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12。
- cn_reader：「自身利益」「他人利益」与正文一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「自身利益／他人利益」对齐。

### S6-N1-49（对应 S6-49）`dependent-origination.md` L2587　是否改：**否**

- 范围：dependent-origination.md 脚注 160 L2587，正文 L2019「见存在状态就是存在状态」
- 现文：\[160\] “存在状态” = bhūta；义注说这指的是五蕴。“见存在状态就是存在状态” = “如实见事物”。[&nbsp;↩&nbsp;](#fr-fn160)
- th_pali：泰文 04-dependent-origination.txt L3104：「…สภาพภพ (ภูต อรรถกถาว่า = ขันธ์ ๕) โดยความเป็นสภาพภพ (คือเห็นตามสภาวะที่เป็นจริง)…」——“见存在状态为存在状态（即如实见）”。
- en：EN FN160：'’Sees the state of being as the state of being’ = ’sees things as they really are’'。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12。
- cn_reader：脚注引正文原句「见存在状态就是存在状态」，对得上。正文这句本身不在本批扩大润色范围内。N1 不改。
- 脚注对齐（T40-12）：T40-12：引语与正文原句对齐。

### S6-N1-50（对应 S6-50）`dependent-origination.md` L2257　是否改：**否**

- 范围：dependent-origination.md 脚注 50 L2257 及正文「由过去所做之业造成的」
- 现文：\[50\] “由过去所做之业造成的”（pubbekata-hetu）。[&nbsp;↩&nbsp;](#fr-fn50)
- th_pali：泰文本章未找到该脚注的逐句对应；同一术语见 05-law-of-kamma.txt L2118：「๑. ปุพเพกตเหตุวาท การถือว่าสุขทุกข์ทั้งปวง เป็นเพราะกรรมเก่า」——“皆因旧业”。
- en：EN FN50：'’Caused by what was done in the past’: pubbekata-hetu'。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12。
- cn_reader：「由过去所做之业造成的」与正文一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文对齐。

### S6-N1-51（对应 S6-51）`faith-and-confidence.md` L651　是否改：**否**

- 范围：faith-and-confidence.md 脚注 7 L651 及正文「存在止息」
- 现文：\[7\] 译者注：《中部》的义注（Majjhima Nikāya Aṭṭhakathā）指出，此处“存在止息”（bhava-nirodha）指的是涅槃。[&nbsp;↩&nbsp;](#fr-fn7)
- th_pali：泰文无此译者注（EN 'Trans.:' 英译者注）；术语参照 04-dependent-origination.txt L3117：「…กับ ภวนิโรธ (ความดับภพ) …」。
- en：EN FN7：'Trans.: … ’cessation of being’ ( bhava-nirodha ) here refers to Nibbāna.'
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12。
- cn_reader：「存在止息」与正文一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「存在止息」对齐。

### S6-N1-52（对应 S6-52）`path-factors-of-virtuous-conduct.md` L2044　是否改：**否**

- 范围：path-factors-of-virtuous-conduct.md 脚注 55 L2044 及正文「世俗事物」
- 现文：\[55\] 译者注：这里的“世俗事物”用于涵盖作者使用的两个表达：loka-dhamma 和 loka-āmisa。[&nbsp;↩&nbsp;](#fr-fn55)
- th_pali：泰文无此译者注（EN 'Trans.:'）；对应泰文正文 15-path-factors-of-virtuous-conduct.txt L1540：「…โลกธรรมฉาบไม่ติด โลกามิสถูกไม่เปื้อน…」——正是注中说的 loka-dhamma 与 loka-āmisa。
- en：EN FN55：'Trans.: ’worldly things’ here is used to cover two expressions used by the author: loka-dhamma and loka-āmisa .'
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12。
- cn_reader：「世俗事物」与正文一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「世俗事物」对齐。

### S6-N1-53（对应 S6-53）`path-factors-of-virtuous-conduct.md` L1915　是否改：**否**

- 范围：path-factors-of-virtuous-conduct.md 脚注 12 L1915；引正文连续短语「损害家庭声誉与血脉」
- 现文：\[12\] 译者注：“损害家庭声誉与血脉”指的是非婚生子女的出生，即已婚妇女所生的孩子，其生父不是她的丈夫。[&nbsp;↩&nbsp;](#fr-fn12)
- th_pali：泰文无此译者注（EN 'Trans.:'）。
- en：EN FN12：'Trans.: ’damaging a family’s lineage’ refers to the birth of a non-marital child…'。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12；指向正文的引语用连续原句，不用省略号拆开一个连续短语。
- cn_reader：脚注引正文连续短语「损害家庭声誉与血脉」，不用省略号。N1 不改。
- 脚注对齐（T40-12）：T40-12：引正文连续原句。

### S6-N1-54（对应 S6-54）`path-factors-of-virtuous-conduct.md` L2326　是否改：**否**

- 范围：path-factors-of-virtuous-conduct.md 脚注 149 L2326 及正文「圣者律」
- 现文：\[149\] “圣者律”（ariya-vinaya）一词出现在 [AN 6.45 / A iii 353-354](https://aipali.true-dhamma.com/sutta/an/nipata-06/an-06-043-054-dhammika/#3-an-645-负债经-iṇasutta){: target="_blank" rel="noopener"} 的一首偈颂中；除此之外，它还出现在短语“圣者的律”（ariyassa vinaya）中：[MV 9 / Vin i 315](https://aipali.true-dhamma.com/vinaya/mv/mv-09-campeyya/){: target="_blank" rel="noopener"} = [CV 7 / Vin ii 192](https://aipali.true-dhamma.com/vi……
- th_pali：泰文 15-path-factors-of-virtuous-conduct.txt L82：「…ตัวให้สะอาดในอริยวินัย…」——泰文只用 อริยวินัย 一词，无另造名；本脚注未找到逐句对应。
- en：EN FN149：'The term ariya-vinaya appears in a verse at…; apart from this, it appears in the phrase ariyassa vinaya…'。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12。
- cn_reader：「圣者律」与正文一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「圣者律」对齐。

### S6-N1-55（对应 S6-55）`nibbana-supreme-peace.md` L1480　是否改：**否**

- 范围：nibbana-supreme-peace.md 脚注 82 L1480 及正文「两者的解脱是相同的」
- 现文：\[82\] 泰文译本将“两者的解脱是相同的”译为“两者都通过解脱而解脱”，因为泰文字母的巴利文本读作：yadidaṁ vimuttiyā vimuttanti。缅甸和罗马字版本读作：yadidaṁ vimuttiyā vimuttinti。此短语也出现在 [AN 5.31 / A iii 34](https://aipali.true-dhamma.com/sutta/an/nipata-05/an-05-031-040-sumana/#1-an-531-须摩那王童女经-sumanasutta){: target="_blank" rel="noopener"} 中，泰文译本对此有不同的翻译。义注（SA. III. 292 和 AA. III. 244）将“vimutti”解释为阿罗汉果解脱（arahattaphala-vimutti）。从公元前一世纪左右的经典开始，例如《弥兰王问经》（……
- th_pali：泰文 10-conclusion-nibbana.txt L77–78：「…ข้อความว่า คือวิมุตติกับวิมุตติเหมือนกัน พระไตรปิฎกแปลฉบับภาษาไทยว่า “คือหลุดพ้นด้วยวิมุตติเหมือนกัน” ทั้งนี้เพราะบาลีฉบับอักษรไทยเป็น ยทิทํ วิมุตฺติยา วิมุตฺตนฺติ…」——作者先引正文句“解脱与解脱相同”，再说泰译本的译法。
- en：EN FN82：'The Thai translated edition renders the phrase ’the one liberation is the same as the other’ as…'。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12。
- cn_reader：「两者的解脱是相同的」与正文一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「两者的解脱是相同的」对齐。

### S6-N1-56（对应 S6-56）`wise-reflection.md` L2061　是否改：**否**

- 范围：wise-reflection.md 脚注 85 L2061 及正文「各种个体存在」
- 现文：\[85\] “各种个体存在”是对 attabhāva-paṭilābha 的翻译。[&nbsp;↩&nbsp;](#fr-fn85)
- th_pali：泰文 13-wise-reflection.txt L2720：「สํ.นิ.๑๖/๗๑๖/๓๒๘ (การได้เป็นตัวตนต่างๆ แปลจาก อตฺตภาวปฏิลาภ)」——“种种成为自体”，脚注重复正文词。
- en：EN FN85：'’Forms of individual existence’ is a translation of attabhāva-paṭilābha.'
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-12。
- cn_reader：「各种个体存在」与正文一致。N1 不改。
- 脚注对齐（T40-12）：T40-12：与正文「各种个体存在」对齐。

### S6-N1-57（对应 S6-57）`wise-reflection.md` L637　是否改：**否**

- 范围：wise-reflection.md L637（无明、渴爱、执取、业和食；同句后文「业（kamma）及其果报（vipāka）」不动）
- 现文：2.  第二步是考察缘起性（上述第 1 种方法）。在这里，以各种方式寻找和思惟色法和名法的因缘，例如：按照缘起教法思惟；思惟无明、渴爱、执取、业和食（āhāra）；按照认知过程思惟（例如思惟眼识如何依赖于眼和色法）；以及按照业（kamma）及其果报（vipāka）的循环思惟。所有这些思惟都是缘起思惟的一部分；它们只是将这一教法的不同方面分离并突出出来。
- th_pali：泰文 13-wise-reflection.txt L994：「…พิจารณาตามแนวอวิชชาตัณหาอุปาทานกรรมและอาหาร…」——五项连写同列，均不附巴利。
- en：EN E300：'ignorance, craving, grasping, volitional actions ( kamma ), and nourishment ( āhāra )'——EN 因意译 volitional actions 才括注 kamma；CN 直译“业”，括注失去意义。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：T40-11（例外：罕见单字词“食”）；拉丁词删除已登记 latin-allow.json。
- cn_reader：「无明、渴爱、执取、业和食（āhāra）」中，「食」作术语保留括注，其余不加；同句后文「业（kamma）及其果报（vipāka）」成对，不动。读来清楚。N1 不改。
- 脚注对齐（T40-12）：本组是 T40-11 正文／列举改动；附近脚注用语与正文无新的失配，未动。

### S6-N1-58（对应 S6-58）`calm-and-insight.md` L273　是否改：**否**

- 范围：calm-and-insight.md 正文 L273、L288、L329 与脚注 59 L1237。P-026 建议 D 已决，N1 不改回。
- 现文：4.  心被修行境界引起的掉举带偏时的修行（dhammuddhaccaviggahita-mānasa）。
- th_pali：泰文 09-principles-attaining-nibbana.txt L142–143：「๔. ธัมมุทธัจจวิคคหิตมานัส วิธีปฏิบัติเมื่อจิตถูกชักให้เขวด้วยธรรมุธัจจ」；L157 经文：「ภิกษุใจถูกชักให้เขวไปด้วยธรรมุธัจจ์」；脚注 881（L165–166）：「คำว่า “วิคคหิต” ได้แปลว่า ชักให้เขว หรือเขว ตามแนววิสุทฺธิ.ฏีกา」——泰文把 viggahita 译作「被牵引而偏离」（ชักให้เขว），并说依 VismṬ.。
- en：EN E130：'The way of practice when the mind is distorted or misled by an excitement or agitation in regard to the Dhamma'。EN FN59：'The term viggahita is here translated as ’excited and agitated’ in line with VismṬ.'。英文正文与英文脚注不一致；「兴奋激动」只出自英文脚注。
- norms：N1 按完整 reader 规范（第〇节含四视角、style-guide 全部有效规则）＋完整全书规范（revision-guide 现行条文、1.7 T40-1～T40-14）重读现文：无方引号；无一句多冒号（T40-7）；无英文式分号（T40-3／T40-9）；无新增文言；不补译（RB01-1）；未把本批扩成 B 批次全文润色。 原应用遍规范结论仍成立：完整 reader＋全书规范逐项过。T40-12 已满足。已决事项不得改回。无方引号；无一句多冒号；无英文式分号；不新增文言。
- cn_reader：用户已决正文三处和脚注都用「带偏」。「心被修行境界引起的掉举带偏」结构清楚，四处同一说法。N1 不改回。happiness.md「所攫取」是另一词，不改。
- 脚注对齐（T40-12）：四处均作「带偏」，脚注 59 说明 viggahita 译为“带偏”（被牵引而偏离），依据 VismṬ.。happiness.md「所攫取」是另一词，不在范围。

## 校验

见本目录 `*-n1.txt`：check_punctuation、check_corner_quotes、frozen_check（对 `5e787c3` 及对 N1 前提交）、check-kramdown、dom_skeleton、check_list_patterns、wenyan_scan（applied-n1.json）。
