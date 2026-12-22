# S4 N1 校对增量（m-review-reader-S4-t43u）

- 起点：S4 应用遍书稿提交 `5815450`（HEAD `a96c8c9`，t46u 只改工具包）；S3 交付终点 `2aaa89f`。
- 范围：只看 S4 `applied.json` 的 254 条改动、每条改动需要的句子上下文，以及改动附近的脚注（workflow 5a）。没有重新润色全书。
- 本遍 N1 共 11 条，见 `applied-n1.json`。

## 分类统计

| 类别 | 条数 |
|---|---|
| 术语（S4 改过头的回改，或简称逻辑） | 2 |
| 体例（短介绍位置 3，十六观智序号移到引号外 5） | 8 |
| 脚注对齐（T40-12） | 1 |
| 二次翻译腔 | 0 |
| 不顺 | 0 |
| 合计 | 11 |

## 检查点处理

1. **awakened L1063 删掉「亦即次第住禅」**：保留删除，不改。英文原文是 "all nine 'gradual stages of meditative attainment' (anupubbavihāra-samāpatti)"，并没有这个别名。「次第住禅」只是中文译稿自己加的说法，会模糊已决的区分：九次第住 = anupubbavihāra，九次第定 = anupubbavihāra-samāpatti。图题和 alt 也已经用「九次第定」。
   现在的句子：这八种解脱涵盖了所有九次第定（anupubbavihāra-samāpatti），如图“禅修成就的次第”所示。
2. **「等至（samāpatti，禅定所证的境地）」放在哪里，有无双括号**：
   - nibbana L645：短介绍不放在固定名称「八定」上，与 dependent-origination 中八定的处理一致。
     前：所有八定（samāpatti，禅定所证的境地），即四色界禅那…
     后：所有八定（samāpatti），即四色界禅那…
   - nibbana L685（本章通称「等至」第一次出现）：
     前：仍然局限于神通或等至，而从烦恼束缚中解脱…
     后：仍然局限于神通或等至（samāpatti，禅定所证的境地），而从烦恼束缚中解脱…
     这里多了一个 samāpatti，已登记到 latin-allow。
   - 双括号：S4 改动的各行都没有双括号。calm 脚注[26]「即八定（samāpatti）（参见：…）」在 2aaa89f 已经是两个括号相连，S4 只把「八等至」改成「八定」。这不是 S4 造成的，本遍只记录，不改。
   - 其他各章第一次出现的位置（happiness 103、concentration 827、wise 1786、calm 17、awakened 1034、six-sense 392）都核过，放在通称上，没有问题。
3. **脚注与改动后的正文一致（T40-12，只看改动附近的脚注）**：
   - virtuous L1135 与脚注[60]：S4 改过头。这里的「禅定成就」对应英文 "concentrative attainments"，脚注[60]把它列为「三摩地、禅那、解脱和等至」，是包含等至的上位类。改成「等至」后，脚注读成「等至：……和等至」，自己包含自己。正文和脚注词头一起改回：
     - L1135 前：如等至（samāpatti，禅定所证的境地）或开悟阶段 → 后：如禅定成就或开悟阶段（拉丁词回到基线，已删去 S4 在 latin-allow 的这条登记）
     - L2059 前：\[60\] 等至：三摩地、禅那、解脱和等至；… → 后：\[60\] 禅定成就：三摩地、禅那、解脱和等至；…
     - 本章短介绍移到通称第一次出现处 L1510。前：等至（samāpatti）或觉悟阶段 → 后：等至（samāpatti，禅定所证的境地）或觉悟阶段（不新增拉丁词）
   - 其余改动附近的脚注逐条核过，都一致，不改：calm 166（也称为“灭尽定”）、192、99、173–177、183/184；concentration 55/73/171；nibbana 67（九次第住／九次第定）；virtuous 119。
4. **引号里的序号**：「“（1）名色分别智”」这种写法别扭，把序号移到引号外、名称之前。列表结构不变，L883–899 的列表项本来就是「（4）生灭随观智…」，不动。
   - calm L859 “（1）名色分别智” → （1）“名色分别智”
   - calm L864 “（2）缘摄受智” → （2）“缘摄受智”
   - calm L873 “（3）思惟智” → （3）“思惟智”
   - calm L901 “（13）种姓智” → （13）“种姓智”
   - calm L903 “（15）果智” → （15）“果智”（同一句里的「（14）道智」本来就没有引号，不动；L905「（16）省察智」同样不动）

## 其他发现

- wise L639（术语）：这里是一个“步骤”的名称，不是十六观智里带 -ñāṇa 的名称。泰文是「นามรูปปัจจัยปริคคหะ หรือเรียกสั้นๆ ว่า ปัจจัยปริคคหะ」。S4 改成「缘摄受智」后，和简称「缘摄受」只差一个「智」，而巴利全称和简称的差别是 nāmarūpa，简称的逻辑就不成立了。
  前：这一步骤被称为“缘摄受智”（nāmarūpapaccaya-pariggaha），或简称为“缘摄受”（paccaya-pariggaha）。
  后：这一步骤被称为“名色缘摄受”（nāmarūpapaccaya-pariggaha），或简称为“缘摄受”（paccaya-pariggaha）。
  这里不带「智」，不会和十六观智的（2）缘摄受智冲突。

## 看过但不改

- calm L546「描述佛陀的等至，清楚表明每次成就之间都隔了一段时间」：「成就」在这里指每一次证得的动作，读起来自然，不改。
- nibbana L769「涅槃甚至是从这些等至中解脱」：承接上文「禅那成就」，意思清楚，不改。
- happiness L2410「世间等至之乐（lokiyajhāna-sukha 或 lokiyasamāpatti-sukha）」：可以，不改。
- concentration L857、virtuous L1623「“想受灭尽定”（nirodha-samāpatti）」：按「每章第一次用全称」的规则落实，不改。
- calm L143「这些等至被称为“现法乐住”…」：可以，不改。
- 施教者／受教者、三受、无色界「定」的取舍、P-021、死生智、九次第定、十六观智列表的例外：逐条抽查，没有问题。
- 没有把句子改回英文语序。

## 新措辞 / 未决

- 新措辞只有 wise L639 的「名色缘摄受」。它按泰文全称直译，只用在这一个步骤名上。不新增决定项。
- 待决清单（open-pending）仍为空。

## 校验（第 4 节）

- check-kramdown：warning 0，footnote_definitions 2120（check-kramdown-n1.txt）
- frozen_check vs 7b628af + latin-allow：fn_ref/fn_def 2120/2120，aipali 3300，internal_links 4325，hard_breaks 1540，list_items 2485。唯一的违例是已授权的 calm-and-insight list_markers（len 75→75，十六观智 ol→ul）（frozen_check-n1.txt）
- dom_skeleton vs 2aaa89f：只有 calm-and-insight.md 不同，属于已授权的例外
- wenyan_scan applied-n1.json：0 命中（wenyan-n1.txt）
- check_list_patterns：HEAD=35 MIX=6，与基线相同（list-patterns-n1.txt）
- check_punctuation（基线 punct-after.json）：corner_quotes=0；分号总数 7299→7299，差 0（punct-check-n1.txt）
- latin-allow.json：删去 virtuous L1135（S4）；新增 nibbana L685（before []，after [samāpatti]）
- 没有 push，没有打包或 zip，没有做审阅 HTML，没有做 N2／S5／S6／B12，没有改图片或 SVG
