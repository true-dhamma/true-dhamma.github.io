# S3 应用遍增量记录（m-review-reader-S3-t43u）

- 分支 `m-review-reader-S3-t43u`，从 `138b252` 拉出。登记提交 929ebde（只改 reader-kit）。本文件对应应用遍书稿改动。
- 只在本地提交，未推送。不开 N1、不开 S4、不开 B12，不打最终交付包。
- 词表 `glossary-final.csv` 未改；P-017～P-021 定译不写入书稿（S4）。「梵文」未改（S4）。十六观智列表结构未改（S4）。

## 统计

共 **502** 处。

| 类别 | 处数 |
|---|---|
| 标点 | 352 |
| T40-14分隔符 | 63 |
| 出处引导词 | 62 |
| 句式 | 21 |
| 不顺 | 4 |
| 二次翻译腔 | 0 |
| **合计** | **502** |

细分（便于核对，不另占类别）：T40-4 并列引号去顿号 336；T40-8 出处引导词 62（参照：39→对照：，比较：19→对照：，另参照：2→另对照：，In reference to 的「参照 [」2→参见）；T40-14 等价异名分号改「或」33，和／与改顿号 24，非等价分号改顿号 6；T40-5 定义句式 17；T40-3 列举末尾 12；T40-1／T40-7 7；T40-6 用户原例 4；T40-2 破折号上限 1。

按文件：law-of-kamma 61，awakened-beings 59，path-factors-of-concentration 52，happiness 45，nibbana-supreme-peace 44，wise-reflection 42，introduction-to-the-middle-way 33，path-factors-of-virtuous-conduct 25，path-factors-of-wisdom 24，the-buddhist-teachings-on-desire 24，four-noble-truths 19，dependent-origination 15，three-characteristics 15，calm-and-insight 12，faith-and-confidence 7，virtuous-friendship 7，five-aggregates 4，appendix-citta-vinnana-mano 4，six-sense-spheres 4，the-supernatural-and-the-divine 4，authors-postscript 1，introduction 1。共 22 个书稿 MD；其余 21 个顶层书稿本遍无改。

二次翻译腔 0：本遍未发现因前轮中文润色而新造的别扭句式；所改多为原书稿中仍不合 T40 的标点。不顺 4：均为用户任务 1 原例（awakened-beings L356、L391；the-supernatural-and-the-divine L339、L415），按原例改写。

## 看过不改

- **dependent-origination L475**「这样的染污——即“漏”——有四种：」：用户 t15u 点名保留的双破折号；该自然段只有这一处，未与 T40-2 上限相撞，不改，也不新开待决。
- 学术引用／文献出处括号内分号（如 `（MN 13；AN 9.34）`、`KhA. 182；SnA. I. 277`）：T40-14 明确保留。
- 带语言标签的跨语种对照分号（如 `yañña；梵文：yajña`）：分号保留；其中「梵文」本步不改（S4，T40-13）。
- 书目、英文书名、西人姓名与年份中的逗号；巴利偈颂里的半角分号。
- 「供读者参考：」（dependent-origination L1848）是实义，不是出处引导词。
- 并列引号之间带括注的顿号（5 处）按 T40-4「有括注时照常用顿号」保留。标题 `## “想”、“识”和“慧"`（five-aggregates L117）虽无括注，但标题冻结，已撤回对该标题的改动。
- 短标签式分行列举（如诸弟子卓越品质「某某：神通；」）属 T40-3 特殊情况，末项已用句号的保留。已通顺的合规分号不改为减分号而改碎。
- T40-2 扫描约 52 段：多数是脚注里的巴利夹注破折号，或引用段被只有 `>` 的行连成一段的假阳性。已通顺的不改；本遍只改 wise-reflection 一处同段三处破折号超限。
- 同一自然段不同句子各有一个冒号的，按 T40-7 保留。只改了明确「一句两个冒号」的行道智见清净（L881，只改第二个冒号为逗号，名单与列表标记不动）和真理智词头。
- 长并列后的「，以及」不是「A、B，和 C」那种牛津逗号腔，已通顺，不改。
- P-017～P-021 定译、十六观智 `1.`→`*` 与编号移位、经文〔〕、并列名相加注对称、脚注专项对齐：不在本步。S3 改动牵动的附近脚注已看过，引导词已按 T40-8 改，未见因此失配而需另改正文译名的情况。

## 新开待决

无。开放栏仍为「无开放待决」。T40-14 是否等价异名拿不准的，已按词义判断：近义而非替身（如 saṅkhāra、saṅkhata-dhamma）用顿号，不擅自写成「或」。

## 校验

- 方引号「」= 0。
- frozen_check（基线 7b628af）0 违规。脚注 2120／2120，AIPali 3300，内链 4325，硬换行 1540，列表项 2485。标题改动已撤回。
- check-kramdown：warning_count 0，脚注 2120／2120。
- 22 个改过的书稿 DOM 骨架与 HEAD 相同。
- check_list_patterns：HEAD=35 MIX=6，与改前基线相同，本轮未引入新问题。既有 HEAD／MIX 不借机大改。
- wenyan_scan：新出现的「即」均在 T40-5 规定的「即入流者」类定义句中，按 T40-5、RT35-1、T40-6 判定可用。
- 分号：基线全角 7354、合计 7367；应用遍后全角 7286、合计 7299，delta **-68**（T40-14／T40-3／T40-5 改分号所致，只记录，不作失败门槛）。半角分号 12 处均在巴利偈颂，保留。
- latin-allow.json 未新增（未增删拉丁词形）。

应用遍有新行文，N1 留待下一次，不在本派工连续做。
