# S5 应用遍（t43u 授权，t46u 范围：全书）增量记录

分支 `m-review-reader-S5-t43u`，从 S4 交付终点 `3d70efc`（分支 `m-review-reader-S4-t43u`）拉出。任务 3／T40-10：经文引用里的编辑增补加六角括号〔〕。只做应用遍；没有做 N 校，没有开 S6、B12，没有打 zip，没有做审阅 HTML，没有推送，没有改图片或 SVG。

## 1. 范围与扫描数量

- 范围是**全书**，43 个书稿 MD（顶层 `_buddhadhamma/*.md`），不是「B00 至今」。
- 以 `3d70efc` 为基线扫描：blockquote 共 **747** 段（其中有 AIPali 出处的 478 段，共 6922 行）；正文与脚注里的「“……”」引文片段 **1233** 处。
- 逐处看过的候选：blockquote 内纯中文括注 137 处（含出处引导行之外的全部）、中巴混写括注 39 处（只看夹带中文说明的）、破折号「——」170 处（128 处在引文内）、「即／也就是／亦即／换言之」类引导语 100 处、说话人标签行 626 行（先按「X：」行首筛，再认人名）、正文引文里的中文括注 31 处。
- **改动 191 处，分布在 18 个书稿文件、162 行**；涉及 blockquote 78 段，另有 2 处非 blockquote 段落（自恣套语所在的正文段、MN 51 引文所在的脚注）；其余扫描过的引文段落保持原样。
  - `awakened-beings.md`：51 处
  - `calm-and-insight.md`：4 处
  - `dependent-origination.md`：1 处
  - `faith-and-confidence.md`：21 处
  - `four-noble-truths.md`：1 处
  - `happiness.md`：8 处
  - `introduction-to-the-middle-way.md`：2 处
  - `law-of-kamma.md`：4 处
  - `nibbana-supreme-peace.md`：9 处
  - `path-factors-of-concentration.md`：19 处
  - `path-factors-of-virtuous-conduct.md`：3 处
  - `path-factors-of-wisdom.md`：4 处
  - `six-sense-spheres.md`：4 处
  - `the-buddhist-teachings-on-desire.md`：14 处
  - `the-supernatural-and-the-divine.md`：4 处
  - `three-characteristics.md`：14 处
  - `virtuous-friendship.md`：6 处
  - `wise-reflection.md`：22 处

## 2. 改动分类（191 处）

| 类别 | 数量 | 说明 |
|---|---|---|
| 括注改〔〕 | 96 | 括注内容是译者所加，巴利原文没有：交叉引用「参见附注…」、省略补全「（受等等）」「（耳、鼻、舌、身、意亦然。）」、补入的指代／对象「（它们中的任何一个）」「（邪恶）」「（初禅）」、身份说明「婆罗门（阿罗汉）」「（阿罗汉果）」「（即须陀洹）」、整句说明。含正文引文 3 处（自恣套语 2 处、脚注 MN 51 引文 1 处）。 |
| 说话人标签 | 94 | 行首「佛陀：」「阿难：」「尊者那罗陀（Nārada）：」等，巴利原文没有这种独立标签，整体加〔〕，冒号放进括号内：`〔佛陀：〕`。含 2 处「佛陀回答说：」（AN 7.54、AN 5.193，巴利答话处没有 bhagavā avoca／etadavoca）。 |
| 插入语加〔〕 | 1 | 用户示例「梵行（brahmacariya），也就是佛陀的教法，长久住世」。 |
| 术语／体例／句式 | 0 | 没有。 |
| 不顺 | 0 | 没有。只动括号形式，不动其他句子。 |
| 二次翻译腔 | 0 | 没有。 |

代表性改动（before → after）：

1. `awakened-beings.md` L676：「你这样一位婆罗门（阿罗汉），若是不尊重布萨日……」→「你这样一位婆罗门〔阿罗汉〕，若是不尊重布萨日……」
2. `awakened-beings.md` L697：「为使殊胜梵行（brahmacariya），也就是佛陀的教法，长久住世……」→「为使殊胜梵行（brahmacariya）〔也就是佛陀的教法〕，长久住世……」（其前的引导逗号随插入语并入〔〕，后面的逗号保留。）
3. `awakened-beings.md` L858：「佛陀回答说：“随着见的止息……”」→「〔佛陀回答说：〕“随着见的止息……”」（AN 7.54：问话处有 so bhikkhu bhagavantaṃ etadavoca，答话处没有。）
4. `awakened-beings.md` L1304：「佛陀：“在此，火种，任何一种色蕴（受蕴、想蕴、行蕴、识蕴）……所有色（受等等）……”」→「〔佛陀：〕“在此，火种，任何一种色蕴〔受蕴、想蕴、行蕴、识蕴〕……所有色〔受等等〕……”」
5. `awakened-beings.md` L1313：「尊者那罗陀（Nārada）：贤友殊胜……」→「〔尊者那罗陀（Nārada）：〕贤友殊胜……」（巴利人名标注不动，整个提示加〔〕。）
6. `awakened-beings.md` L1326：「……我没有将（它们中的任何一个）视为“我就是这个”。」→「……我没有将〔它们中的任何一个〕视为“我就是这个”。」
7. `awakened-beings.md` L1349：「……这七识住和这二处（参见附注 7.3“九有情居”），……」→「……这七识住和这二处〔参见附注 7.3“九有情居”〕，……」
8. `faith-and-confidence.md` L273：「这位尊者是否无惧（邪恶）而戒除邪恶……」→「这位尊者是否无惧〔邪恶〕而戒除邪恶……」
9. `path-factors-of-concentration.md` L367：「内身随观身（即自己的身体）」→「内身随观身〔即自己的身体〕」
10. `law-of-kamma.md` L1130（自恣套语，Vin Mv 4）：「如果您们看到、听到或怀疑（我犯了任何错误或有任何有害行为），……我认识到（这些错误）后」→「……怀疑〔我犯了任何错误或有任何有害行为〕，……认识到〔这些错误〕后」
11. `the-buddhist-teachings-on-desire.md` L910：「阿难：为了舍离欲（chanda）。（参见附注 10.11“舍离欲”）」→「〔阿难：〕为了舍离欲（chanda）。〔参见附注 10.11“舍离欲”〕」
12. `the-supernatural-and-the-divine.md` L54：「佛陀：善星（Sunakkhatta），你认为如何……」→「〔佛陀：〕善星（Sunakkhatta），你认为如何……」

完整的逐条记录在 `applied.json`（191 条，一处一条，含 `old`／`new`／`reason`）。

## 3. 判断依据与 VRI 记录（上网例外，t40u）

只为核查经文引用访问了 VRI 巴利原文：`https://www.tipitaka.org/romn/cscd/<文件名>.xml`（UTF-16 的 XML）。下载到 `/workspace/s5-work/vri/`（不在仓库内），共 425 个文件，范围：DN（s0101m–s0103m）、MN（s0201m–s0203m）、SN（s0301m–s0305m）、AN（s0401m；s0402m1–3；s0403m1–3；s0404m1–4）、Khp／Dhp／Ud／Iti／Snp／Vv／Pv／Thag／Thig（s05xx）、律藏部分文件（vin01m、vin02m1–3）。没有取到：AN 的 s0404m5 及以后分册、律藏 vin03m 起的分册（命名未探到）；这些没取到的地方，只按已核到的体例类推，不上网另找。

做了三类核对：

1. **语料级统计（全部 425 个文件）**：VRI 巴利正文的括注只有两种——异读标记（`(sī. syā. …)` 类，9685 处）和编辑记号（`(?)`、`(sabbattha)`、`( )`、`(bahūsu)`、`(itipi)`、`(iti bhagavā)` 等，1462 处）。没有任何一处是「中文式的补足说明」。所以经文引文里**纯中文的括注内容在巴利里没有对应，是译者所加**。同一批文件里，没有一段是「人名＋冒号」式的说话人标签（0／49450 段）。巴利叙述用 etadavoca、avoca、āha、abhāsi 加主语，与中文独立标签「佛陀：」不是同一种东西（notation-06）。
2. **关键词核对（每条记下文件与段落）**：
   - AN 7.54 Abyākata Sutta（`s0403m3.mul5.xml`，第 1 个小标题之后）：问话 `so bhikkhu bhagavantaṃ etadavoca – …`，答话 `‘‘Diṭṭhinirodhā kho, bhikkhu, …` 直接起，无叙述 → 「佛陀回答说：」加〔〕；问话处「一位比丘问道：」与巴利叙述同构，**保留**。
   - SN 12.17 Acelakassapa（`s0302m.mul0.xml`）：`‘Mā hevaṃ, kassapā’ti bhagavā avoca` → 「佛陀说：」有主语和动词，**保留**。SN 12.12 Moḷiyaphagguna（同一文件）：`‘No kallo pañho’ti bhagavā avoca` → 「世尊回答：」**保留**。
   - DN 11 Kevaddha（`s0101m.mul10.xml`）：`Evaṃ vutte, bhagavā kevaṭṭaṃ gahapatiputtaṃ etadavoca –` → the-supernatural L122「佛陀回答说：」**保留**。
   - AN 5.193 Saṅgārava（`s0403m1.mul19.xml`）：答话段 `‘‘Yasmiṃ, brāhmaṇa, samaye kāmarāgapariyuṭṭhitena …` 直接起 → 〔佛陀回答说：〕。
   - SN 55.37 Mahānāma（`s0305m.mul10.xml`）：`‘‘Kittāvatā nu kho, bhante, upāsako hotī’’ti? ‘‘Yato kho, mahānāma, buddhaṃ saraṇaṃ gato hoti …` 连续问答，无说话人提示 → 10 个「摩诃那摩：」「佛陀：」标签加〔〕。
   - Vin Mv 4 自恣套语（`vin02m2.mul3.xml`）：`saṅghaṃ, āvuso, pavāremi diṭṭhena vā sutena vā parisaṅkāya vā; vadantu maṃ āyasmanto anukampaṃ upādāya …`，没有「我犯了任何错误」「这些错误」→ 两处括注加〔〕。
   - MN 51 Kandaraka（`s0402m2.mul6.xml`）：`diṭṭheva dhamme nicchāto nibbuto sītibhūto …` 没有主语「心解脱者」 → 脚注引文里的「（心解脱者）」加〔〕。
   - DN 24 Pāṭhika（`s0103m.mul0.xml`）：`‘Na hi pana me, bhante, bhagavā uttarimanussadhammā …’` 直接起，无标签 → 善星／佛陀标签加〔〕。
   - SN 5.2 Somā（`s0301m.mul4.xml`）：Māra 一方 `gāthāya ajjhabhāsi`，Somā 一方 `‘‘māro ayaṃ pāpimā’’ iti viditvā māraṃ pāpimantaṃ gāthāhi paccabhāsi` → nibbana-supreme-peace L731「苏摩长老尼则回答」与巴利叙述同构，**保留**。
   - Snp 60 Dhotaka（`s0505m.mul4.xml`）：第一轮偈有 `(iccāyasmā dhotako)`、`(dhotakāti bhagavā)` 这类巴利括注式提示；书中引的是第二轮 1069–1070 偈，无提示 → 标签加〔〕。这一点说明 VRI 个别偈颂里确有括注式提示，已逐处看过被引段落。
   - AN 9.36 Jhāna Sutta（`s0404m2.mul3.xml`）：巴利列了 saññāvedayitanirodha，所以 calm-and-insight L218 的「（或依想受灭而得）」是经文原有内容的译法，**保留**，不改〔〕。
3. **按出处标题自动匹配（`vri-evidence.json`）**：161 个被改动的段落里，117 个按出处标题在 VRI 文件中取到同名经，统计该经正文的非异读括注数（0 个的 77 段；其余是 `(?)`、`(sabbattha)`、`(bahūsu)`、偈颂提示等编辑记号，与被改动的中文括注内容无关）。取首个命中，可能落在同名的另一部经上，只作参考，不当逐条证明；其余 44 段（律藏、义注、多部合引、标题含多个出处等）未自动匹配，靠第 2 项的关键词核对和第 1 项的语料统计。

## 4. 判断规则（本轮采用，写入 `reader-workflow.md` 第二节 5c）

**加〔〕**（巴利原文没有的编辑增补）：(a) 整句或成句的说明；(b) 对本书附注的交叉引用「参见附注……」；(c) 省略补全「（受等等）」「耳朵等」「亦然／亦同／亦复如是」；(d) 补入的指代、对象、限定语「（它们中的任何一个）」「尊者阿难」「初禅」「邪恶」「某些」「心的」「即自己的身体」；(e) 把称谓等同于另一类别「婆罗门（阿罗汉）」「（阿罗汉果）」「（即须陀洹）」；(f) 以「即／也就是」引出的说明。

**保留（）**：(g) 同一巴利词的释义对应，如「须陀洹（入流者）」「色（可见物）」「集（起因）」「灭（止息）」「行蕴（造作）」「乐味（益处）」；(h) 枚举编号「（一）（二）」；(i) 巴利原名标注与中巴混写「（pali；中文）」；(j) 经文原有括注的译法（Nd II 14 的括号段、AN 9.36 末项）；(k) 并列的另一种译法（Dhp 98 下方的旧译整行）；(l) 作者对术语的译名说明和作者自己的例句（正文里的「“修习”或“（圆满）修习”」「被（他人）缠缚」等）；(m) 非巴利引文（阿育王敕令）、义注或论典里的释义性括注，以及词汇表、示意图、附注框。

**说话人标签**：行首独立的「人名：」一律整体加〔〕，冒号在括号内；巴利人名标注留在括号里。「X说／问道／回答说：」这类叙述句，按巴利是否有同样的「主语＋动词」逐处查：有则保留，没有则加〔〕。已有〔X：〕的标签（20 处）不动。

**破折号「——」**：引文里的破折号多对应巴利的 seyyathidaṃ、yadidaṃ 或并列从句，不是编辑增补，没有一律改〔〕；只有用户示例那种「也就是……」插入语才改。

## 5. 保留不动的候选（附理由）

- 纯中文括注 137 处里**改 92 处，保留 45 处**：释义对应 31（六外处「色（可见物）」「声（可闻物）」等 6，须陀洹（入流者）／斯陀含（一来者）／须陀洹（入流果）3，缘起列表「（心）」「（厌恶、敌意）」「（意图、倾向）」3，「（起因）」「（止息）」「（造作）」「（益处）」「（法）」「（人）」「（存在）」「（贪求利养名闻）」「（烦恼）」「（工作、职业、行为）」「（至高吉祥之日）」「（‘参照点’、‘支柱’）」「（容易观察）」等）；并列译法 5（波斯匿王问「（或可见的善）」「（或超越眼前可见的善）」2，「（可见的）」「（微妙的）」2，Dhp 98 下方的旧译整行 1）；枚举编号 2（「（一）」「（二）」）；经文原有括注的译法 2（Nd II 14 的括号段、AN 9.36 末项）；词汇表／作者定义 2（citta 一词的定义「（所缘）」、arūpa「（色）」）；非巴利引文 1（阿育王敕令「（自己的）」）；P- 候选 2（见第 6 节：P-024、P-025）。
- 中巴混写 39 处：**改 1 处**（faith-and-confidence L110 的「参见附注」），其余 38 处是「（pali；中文）」「（pali = 中文）」「（vitakka、vicāra；“初始和持续的注意力”）」类释义对应，保留；其中 3 处是出处引导的交叉引用，在词汇表式的列表里，保留。
- 说话人行：已有〔X：〕的 20 处不动；叙述句式保留 5 处（awakened L856「一位比丘问道：」，dependent-origination L1035「佛陀说：」、L1125「世尊回答」，the-supernatural L122「佛陀回答说：」，nibbana-supreme-peace L731「苏摩长老尼则回答」——后者 SN 5.2 巴利有 `paccabhāsi` 叙述）。
- 正文引文 31 处中文括注：改 3 处；其余 28 处是作者的译名说明或作者例句，保留（见规则 l）。

## 6. 新开放待决（P-022～P-025，已写入 `pending-items.md`，未改书稿）

- **P-022** three-characteristics L716：「“谁在接触（谁在认知）？谁在感受？谁在渴爱？谁在执取？”」。
- **P-023** calm-and-insight L1219（脚注 53）：义注引文「若他安住于初禅（或依次的每个禅那）」。
- **P-024** nibbana-supreme-peace L402：「心中将无所滞留（无物引起心理焦虑）」。
- **P-025** nibbana-supreme-peace L98：「内心下劣（未培育）」。

每条的当前文本、A／B 全文、推荐和理由见 `pending-items.md`。

## 7. 套件改动

- `tools/frozen_check.py`：`speaker`（〔X：〕标签）一项原来要求计数不变；S5 起改为「基线已有的标签不得减少或改动，允许新增」，并在输出里加 `speaker_labels_added`。这是执行 T40-10 所需的操作细则，没有改写用户已定条文。
- `reader-workflow.md`：第二节加 5c（S5 操作细则）。
- `pending-items.md`：登记 P-022～P-025。
- `PROJECT-PLAN.md`：加 S5 状态（应用遍已做；S6、B12 未开）。

## 8. 校验（`rounds/m-review-reader-S5-t43u/`）

- `check-kramdown.txt`：0 警告，脚注 2120／2120。
- `frozen_check.txt`：无强制违规（脚注、AIPali 3300、内部链接 4325、硬换行 1540、列表项 2485、拉丁词逐行均不变）；`speaker_labels_added` 记录新增标签。
- `dom-skeleton.txt`：18 个改动文件，标签骨架与基线无差异。
- `wenyan.txt`：新增文言候选 0。
- `list-patterns.txt`：HEAD=35、MIX=6，与 S4 相同，没有新增。
- `punct-check.txt`：「」= 0；分号 7299 → 7299，无增减。
- 另做了逐行比较：162 个改动行去掉〔〕（）：，后与基线完全相同，即只动了括号形式和标签冒号位置（以及 L697 一处逗号并入）。
- `semicolon-baseline.json`：本轮分号基线（取自 `3d70efc`）。
