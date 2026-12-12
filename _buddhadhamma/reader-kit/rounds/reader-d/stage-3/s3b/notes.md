# 阶段三 S3B：Q-D-080 按 T40-10（2026-12-12 版）改全书经文括号

依据：revision-guide 1.7 T40-10（User 2026-12-12 17:42 同意草案）。范围只是经文：blockquote 经文引文，以及正文、脚注里用引号直接引用的经文片段。附注框、作者行文、图、出处行、词汇表不在范围。

## 扫描

- 全书 blockquote 879 行带括号，按「附注框／经文」分开。经文里的纯中文（）48 行、嵌套（…〔Latin〕…）5 行、〔〕内带巴利 24 行；附注框 65 行不动。
- 另扫正文、脚注里引号内的经文片段，16 处，多数是作者释义或词语解说，不动。
- 调研期候选清单 `bracket-candidates.tsv` 的 C 类 20 行，除下面已改的，其余都在附注框或作者行文里；E 类（〔〕后接结构标点）按第 4 条本来就对。

## 改了 12 处（S3B-A-001～012）

| 位置 | 改法 | 依据 |
|---|---|---|
| appendix-citta-vinnana-mano L22 | 它思维（所缘）→ 它思维所缘 | 巴利 ārammaṇaṁ cintetīti 原有「所缘」，去括号 |
| dependent-origination L1479 | 他寻求／亲近／渴望聆听（老师）×3 → 〔老师〕 | 巴利 upasaṅkamati 等无宾语 |
| dependent-origination L1855 | （chaṭṭhāyatana，即意〔mano〕）→（chaṭṭhāyatana）〔即意〕（mano） | 「即意」是补语；拆嵌套，巴利跟在〔〕外 |
| dependent-origination L1895、L1924 | （善根〔kusala-mūla(ā)〕缘行〔saṅkhāra〕。）→（善根缘行。） | 外层（）是作者「此环节不一定存在」的标记（正文有说明），保留；巴利与上一节同词重复，删去；登记 latin-allow |
| wise-reflection L1186 | （佛陀的遗言）→〔佛陀的遗言〕 | 作者补的说明 |
| wise-reflection L1570、L1572 | 为减损（烦恼）→ 为减损〔烦恼〕 | 巴利 sallekha 无「烦恼」 |
| path-factors-of-concentration L240 | 生贪（因为他已离贪），→ 若因离贪而不对……生贪， | 巴利 na rajjati vītarāgattā 原有，去括号并入句中（AIPali 中译亦作「因为离弃了贪欲」） |
| calm-and-insight L223 | 〔于净居天（Suddhāvāsā）〕→〔于净居天〕（Suddhāvāsā） | 第 6 条：〔〕内只放中文 |
| awakened-beings L2035（脚注引义注） | 五根门之身（bhāvita-〔pañcadvāra〕-kāya）→〔五根门之〕身（bhāvita-kāya） | EN body (of the five doorways) 是英译补语；拆嵌套；登记 latin-allow |
| path-factors-of-concentration L1095 | “在（法与律）之外”→“在〔法与律〕之外” | EN ’outside’ (of the Dhammavinaya) |

latin-allow 新增 3 条（dependent-origination 1895、1924，awakened-beings 2035，round reader-d-s3b-Agent Duet）。

## 判为保留（）的

- 同一词的释义：须陀洹（入流果）、斯陀含（一来者）、举罪羯磨（暂停其僧团资格）、因其行动（工作、职业、行为）、春祭（至高吉祥之日）、无所滞留（无物引起心理焦虑）、现法利益（看得见的利益）、众生（人）、有（存在）、集（起因）／灭（止息）、心怀恶欲（贪求利养名闻）等。
- awakened-beings L278：（）在巴利原文里。
- calm-and-insight L218「（或依想受灭而得）」：脚注 50 说明是版本异文（泰国版无、缅甸版有），括号是异读标记，不是补语，保留。
- 出处行（节选）（尊者阿难的开示）、示意图、作者列举、泰文对照，不属经文。

## 待决

- P-060：13 个说话人标签带巴利人名，如「〔火种（Aggivessana）：〕」，与第 5、6 条冲突。推荐 A：标签算例外，书稿不动；已在 T40-10 第 5、6 条写明例外与「P-060 暂行」，reader-workflow S5 细则同步加注。

## 检查

frozen_check violations []；check-kramdown warning_count 0；test_frozen_check 19/19。
