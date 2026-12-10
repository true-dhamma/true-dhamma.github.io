# -*- coding: utf-8 -*-
"""D04 application pass: three-characteristics.md"""
import json, re
from pathlib import Path

REPO = Path('/workspace/bd-thai-all')
PATH = REPO / '_buddhadhamma/three-characteristics.md'
ROUND = REPO / '_buddhadhamma/reader-kit/rounds/reader-d/stage-2/d04'
ROUND.mkdir(parents=True, exist_ok=True)

text = PATH.read_text(encoding='utf-8')
original = text
edits = []
n = 0

def apply(old, new, cat, reason, norms='', th_pali='无需对照', en='', cn_reader='', count=1):
    global text, n
    c = text.count(old)
    if c == 0:
        print('MISS:', reason[:90], '|', repr(old[:70]))
        return False
    if count and c < count:
        print(f'WARN count {c}<{count}:', reason[:60])
    idx = text.find(old)
    line = text[:idx].count('\n') + 1
    text = text.replace(old, new, count if count else c)
    n += 1
    edits.append({
        'id': f'D04-{n:03d}',
        'file': 'three-characteristics.md',
        'lines': [line],
        'line': line,
        'old': old,
        'new': new,
        'cat': cat,
        'reason': reason,
        'th_pali': th_pali,
        'en': en,
        'norms': norms,
        'cn_reader': cn_reader,
    })
    print(f'OK {n:03d} L{line} [{cat}] {reason[:70]}')
    return True

# ========== P0 / high consensus ==========

# 1. Tathāgatas → tathāgata (latin ③)
apply(
    '无论如来（Tathāgatas）',
    '无论如来（tathāgata）',
    '拼写',
    '专家0/1/2/3：去掉英文复数 -s，巴利改小写 tathāgata。',
    norms='latin 四类③；RT19-8',
    th_pali='ตถาคต',
    en='Tathāgatas（英译复数）',
)

# 2. 制定 → 安立 (AN 3.137 only — not secular 制定规章 / 制定学处)
apply(
    '便宣说、教导、阐明、制定、揭示和分析它：一切有为法都是无常的，一切有为法都是苦，一切法都是无我。”',
    '便宣说、教导、阐明、安立、揭示和分析它：一切有为法都是无常的，一切有为法都是苦，一切法都是无我。”',
    '法义',
    '专家0/1/2：AN 3.137 如来是发现并安立自然法则，非“制定”真理；与上文“并非造物主”一致。',
    norms='RB01-1 泰文优先例外',
    th_pali='วางเป็นแบบ ตั้งเป็นหลัก',
    en='formulates',
)

# 3. 顿号→逗号
apply(
    '把自己认同为五蕴中的一个或多个、而这种认同又站不住脚时',
    '把自己认同为五蕴中的一个或多个，而这种认同又站不住脚时',
    '标点',
    '专家1：顿号不可用于分句连词“而”之前。',
    norms='GB/T 15834',
)

# 4. ātman/attā → ātman 或 attā (T40-14)
apply(
    '与 ātman/attā 相同',
    '与 ātman 或 attā 相同',
    '体例',
    '专家0：T40-14 括号内／行文纯拉丁并列不用斜杠，两等价异名用“或”。',
    norms='T40-14；style-guide #17 已废',
)
apply(
    '灵魂、我或精神（ātman/attā）',
    '灵魂、我或精神（ātman 或 attā）',
    '体例',
    '专家0/1：同上，ātman/attā 改“或”。',
    norms='T40-14',
)

# 5. 疾病之失
apply(
    '因亲属之失、财物之失、疾病之失、戒行之失以及正见之失而遭受的苦。',
    '因亲属之失、财物之失、疾病之苦、戒行之失以及正见之失而遭受的苦。',
    '法义',
    '专家0/1/2/5：rogabyasana＝因疾病招致的衰损，非“失去疾病”。改“疾病之苦”保留五项排比。',
    norms='专家共识',
    th_pali='ความสูญเสียด้วยโรค',
    en='loss through sickness',
)

# 6. 白皙光泽
apply(
    '皮肤起皱，失去白皙光泽',
    '皮肤起皱，容色枯槁、失去光泽',
    '法义',
    '专家1：dubbaṇṇakaraṇa＝容色枯槁，非以“白皙”为标准。',
    norms='泰文优先',
    th_pali='ผิวพรรณไม่งดงามผ่องใส',
    en='loss of complexion / fairness',
)

# 7. attupakkama 长短音统一
apply(
    '自作之苦（attupakkamamūlaka-dukkha）',
    '自作之苦（attūpakkamamūlaka-dukkha）',
    '拼写',
    '专家1：与后文 attūpakkama- 统一长音 ū。',
    norms='latin 四类③',
    th_pali='attūpakkama',
)
apply(
    '他人所加之苦（parupakkamamūlaka-dukkha）',
    '他人所加之苦（parūpakkamamūlaka-dukkha）',
    '拼写',
    '专家1：与后文 parūpakkama- 统一长音 ū。',
    norms='latin 四类③',
    th_pali='parūpakkama',
)

# 8. ：即 → ：（十二种苦等）
for old, new, why in [
    ('忧愁（domanassa）：即苦恼，会导致', '忧愁（domanassa）：苦恼，会导致', 'T40-5 冒号后不硬插“即”'),
    ('绝望（upāyāsa）：即沮丧，例如', '绝望（upāyāsa）：沮丧，例如', 'T40-5'),
    ('五取蕴（upādānakkhandhā）：即成为被执取对象的五蕴。', '五取蕴（upādānakkhandhā）：成为被执取对象的五蕴。', 'T40-5'),
]:
    apply(old, new, '体例', f'专家0：{why}', norms='阶段一 R12-6/T40-5')

# more ：即 if present
apply(
    '间接义之苦（pariyāya-dukkha）：即上述除苦受',
    '间接义之苦（pariyāya-dukkha）：上述除苦受',
    '体例',
    '专家0：T40-5 冒号后不硬插“即”。',
    norms='T40-5',
)

# 9. 凡夫→一般人 (Ordinary people)
apply(
    '凡夫只要审视有为法，就能认识到这一点。',
    '一般人只要审视有为法，就能认识到这一点。',
    '词表',
    '专家0/1/2：EN Ordinary people；concepts-05 普通人／一般人不译“凡夫”；且与后文“凡夫极难看清无我相”矛盾。',
    norms='concepts-05 B012',
    en='Ordinary people can recognize this',
)

# 10. asmimāna 「我慢」→「我是」之慢
apply(
    '能去除“我慢”（asmi-māna），并于此生此世证得涅槃。',
    '能去除“我是”之慢（asmi-māna），并于此生此世证得涅槃。',
    '词表',
    '专家0/2/5；D-B：asmimāna 主目「“我是”之慢」。',
    norms='reader-d-s1 D-B',
    th_pali='asmi-māna',
)
apply(
    '以去除‘我慢’（asmimāna）。弥醯（Meghiya），觉察无常的人，无我想便得以确立；觉察〔一切事物〕无我的人，便能根除‘我慢’，并〔证得〕涅槃。”',
    '以去除“我是”之慢（asmimāna）。弥醯（Meghiya），觉察无常的人，无我想便得以确立；觉察〔一切事物〕无我的人，便能根除“我是”之慢，并〔证得〕涅槃。”',
    '词表',
    '专家0/2/5；D-B：asmimāna≠一般我慢（māna）。',
    norms='reader-d-s1 D-B',
)

# 11. SN 22.59 公式统一 + 这是我的我
apply(
    '这是我的，这就是我，这是我的自我',
    '这是我的，我就是这个，这是我的自我',
    '词表',
    '专家1/2/3/5：全章统一 etaṁ mama 公式，与第四章／第五章一致。',
    norms='同经复引一致',
    count=0,  # all
)
apply(
    '这是我的，我就是这个，这是我的我',
    '这是我的，我就是这个，这是我的自我',
    '词表',
    '专家1/2/3/5：eso me attā 不作“我的我”。',
    norms='同经复引一致',
)

# Also "我是这个" variants already OK; "这就是我" may remain in some places after first replace - check
# "我就是这个" from "我是这个" - leave if already good

# 12. 不一定总是 → 并非必然是 (Nibbāna)
apply(
    '虽然无常是苦，苦是无我，但反过来并非总是如此，即凡是无我的，不一定都是无常和苦的。一切有为法（saṅkhāra）都是无常的、受逼迫的、无我的，然而一切法（dhamma），无论是有为法还是无为法（visaṅkhāra），虽然无我，却不一定总是无常和苦的。有一种法是恒常而离苦的。无为法（涅槃），虽然无我，却超越了无常和苦。',
    '虽然无常是苦，苦是无我，但反过来并非总是如此：并非一切无我之法都必定无常、是苦。一切有为法（saṅkhāra）都是无常的、受逼迫的、无我的；然而一切法（dhamma），无论是有为法还是无为法（visaṅkhāra），虽同是无我，却并不因此就是无常和苦。有一种法是恒常而离苦的。无为法（涅槃）虽是无我，却超越无常与苦。',
    '法义',
    '专家0/2：中文“不一定总是”易读成“有时也是无常和苦”；EN need not invariably；涅槃绝非无常与苦。',
    norms='RB01-1 泰／巴优先',
    en='although nonself, need not invariably be impermanent and dukkha',
)

# 13. avitthatā → avitathatā
apply(
    '（avitthatā）',
    '（avitathatā）',
    '拼写',
    '专家0/2：英版误印 avitthatā；标准／第四章均为 avitathatā。',
    norms='latin 四类④ 拼写',
    th_pali='avitathatā',
    en='avitthatā（英版误印）',
)

# 14. 不朽之境 → 不死之境
apply(
    '目标是那不朽之境。',
    '目标是那不死之境。',
    '词表',
    '专家0/2：amata／amatapada＝不死／不死之境；同章 Dhp 已作不死。',
    norms='glossary amata reader-d-s1',
    en='imperishable state',
)
# fn103 if mentions 不朽
apply(
    '不朽之境',
    '不死之境',
    '词表',
    '专家0/2：脚注随正文，amata＝不死之境。',
    norms='glossary amata；T40-12',
    count=0,
)

# 15. 悉心成就 → 以不放逸来成就
apply(
    '你们应该悉心成就它。考虑到他人的福祉，你们应该悉心成就它。考虑到自身和他人双方的福祉，你们应该悉心成就它。',
    '你们应该以不放逸来成就它。考虑到他人的福祉，你们应该以不放逸来成就它。考虑到自身和他人双方的福祉，你们应该以不放逸来成就它。',
    '法义',
    '专家0/2/3/5：同章复引 SN 12.22 丢掉 appamādena；与前文“以不放逸来成就它”对齐。',
    norms='同经复引；T40-12',
    th_pali='appamādena',
)

# 16. 受戒导师、指导师 → 戒师、依止师
apply(
    '担任受戒导师、指导师，作阿毗达摩论议与问答论议',
    '担任戒师、依止师，作阿毗达摩论议与问答论议',
    '词表',
    '专家0/2：upajjhāya／ācariya 律藏专称＝戒师／依止师，非世俗“受戒导师、指导师”。',
    norms='律藏专称',
    en='preceptors … mentors',
)

# 17. 各位尊者 → 诸位贤友 (āvuso)
apply(
    '对比丘们说：“各位尊者，来吧，让我们在非法显扬',
    '对比丘们说：“诸位贤友，来吧，让我们在非法显扬',
    '法义',
    '专家0/2：CV 11 大迦叶用 āvuso；同章 DN 33 已正确作诸位贤友。',
    norms='呼语一致',
    th_pali='āvuso',
)

# 18. 脚注45 离欲 → 离贪
apply(
    'virāga：“（体验）离欲”。',
    'virāga：“（体验）离贪”。',
    '词表',
    '专家0/2/3/5：t25u virāga＝离贪不作离欲；正文已改，脚注对齐。',
    norms='t25u；T40-12',
    th_pali='วิราคะ',
)

# 19. MN 14 更平静的喜与乐
apply(
    '只要我尚未获得远离欲、远离不善法、或比那更平静的喜与乐，我就无法宣称自己是不会再追求欲乐的人。',
    '只要我尚未获得远离欲、远离不善法的喜与乐，或比那更寂静的境界，我就无法宣称自己是不会再追求欲乐的人。',
    '法义',
    '专家0/2：tato santataraṁ 修饰的是比初禅喜乐更寂静的境界，非“更平静的喜与乐”。',
    norms='RB01-1',
    en='rapture and happiness … or to something more peaceful than that',
)

# 20. 乐味（益处）→ 乐味〔益处〕
apply(
    '欲乐的乐味（益处）是什么呢？',
    '欲乐的乐味〔益处〕是什么呢？',
    '体例',
    '专家1/2：巴利无“益处”，属理解增补，改六角括号。',
    norms='经文增补用〔〕',
)

# 21. 汉斯·昆
apply(
    '当汉斯·昆（Hans Küng，参见 Does God Exist? An Answer for Today，Edward Quinn 译，London: Collins, 1980, pp. 594-602）尝试比较神与涅槃，也承认二者有别，因为涅槃与创世无关。',
    '汉斯·昆（Hans Küng，参见《Does God Exist? An Answer for Today》，Edward Quinn 译，London: Collins, 1980, pp. 594-602）在尝试比较神与涅槃时，也承认二者有别，因为涅槃与创世无关。',
    '可读',
    '专家1：“当……”缺“时”且缺主语；英文书名加书名号。',
    norms='句法；书名号',
)

# 22. 注94 nirāmisatara-sukha
apply(
    '此处应作 nirāmisatara-sukha：sāmisa-sukha（= kāma-sukha；欲乐）、nirāmisa-sukha（禅那之乐）和 nirāmisatara-sukha（解脱之乐）。未觉悟者可能会执着于禅那之乐；真正的安稳因此要到 nirāmisatara-sukha 才确立。',
    '此处应作超非物质之乐（nirāmisatara-sukha）：物质之乐（sāmisa-sukha，即欲乐 kāma-sukha）、非物质之乐（nirāmisa-sukha，禅那之乐）和超非物质之乐（nirāmisatara-sukha，解脱之乐）。未觉悟者可能会执着于禅那之乐；真正的安稳因此要到超非物质之乐才确立。',
    '词表',
    '专家0/2：词表定 nirāmisatara-sukha＝超非物质之乐；顺带去掉括注内 = 与分号。',
    norms='glossary nirāmisatara-sukha；R12-6',
)

# 23. 见→见解 (standalone diṭṭhi)
apply(
    '生起六种见中的一种。他把这些见解执为',
    '生起六种见解中的一种。他把这些见解执为',
    '词表',
    '专家1：单用 diṭṭhi 作“见解”，与上文“六种见解”一致。',
    norms='见→见解',
)
apply(
    '着重指人的“见”（diṭṭhi）',
    '着重指人的“见解”（diṭṭhi）',
    '词表',
    '专家1：单用 diṭṭhi→见解。',
    norms='见→见解',
)
apply(
    '不同于执持某种见（diṭṭhi）。这里的 diṭṭhi',
    '不同于执持某种见解（diṭṭhi）。这里的 diṭṭhi',
    '词表',
    '专家1：单用 diṭṭhi→见解。',
    norms='见→见解',
)
apply(
    '关于“见”（diṭṭhi）',
    '关于“见解”（diṭṭhi）',
    '词表',
    '专家1：单用 diṭṭhi→见解。',
    norms='见→见解',
)

# 24. MN 2 指示→言说 统一
apply(
    '正是我的这个自我在此时此处指示、感受和体验善恶业的果报。',
    '正是我的这个自我在此时此处言说、感受和体验善恶业的果报。',
    '词表',
    '专家0/1/3/5：同章 MN 2 两处统一为“言说”（后处已改顺）。',
    norms='同经复引',
)

# 25. 五苦连文 → 愁、悲、苦、忧、恼 (B10 compound)
apply(
    '忧愁、悲伤、痛苦、忧恼和绝望',
    '愁、悲、苦、忧、恼',
    '词表',
    '专家0/2/5：soka-parideva-dukkha-domanassa-upāyāsa 复合公式按 B10 作愁、悲、苦、忧、恼。',
    norms='B10',
    count=0,
)

# Keep expanded list form in 十二种苦 individual items - those are separate definitions
# The line with 悲伤、哀叹、痛苦、忧愁和绝望（soka-parideva...） should also use B10 or keep expanded with correct mapping
apply(
    '以及悲伤、哀叹、痛苦、忧愁和绝望（soka-parideva-dukkha-domanassa-upāyāsa）',
    '以及愁、悲、苦、忧、恼（soka-parideva-dukkha-domanassa-upāyāsa）',
    '词表',
    '专家0/2/5：复合公式与 B10 对齐。',
    norms='B10',
)

# 26. 缺主语：有责任
apply(
    '从这些短暂的快乐中得到愉悦时，有责任保持正念和正知。',
    '从这些短暂的快乐中得到愉悦时，人有责任保持正念和正知。',
    '可读',
    '专家1/2：缺主语；EN one has the duty。',
    norms='句法',
    en='one has the duty',
)

# 27. 苦导论 其次补谓语
apply(
    '其次，“因为它是一切苦的所依”',
    '其次，说事物是苦，是“因为它是一切苦的所依”',
    '可读',
    '专家1：与“第一，说事物是苦，是……”对仗，补谓语。',
    norms='句法对称',
)

# 28. 食物将毫无吸引力
apply(
    '食物将毫无吸引力',
    '食不知味',
    '可读',
    '专家1/2：英译腔 food will not appeal；改成语感自然的“食不知味”。',
    norms='去翻译腔',
    en='food will not appeal to me',
)

# 29. DN 17 定语从句 + 离染
# Find DN17 passages
apply(
    '对它们离染',
    '对它们离贪',
    '词表',
    '专家2：virāga＝离贪；与正文 SN 22.12–14 一致。',
    norms='t25u virāga',
    count=0,
)

# 30. 更遑论
apply(
    '更遑论',
    '更不用说',
    '可读',
    '专家2/3：R12-1 不必要文言。',
    norms='R12-1',
    count=0,
)

# 31. 最精妙的喜乐 → 最精妙的安乐 (if pīti-sukha misuse)
# search later

# 32. 句外括号 — merge a few clear ones
apply(
    '正因为没有这样的“我”横加支配，事物才能按其自然状态而存在。（若另有一个“我”居中干预，事物就不可能如现在这样存在。）',
    '正因为没有这样的“我”横加支配，事物才能按其自然状态而存在。若另有一个“我”居中干预，事物就不可能如现在这样存在。',
    '体例',
    '专家0/1：句外整句括号移入正文。',
    norms='RT19-9；T40-2',
)

# 33. 双破折号 无为法——涅槃——
apply(
    '因此，无为法——涅槃——不具有前两种特征。',
    '因此，无为法（涅槃）不具有前两种特征。',
    '体例',
    '专家0/1/2：仅解释名词的双破折号改括号。',
    norms='T40-2',
)

# 34. R4-16 交叉引用
apply(
    '这个问题将在第六章“涅槃”中详细讨论。',
    '这个问题将在第六章“涅槃：至上寂静”中详细讨论。',
    '体例',
    '专家0：R4-16 章名用全称；YAML／页内短题为“涅槃”，参见用全称副题。',
    norms='R4-16',
)
apply(
    '参见下一章“缘起”',
    '参见第四章“缘起”',
    '体例',
    '专家0/5：R4-16 不用“下一章”；写明章号与章名。',
    norms='R4-16',
)

# 35. 注33 特相→特征
# find exact
# 36. 派系→派别
apply(
    '宗教派系',
    '宗教派别',
    '词表',
    '专家2：style-guide #29 作派别／宗派，不作派系。',
    norms='style-guide #29',
    count=0,
)

# 37. 感官之乐 → 欲乐 (if isolated)
# 38. Bhikkhunī in parens
apply(
    '金刚比丘尼（Vajirā Bhikkhunī）',
    '金刚比丘尼（Vajirā）',
    '体例',
    '专家2：中文已含比丘尼，括注不重复 Bhikkhunī。',
    norms='v7',
    count=0,
)
apply(
    '尸罗比丘尼（Selā Bhikkhunī）',
    '尸罗比丘尼（Selā）',
    '体例',
    '专家2：同上。',
    norms='v7',
    count=0,
)

# 39. 固定) 真实 → 〔固定〕
apply(
    '“我以无我认识自我”的（固定）真实且确立的见解',
    '“我以无我认识自我”的〔固定〕真实且确立的见解',
    '体例',
    '专家1：巴利无“固定”，增补改〔〕。',
    norms='经文增补〔〕',
    count=0,
)

# Save
assert text != original
PATH.write_text(text, encoding='utf-8')
(ROUND / 'applied-batch1.json').write_text(json.dumps(edits, ensure_ascii=False, indent=2), encoding='utf-8')
(ROUND / 'applied.json').write_text(json.dumps(edits, ensure_ascii=False, indent=2), encoding='utf-8')
print('TOTAL', len(edits), 'unique old->new applied')
print('file changed bytes', len(original), '->', len(text))
