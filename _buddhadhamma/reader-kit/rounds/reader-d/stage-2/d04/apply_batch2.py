# -*- coding: utf-8 -*-
import json
from pathlib import Path
REPO = Path('/workspace/bd-thai-all')
PATH = REPO / '_buddhadhamma/three-characteristics.md'
ROUND = REPO / '_buddhadhamma/reader-kit/rounds/reader-d/stage-2/d04'
text = PATH.read_text(encoding='utf-8')
edits = json.loads((ROUND / 'applied.json').read_text(encoding='utf-8'))
n = len(edits)

def apply(old, new, cat, reason, norms='', th_pali='无需对照', en='', cn_reader='', count=1):
    global text, n
    c = text.count(old)
    if c == 0:
        print('MISS:', reason[:90])
        print('  ', repr(old[:100]))
        return False
    idx = text.find(old)
    line = text[:idx].count(chr(10)) + 1
    text = text.replace(old, new, count if count else c)
    n += 1
    edits.append({'id': f'D04-{n:03d}', 'file': 'three-characteristics.md', 'lines': [line], 'line': line,
                 'old': old, 'new': new, 'cat': cat, 'reason': reason, 'th_pali': th_pali, 'en': en,
                 'norms': norms, 'cn_reader': cn_reader})
    print(f'OK {n:03d} L{line} [{cat}] {reason[:70]}')
    return True

apply(
 '此处应作 nirāmisatara-sukha：sāmisa-sukha（= kāma-sukha；欲乐）、nirāmisa-sukha（禅那之乐）和 nirāmisatara-sukha（解脱之乐）。未觉悟者可能会执着于禅那之乐；真正的安稳因此要到 nirāmisatara-sukha 才能获得。',
 '此处应作超非物质之乐（nirāmisatara-sukha）：物质之乐（sāmisa-sukha，即欲乐 kāma-sukha）、非物质之乐（nirāmisa-sukha，禅那之乐）和超非物质之乐（nirāmisatara-sukha，解脱之乐）。未觉悟者可能会执着于禅那之乐；真正的安稳因此要到超非物质之乐才能获得。',
 '词表', '专家0/2：词表定超非物质之乐；去掉括注内=与分号，中文先行。', norms='glossary nirāmisatara-sukha；R12-6')

apply(
 '其实这个巴利语惯用语的意思是不能持久存在，是一切有为法的特相，如上文所述。',
 '其实这个巴利语惯用语的意思是不能持久存在，是一切有为法的共同特征，如上文所述。',
 '法义', '专家2：注33误称特相；附注3.1已辨共相≠特相。', norms='附注3.1；T40-12')

apply(
 '} bhaya 有“危险”“可怖”之义。',
 '}“危患”（bhaya）有“危险”“可怖”之义。',
 '体例', '专家2：裸露 bhaya 改中文先行。', norms='R12-6')

apply(
 '就必须审视 saṅkhāra 和 dhamma 这两个词。',
 '就必须审视“行”（saṅkhāra）和“法”（dhamma）这两个词。',
 '体例', '专家2：裸巴利改中文先行。', norms='R12-6')

apply(
 '这种规律本来如此（此处称 dhātu），自然安住、确定不移（dhammaṭṭhiti），称为自然法则（dhamma-niyāma）。',
 '这种规律本来如此，此处称为界（dhātu），自然安住、确定不移（dhammaṭṭhiti），称为自然法则（dhamma-niyāma）。',
 '体例', '专家2：括号内说明+裸巴利；改中文先行。', norms='R12-6')

apply(
 '就会发现前两个法印——无常（aniccatā）和苦（dukkhatā）——的范围比最后一个法印无我（anattatā）窄。',
 '就会发现前两个法印（无常 aniccatā 与苦 dukkhatā）的范围比最后一个法印无我（anattatā）窄。',
 '体例', '专家0/1/2：双破折号夹注改括号。', norms='T40-2')

apply(
 '：saṅkhata-dhamma 和 asaṅkhata-dhamma，或者 saṅkhāra 和 nibbāna。',
 '：有为法（saṅkhata-dhamma）和无为法（asaṅkhata-dhamma），或者行（saṅkhāra）与涅槃（nibbāna）。',
 '体例', '专家2：裸巴利中文先行。', norms='R12-6')

apply(
 '不带执取地享受最精妙的喜乐。',
 '不带执取地享受最精妙的安乐。',
 '词表', '专家2：R4 喜乐只用于 pīti-sukha；此处为最高寂静安乐。', norms='R4')

apply(
 '（另一种解释是：乐受本身就是苦在一定程度或比例上的变化。）',
 '（另一种解释是：乐受本身就是苦在一定程度上的变化。）',
 '可读', '专家1：删数学腔“或比例”。', norms='去翻译腔')

apply(
 '它减少自私，防止人以个人利益作为行动的基础。相反，不受我执的限制，便能看到自己的行为更广泛的利益。',
 '它减少自私，防止人出于一己私利而行事。相反，不受我执的限制，便能看到自己的行为能带来更广泛的利益。',
 '可读', '专家1：去翻译腔并补动词。', norms='中文读者')

apply(
 '拥有四万名妆容美丽的宫女。',
 '拥有四万名端严庄饰的宫女。',
 '可读', '专家1：妆容美丽偏网文；改端严庄饰。', norms='语感')

apply(
 '那八万四千座城市，其中拘舍婆提是首府，都是我的；那八万四千座宫殿，其中法殿为首，都是我的……那八万四千辆装饰有黄金饰品、黄金幡旗、铺有黄金罗网的马车，其中毗阇延多为首，都是我的……',
 '以拘舍婆提为首府的那八万四千座城市，全都属于我；以法殿为首的那八万四千座宫殿，全都属于我……以毗阇延多为首、装饰有黄金饰品、黄金幡旗、铺有黄金罗网的那八万四千辆马车，全都属于我……',
 '可读', '专家1/2：英文定语从句硬译改中文语序。', norms='去翻译腔')

# 密集相 double dash in same paragraph - soften one
apply(
 '无我法印就会被密集相（ghana）所遮蔽——密集相，即把事物看成一块、一团或一个混合的整体。一切有为法都由各种元素和合而成，元素一旦分开，那个有特定名称的整体就不复存在了。人们通常不了解这一事实，因为被密集想（ghana-saññā）遮蔽了——密集想，即把某种事物认作、称作一个整体。',
 '无我法印就会被密集相（ghana）所遮蔽：密集相即把事物看成一块、一团或一个混合的整体。一切有为法都由各种元素和合而成，元素一旦分开，那个有特定名称的整体就不复存在了。人们通常不了解这一事实，因为被密集想（ghana-saññā）遮蔽了：密集想即把某种事物认作、称作一个整体。',
 '体例', '专家1：同段两处破折号超限；改冒号顺接。', norms='T40-2')

# SN 22.59 summary - sync if still divergent
apply(
 '“对无常、具逼迫性且本质会变化的事物，是否适合这样认为：‘这是我的，我就是这个，这是我的自我’？”',
 '“对无常、苦、会变异的事物，是否适合这样认为：‘这是我的，我就是这个，这是我的自我’？”',
 '词表', '专家2/3：总结节 SN 22.59 与导论对齐（苦／会变异）。', norms='同经复引')

# footnote 5 first person - partial rewrite
apply(
 '请注意，当我在这里使用“有压力”和“处于被逼迫的状态”时，我指的是万物所固有的压力和张力。',
 '请注意，英文译者说明，他在英文版中使用“pressure（有压力）”和“subject to pressure（处于被逼迫的状态）”时，指的是万物所固有的压力和张力。',
 '体例', '专家0/2：RT32-1 英译者第一人称还原为说明口吻。', norms='RT32-1；Q-D-016')

# attā / nirattā bare
apply(
 '上述《经集》引文中的“attā”可以有两种定义',
 '上述《经集》引文中的“我”（attā）可以有两种定义',
 '体例', '专家2：中文先行。', norms='R12-6')

apply(
 '提到了“attā”和“nirattā”这对词，并解释说阿罗汉既无“attā”也无“nirattā”。“nirattā”也可以有两种定义',
 '提到了“我”（attā）和“非我”（nirattā）这对词，并解释说阿罗汉既无“我”也无“非我”。“非我”（nirattā）也可以有两种定义',
 '体例', '专家2：中文先行。', norms='R12-6')

# 苦圣谛句外括号 - one clear case
apply(
 '是苦集（dukkha-samudaya）——也就是渴爱（taṇhā）——所生的结果。',
 '是苦集（dukkha-samudaya），也就是渴爱（taṇhā）所生的结果。',
 '体例', '专家1：双破折号夹注改逗号顺接。', norms='T40-2')

PATH.write_text(text, encoding='utf-8')
(ROUND / 'applied-batch1.json').write_text(json.dumps(edits, ensure_ascii=False, indent=2), encoding='utf-8')
(ROUND / 'applied.json').write_text(json.dumps(edits, ensure_ascii=False, indent=2), encoding='utf-8')
print('TOTAL', len(edits))
