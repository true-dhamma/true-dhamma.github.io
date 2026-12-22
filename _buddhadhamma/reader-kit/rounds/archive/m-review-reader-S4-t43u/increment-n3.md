# S4 N3 校对增量（m-review-reader-S4-t43u）

- 用完整 reader 规范（workflow 第〇节、style-guide 全部有效规则、revision-guide 1.7 T40-1～T40-14）。
- 范围锁定为 N2 的 2 条（`applied-n2.json`）及必要句子上下文，含附近脚注。起点 `2735ff6`。没有扩到 N1 的 11 条或应用遍的 254 处，也没有查 S5。
- **本遍 0 处改动。** 书稿文字相对 `2735ff6` 没有变化，`applied-n3.json` 为空数组。

## 统计

| 类别 | 处数 |
|---|---|
| 体例 | 0 |
| 术语 | 0 |
| 二次翻译腔 | 0 |
| 不顺 | 0 |
| **合计** | **0** |

## 对 N2 两条的判断

1. **nibbana L645（内层改〔〕）**：保留。
   - 现文：1.  镇伏灭（vikkhambhana-nirodha）：在初禅中压制五盖。（事实上，所有八定〔samāpatti〕，即四色界禅那和四无色界禅那，都算作镇伏灭，因为在安住于所有这些状态时，不善法，例如五盖，都被暂时平息了。）
   - 体例：外层已是（），内层用〔〕，符合 RT19-9／R3-r2（style-guide 另有一条：括号内再有括注，内层用〔〕）。书中已有同类写法，如 wise L218「（这是在肯定意义上的渴爱〔taṇhā〕）」。〔〕在这里是嵌套括注，不是经文引用里的编辑增补（T40-10），两者不冲突；本遍没有为此去查 S5。
   - 法义：EN "(In fact, all eight concentrative attainments – samāpatti – i.e. the four fine-material and the four immaterial jhānas count as vikkhambhana-nirodha, …)"；TH「สมาบัติทั้ง ๘ คือ รูปฌาน…」。「所有八定」对应 all eight samāpatti。
   - 与 L685 的关系：「八定」是固定名，不带短介绍（T40-1，N1 已定）。通称「等至」首次在 L685，已带「（samāpatti，禅定所证的境地）」。两处不冲突。
   - 句子顺畅，不是英语语序；全书扫描没有 S4 引入的同形嵌套括号（仅余 concentration L173，是更早就有的，不在本遍范围）。
   - 附近脚注 [72]～[77] 与此句用词无关。
2. **virtuous-conduct L1135（开悟阶段→觉悟阶段）**：对齐正确，保留。
   - 现文：…例如：不虚报超常状态，如禅定成就或觉悟阶段[60]，如果自己没有生病，不口头乞食…
   - 对照：EN 两处都是 "stages of enlightenment"（L1135 的 "concentrative attainments or stages of enlightenment, [60]"，L1510 的 "or stages of enlightenment"，脚注 [60] 的 "stages of enlightenment: magga, phala, and Nibbāna"）。
   - 本章 L1510 和脚注 [60] 本来就是「觉悟阶段」，也是全书通行说法。把正文改成脚注的说法，比改脚注更小，符合 T40-12。全书「开悟阶段」仅此一处，改后本章前后一致。
   - 脚注 [60]「禅定成就：三摩地、禅那、解脱和等至；觉悟阶段：道、果和涅槃。」与正文词头一致；括号和拉丁词没动。L1135 一句读来顺畅，不是英语语序。
   - TH 原文：这一句没能在泰文章节里检索到对应段落，本遍法义以 EN 为准。

## 其余锁定范围

通读了这两行及上下文（含脚注 [60]、[103]、[104]、[72]～[77]）：未发现二次翻译腔，也没有不顺。邻句没有顺手改。

## 新行文 / 未决

- 本遍书稿文字零改动，没有新行文。N2 已改的两处（「〔samāpatti〕」「觉悟阶段」）保持 N2 的写法。
- 开放待决：仍为空（`pending-items.md`「无开放待决」），未改。
- 上一遍记录的观察（wise L633/L569「名色遍知」与 L639「名色缘摄受」的 pariggaha 字面差异）不在本遍范围，保持原状，留给 S5／S6 全书核查。

## 校验（第 4 节）

- check-kramdown：warning 0，footnote_definitions 2120。
- frozen_check vs 7b628af + latin-allow：fn 2120/2120，aipali 3300，internal_links 4325，hard_breaks 1540，list_items 2485；唯一违例是已授权的 calm-and-insight list_markers（len 75→75）。
- dom_skeleton vs 2aaa89f：只有 calm-and-insight.md 不同（已授权例外）。
- wenyan_scan applied-n3.json：0 命中（空记录）。
- check_list_patterns：HEAD=35 MIX=6，与基线相同。
- check_punctuation（基线 punct-after.json）：corner_quotes=0；分号 7299→7299，差 0。
- latin-allow.json 未改。
- 没有 push，没有打包，没有做审阅 HTML，没有做 N4、S5、S6、B12，没有改图片或 SVG。
