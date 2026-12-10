#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""D03 application pass: apply high-confidence consensus edits to six-sense-spheres.md"""
import json, re, copy
from pathlib import Path

REPO = Path('/workspace/bd-thai-all')
PATH = REPO / '_buddhadhamma/six-sense-spheres.md'
ROUND = REPO / '_buddhadhamma/reader-kit/rounds/reader-d/stage-2/d03'
ROUND.mkdir(parents=True, exist_ok=True)

text = PATH.read_text(encoding='utf-8')
original = text
edits = []  # list of dicts for applied.json
n = 0

def apply(old, new, cat, reason, norms='', th_pali='无需对照', en='', cn_reader='', count=1):
    global text, n
    c = text.count(old)
    if c == 0:
        print('MISS:', reason[:80], '|', repr(old[:60]))
        return False
    if c < count:
        print(f'WARN count {c}<{count}:', reason[:60])
    # find line of first occurrence
    idx = text.find(old)
    line = text[:idx].count('\n') + 1
    text = text.replace(old, new, count if count else c)
    n += 1
    edits.append({
        'id': f'D03-{n:03d}',
        'file': 'six-sense-spheres.md',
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

# ========== 1. Spelling / latin ==========
apply(
    '也称 upekkha，',
    '也称 upekkhā，',
    '拼写',
    '专家1/2/3/5：upekkha 漏长音符，应为 upekkhā。',
    norms='latin 拼写纠错；T40-14 同类登记',
    th_pali='upekkhā',
)
apply(
    '对应梵语的 ṡruti',
    '对应梵语的 śruti',
    '拼写',
    '专家1/2/3：ṡruti 误用圆点 ṡ，IAST 应为 śruti。',
    norms='latin 拼写纠错',
    th_pali='śruti',
)
apply(
    'diṭṭhi（梵语：dṛishṭi）',
    '见（diṭṭhi；梵语：dṛṣṭi）',
    '拼写',
    '专家1/2/3：dṛishṭi 非标准；IAST 为 dṛṣṭi。顺带按 R12-6 中文在前（本句讲 diṭṭhi 一词）。',
    norms='latin 拼写；R12-6；T40-13',
    th_pali='diṭṭhi / dṛṣṭi',
)
apply(
    '（takka naya ākāraparivitaka）',
    '（takka naya ākāraparivitakka）',
    '拼写',
    '专家1/2/3：ākāraparivitaka 漏 k，标准为 ākāraparivitakka。',
    norms='latin 拼写纠错',
    th_pali='ākāraparivitakka',
)
apply(
    '[Saṅganī Mūlaṭīkā: 165, 280]',
    '[Saṅgaṇī Mūlaṭīkā: 165, 280]',
    '拼写',
    '专家1：同段 Saṅganī / Saṅgaṇī 不统一，统一为 Saṅgaṇī。',
    norms='latin 拼写统一',
    th_pali='Saṅgaṇī',
)
apply(
    '《胜义宝函》（Paramatthamañjusā）',
    '《胜义宝函》（Paramatthamañjūsā）',
    '拼写',
    '专家3：Paramatthamañjusā 缺长音符 ū。',
    norms='latin 拼写纠错',
    th_pali='Paramatthamañjūsā',
)
apply(
    'MA. I. 217 = SA. 13',
    'MA. I. 217 = SA. II. 13',
    '拼写',
    '专家1：脚注[43]漏册号 II.；附注2.3已写对 SA. II. 13。',
    norms='出处体例',
)

# ========== 2. 巴利圣典协会 ==========
apply(
    '巴利文本协会的《巴利英词典》',
    '巴利圣典协会的《巴利英词典》',
    '词表',
    '专家1/2/3/5：词表定专名“巴利圣典协会”（Pali Text Society），不作“巴利文本协会”。',
    norms='glossary core PTS',
)

# ========== 3. 无记 vs 中性 ==========
apply(
    '行有无数种，可分为善、不善和中性。',
    '行有无数种，可分为善、不善和无记。',
    '词表',
    '专家1/2/3/5：abyākata 词表定“无记”，勿作“中性”。',
    norms='reader-d-s1 abyākata',
    th_pali='abyākata',
)

# ========== 4. phassa 认知 ==========
apply(
    '这个词字面意思是“接触”，但在佛法中特指根、境、识三者的和合。这里的 phassa 可译为“认知”。',
    '这个词字面意思是“接触”，但在佛法中特指根、境、识三者的和合；因此这里的“触”并非单纯的物理碰撞，而是启动感知与觉知的关键作用。',
    '可读',
    '专家0/1/2/3：删英译腔“这里的 phassa 可译为‘认知’”；中文佛学不把 phassa 译作认知。',
    norms='RT32-1；专家共识',
    th_pali='phassa',
    en='cognizable / cognition（英译面向英语读者）',
)

# ========== 5. = taṇhā / = upādāna ==========
apply(
    '渴望摆脱或去除这个所缘（= taṇhā）。人从负面意义上被这个所缘困住、执取它（= upādāna）',
    '渴望摆脱或去除这个所缘（taṇhā）。人从负面意义上被这个所缘困住、执取它（upādāna）',
    '体例',
    '专家0/1/2：去掉西方笔记式等号括注。',
    norms='T40-1；禁止括注内 =',
    th_pali='taṇhā；upādāna',
)

# ========== 6. 触触 ==========
apply(
    '看色、听声、嗅香、尝味、触触，幻想愉悦的念头。',
    '看色、听声、嗅香、尝味、接触触尘，以及回味或幻想愉悦的念头。',
    '可读',
    '专家1/2/3：“触触”连读磕绊；改为接触触尘，并补“以及回味”。',
    norms='专家共识',
)

# ========== 7. H2O + 句外按语（Q-D-022） ==========
apply(
    '所以为了更准确，他们把水定义为氧化氢（H2O），把食盐定义为氯化钠（NaCl）。（请注意，这个比较并不完全符合这里对胜义谛的描述，但它说明，即使在其他知识领域，真理的某些方面也有别于人们日常的理解和定义。）',
    '所以为了更准确，他们把水定义为一氧化二氢（H₂O），把食盐定义为氯化钠（NaCl）。请注意，这个比较并不完全符合这里对胜义谛的描述，但它说明，即使在其他知识领域，真理的某些方面也有别于人们日常的理解和定义。',
    '法义',
    '专家1/2/3：氧化氢→一氧化二氢，H2O→H₂O；专家0 Q-D-022：句外大括号按语移入正文。',
    norms='Q-D-022；RT19-9；科学常识',
)

# ========== 8. 小鸡快跑 → 兔子（Q-D-022） ==========
apply(
    '还有小鸡快跑的故事：它被一颗橡子砸到头，就以为天要塌下来了。',
    '还有兔子听到椰子落地声就惊慌失措、以为世界末日来临的故事。',
    '法义',
    '专家0/1/2/5 Q-D-022：正文依英译改成小鸡快跑，与注[44]泰语兔子故事脱节；按 RT32-1 恢复泰文原意。',
    norms='Q-D-022；RT32-1',
    en='Chicken Little（英译本改写）',
)
apply(
    '译者注：作者在此处使用了这个故事的泰语版本，讲述一只兔子听到椰子掉在地上的声音后惊慌失措，以为世界末日来临。',
    '译者注：正文已按泰文原意写兔子与椰子落地；英译本曾改用西方童话“小鸡快跑”（橡子砸头）。',
    '体例',
    '专家0/1/2：注[44]随正文对齐，说明英译改写。',
    norms='Q-D-022；T40-12 脚注随正文',
)

# ========== 9. suttas（Q-D-022） ==========
apply(
    '无论是经藏（suttas）',
    '无论是经藏（Sutta Piṭaka）',
    '体例',
    '专家0/1/2 Q-D-022：去掉英文复数 suttas；经藏用 Sutta Piṭaka 或径作经藏。',
    norms='Q-D-022；v7 不加英文复数括注',
    th_pali='sutta / Sutta Piṭaka',
)

# ========== 10. 句外括号：参见附注 2.2 ==========
apply(
    '由修行而生起的智慧。（参见附注 2.2“产生智慧的因素”）',
    '由修行而生起的智慧。详见附注 2.2“产生智慧的因素”。',
    '体例',
    '专家0/1 Q-D-022：句外括号参见移入正文。',
    norms='Q-D-022；RT19-9',
)

# ========== 11. 题下整段括号（佛陀之语） ==========
apply(
    '（这里“佛陀之语”指“佛陀等贤者之语”〔buddhādivacana〕，即《巴利三藏》中佛陀、诸上首弟子以及后来的学者和贤哲的教法。为求简洁，用了这个简短的标题。出处标注会说明哪些段落出自佛陀弟子。）',
    '说明：本节标题“佛陀关于六处的开示”对应广义的“佛陀等贤者之语”（buddhādivacana），即《巴利三藏》中佛陀、诸上首弟子以及后来的学者和贤哲的教法；为求简洁而用此标题。出处标注会说明哪些段落出自佛陀弟子。',
    '可读',
    '专家0/1/2/3：题下整段句外括号且首句“佛陀之语”与标题“六处的开示”脱节；移入正文并理顺指代。',
    norms='Q-D-022；RT19-9；专家3 P0-11',
    th_pali='buddhādivacana',
)

# ========== 12. āyatana / dvāra 导论（Q-D-022 核心） ==========
apply(
    '两者都依靠特定的“根门”（dvāra）或“通道”与世界建立联系：',
    '两者都依靠特定的“门”（dvāra，即通道）与世间建立联系：',
    '术语',
    '专家0/2/5 Q-D-022：dvāra 是门，不宜通称根门；经验对象用“世间”。',
    norms='Q-D-022；glossary āyatana/dvāra',
    th_pali='dvāra',
)
apply(
    '1.  六根门（phassa-dvāra）：即触之门。通过眼、耳、鼻、舌、身、意这些根门，觉知、体验世界。通过这些根门认识的对象，称为六所缘（ārammaṇa），即色、声、香、味、触、法。',
    '1.  六根门（phassa-dvāra）：即触之门。通过眼、耳、鼻、舌、身、意这六扇门，觉知并体验世间。通过这些门认识的对象，称为六所缘（ārammaṇa），即色、声、香、味、触、法。',
    '术语',
    '专家2/5：六根门项内“根门/世界”理顺；触之门保留。',
    norms='Q-D-022',
    th_pali='phassa-dvāra',
)
apply(
    '请注意，就日常生活中的主动参与而言，第一个系统中的“根门”（dvāra）在经典中通常称为 āyatana，意为“认知领域”或“认知路径”。所以这里的分析用 āyatana，而不用 dvāra。',
    '请注意，就生命实际运作的过程而言，第一个系统在经典中通常称为“处”（āyatana），意为认知的领域或路径，而不用“门”（dvāra）。所以这里的分析用“处”，而不用“门”。',
    '术语',
    '专家0/2/5 Q-D-022：点明 āyatana＝处、dvāra＝门，去掉裸巴利充当宾语；顺带理顺“主动参与”英译腔。',
    norms='Q-D-022；R12-6；T40-11',
    th_pali='āyatana；dvāra',
)
apply(
    '所以本章只着重于上述第一个系统，即六根门的性质和正常运作。',
    '所以本章只着重于上述第一个系统，即六处的性质和正常运作。',
    '术语',
    '专家2：本章标题是六处；导论收束不应再混称六根门。',
    norms='Q-D-022',
    th_pali='āyatana',
)
apply(
    'āyatana 一词的字面意思是“连接”或“领域”，这里指“认知连接”“认知领域”“觉知之源”或“感知之门”。这样的门有六个：眼、耳、鼻、舌、身、意。',
    '“处”（āyatana）的字面意思是“连接”或“领域”，这里指认知的连接、领域、觉知之源，或感知的门径。这样的处有六个：眼、耳、鼻、舌、身、意。',
    '术语',
    '专家2/5：节首裸 āyatana 补中文主称“处”；“门”改为门径以免与 dvāra 混。',
    norms='Q-D-022；R12-6',
    th_pali='āyatana',
)

# ========== 13. 世界→世间（导论/六处前几段经验语境） ==========
apply(
    '主要在于与世界的日常接触和互动，也就是与世界的关系。',
    '主要在于与世间的日常接触和互动，也就是与世间的关系。',
    '术语',
    '专家2/5：经验语境 loka 用“世间”。',
    norms='专家共识 loka',
    th_pali='loka',
)
apply(
    '与世界相连，与外部环境相连。然而，世界只向人揭示它有限的一部分，取决于人的认知官能或工具，也就是上面说的六根。所以，六根中的每一根都与外部世界中特定的“所缘”配对。',
    '与世间相连，与外境相连。然而，世间只向人展现有限的一部分，这取决于人所具备的认知器官或工具，也就是上面说的六根（亦称“六内处”）。所以，六根中的每一根，都与外部世间中特定的“所缘”一一对应。',
    '术语',
    '专家2/5：世界→世间；六根补“六内处”。',
    norms='专家共识',
    th_pali='loka；āyatana',
)
apply(
    '这些所缘也称为 āyatana，因为它们也是觉知的连接或觉知之源。不过，与刚才说的六内处不同，这些所缘存在于外部世界，所以称为外处。',
    '这些所缘也称为“处”（āyatana），因为它们同样是觉知的连接处或来源。不过，与刚才说的六内处不同，这些所缘存在于外境之中，所以称为外处。',
    '术语',
    '专家2：外处句补中文“处”；外部世界→外境。',
    norms='Q-D-022；R12-6',
    th_pali='āyatana',
)

# ========== 14. 五净色 pasāda ==========
apply(
    '1.  五根（pasāda）：在眼、耳、鼻、舌、身方面作为觉知媒介的净色或敏感性。',
    '1.  五净色（pasāda）：在眼、耳、鼻、舌、身方面作为觉知媒介的净色或敏感性。',
    '词表',
    '专家0/2/5：pasāda 在阿毗达摩色法中为五净色，勿作“五根”。',
    norms='reader-d-s1 pasāda',
    th_pali='pasāda-rūpa',
)

# ========== 15. 十六细色列表（部分） ==========
apply(
    '共十六种，包括凝聚界（āpo-dhātu）；女性特质（itthī-bhāva）；男性特质（purisa-bhāva）；心的物质基础（hadaya-rūpa）；命根（jīvitindriya）；营养物质（āhāra-rūpa，又称营养精髓／ojā）；空间（ākāsa）；身表（kāya-viññatti）；语表（vacī-viññatti）；三种可变性质素（vikāra-rūpa），即轻快（lahutā）、柔软或柔韧（mudutā）、适用（kammaññatā）；四种显著特征的物质特质（lakkhaṇa-rūpa），即生长或扩大（upacaya）、持续（santati）、衰变（jaratā）、坏灭（aniccatā）。',
    '共十六种，包括水界（āpo-dhātu，亦称凝聚界）；女根色（itthindriya）；男根色（purisindriya）；心所依色（hadaya-rūpa）；命根（jīvitindriya）；营养素（āhāra-rūpa，又称营养精髓 ojā）；虚空界（ākāsa-dhātu）；身表（kāya-viññatti）；语表（vacī-viññatti）；三种可变性色（vikāra-rūpa），即轻快性（lahutā）、柔软性（mudutā）、适业性（kammaññatā）；四种相色（lakkhaṇa-rūpa），即积集（upacaya）、相续（santati）、老性（jaratā）、无常性（aniccatā）。',
    '法义',
    '专家1/2/3/5：十六细色与附录三及阿毗达摩定译对齐；营养精髓／ojā 去斜线；upacaya 不作膨胀。',
    norms='reader-d-s1 upacaya；专家共识',
    th_pali='āpo-dhātu；upacaya；ojā',
)

# ========== 16. 附录三对齐 ==========
apply(
    '特别是那些微细的物质形式（sukhuma-rūpa），例如：虚空界（ākāsa-dhātu）、女性、男性、轻盈、柔韧、持续、衰变、膨胀、身体转变等。',
    '特别是那些细色（sukhuma-rūpa），例如：虚空界（ākāsa-dhātu）、女根色、男根色、轻快性、柔软性、相续、老性、积集、身表与语表等。',
    '法义',
    '专家1/2/5：附录三与正文十六细色对齐；膨胀→积集。',
    norms='reader-d-s1 upacaya',
    th_pali='upacaya；sukhuma-rūpa',
)

# ========== 17. muta 所经验 → 所感 ==========
apply(
    '3.  “所经验”（muta）：即气味、味道和触觉，也就是经鼻、舌、身觉知的事物。',
    '3.  “所感”（muta）：即气味、味道和触觉，也就是经鼻、舌、身觉知的事物。',
    '词表',
    '专家1/2/5：muta 与 SN 35.95／注48统一为“所感”（南传常见亦作所觉）。',
    norms='专家共识 muta',
    th_pali='muta',
)
# other 所经验 in same chapter classification context
apply(
    '“所经验”',
    '“所感”',
    '词表',
    '专家1/2/5：同章 muta 统一为所感（余处）。',
    norms='专家共识 muta',
    th_pali='muta',
    count=0,  # all remaining
)

# ========== 18. appamāda 精进安住 → 不放逸住 ==========
apply(
    '比丘们，如何才能精进安住呢？',
    '比丘们，如何才能不放逸而住呢？',
    '词表',
    '专家2/3：appamādavihārī＝不放逸住者，非精进安住者。',
    norms='glossary appamāda',
    th_pali='appamāda',
)
apply(
    '所以此人即称为“精进安住者”。',
    '所以此人即称为“不放逸住者”。',
    '词表',
    '专家2/3：appamādavihārī 定译不放逸住者。',
    norms='glossary appamāda',
    th_pali='appamādavihārī',
)
apply(
    '有乐的人心会变得专注。当心专注时，诸法就会显现。因为诸法显现，所以此人即称为“不放逸住者”。',
    '有乐的人心得定。当心得定时，诸法就会显现。因为诸法显现，所以此人即称为“不放逸住者”。',
    '法义',
    '专家2：悦→喜→轻安→乐→定；“变得专注”丢掉定（samādhi）。',
    norms='R4-09 次第；glossary samādhi',
    th_pali='samādhiyati',
)

# ========== 19. fn14 ākiñcaññāyatana ==========
apply(
    '“当他安住于最上想（ākiñcaññāyatana），即最微细精妙的想时，他会想到：',
    '“当他安住于最上想（saññagga），即最微细精妙的想时，他会想到：',
    '法义',
    '专家2/3/5：DN 9 原文是 saññagga（想的顶点），误标为 ākiñcaññāyatana（无所有处）。',
    norms='核对 DN 9；latin 替换登记',
    th_pali='saññagga（DN 9）；非 ākiñcaññāyatana',
)

# ========== 20. fn41 ==========
apply(
    '教义和戒律（dhamma-vinaya）、根本教义（pāvacana）、至高修行（brahmacariya）和导师的教导（satthu-sāsana）',
    '法与律（dhamma-vinaya）、圣教（pāvacana）、梵行（brahmacariya）和导师的教诫（satthu-sāsana）',
    '词表',
    '专家2/3/5：dhamma-vinaya＝法与律；禁“教义”；brahmacariya＝梵行。',
    norms='RT19-3；glossary brahmacariya；core dhammavinaya',
    th_pali='dhamma-vinaya；brahmacariya',
)

# ========== 21. 智慧词列 ==========
apply(
    'pariññā（“彻底知”）、ñāṇa（“清晰知”“直接知”）、vijjā（“真知”）、aññā（“究竟智”）、abhiññā（“证智”）、buddhi（“智力”）、bodhi（“觉悟”）和 sambodhi（“完全觉悟”）。',
    '遍知（pariññā）、智（ñāṇa）、明（vijjā）、究竟智（aññā）、证智（abhiññā）、觉慧（buddhi）、菩提（bodhi）和正等觉（sambodhi）。',
    '词表',
    '专家2/5：中文在前；vijjā＝明（不作真知）；buddhi 不作智力。',
    norms='glossary vijjā；R12-6',
    th_pali='vijjā；buddhi',
)

# ========== 22. padaparama ==========
apply(
    '尚未达到“可引导者”阶段的“唯语至上者”（padaparama）则不包括在内。',
    '尚未达到“可引导者”阶段、今生止于文句的“止于文句者”（padaparama）则不包括在内。',
    '词表',
    '专家2/5：padaparama 词表定“止于文句者”，不作唯语至上者。',
    norms='reader-d-s1 padaparama',
    th_pali='padaparama',
)

# ========== 23. 图 alt ==========
apply(
    '身行、语行、意行即身思、语思、意思，分别经由身门、语门、意门表达，成为身业、语业、意业',
    '身行、语行、意行即身思、语思、意之思，分别经由身门、语门、意门表达，成为身业、语业、意业',
    '可读',
    '专家2：alt 中“意思”易读成 meaning；改为意之思（mano-sañcetanā）。SVG 本体入配图勘误队列。',
    norms='专家2 sp2-ch02-001',
    th_pali='mano-sañcetanā',
)
apply(
    '依次生起受、想、思量（vitakka）、戏论与戏论想',
    '依次生起受、想、寻（vitakka）、戏论与戏论想',
    '词表',
    '专家2：vitakka＝寻，不作思量（思量属 saṅkappa）。SVG 本体入配图勘误队列。',
    norms='glossary vitakka；专家2 sp2-ch02-002',
    th_pali='vitakka',
)

# ========== 24. 善法想 / 注24 对齐 ==========
apply(
    '又称有助于如实了知的想（vijjābhāgiya-saññā），或其他类似的名称。',
    '又称有助于明的想（vijjābhāgiya-saññā），或其他类似的名称。',
    '词表',
    '专家2/5：与脚注[24]“有助于明的想”对齐。',
    norms='专家共识 vijjābhāgiya-saññā',
    th_pali='vijjābhāgiya-saññā',
)
apply(
    '善想（kusala-saññā），或无颠倒想（aviparīta-saññā）',
    '善法想（kusala-saññā），或无颠倒想（aviparīta-saññā）',
    '词表',
    '专家2/5：脚注[24]“善想”与正文“善法想”对齐。',
    norms='T40-12',
    th_pali='kusala-saññā',
)

# ========== 25. DN 33 六角括号 ==========
apply(
    '六外处：色（可见物）、声（可闻物）、香（可嗅物）、味（可尝物）、触（可触物）、法（可知物）',
    '六外处：色〔可见物〕、声〔可闻物〕、香〔可嗅物〕、味〔可尝物〕、触〔可触物〕、法〔可知物〕',
    '体例',
    '专家1/2：经文引文中非原文增补用六角括号〔〕（T40-10）。',
    norms='T40-10',
)

# ========== 26. 行蕴括注位置 ==========
apply(
    '已经讨论过行蕴是决定心的品质和属性的因素（saṅkhāra）。',
    '已经讨论过，行蕴（saṅkhāra）决定着心的品质与属性。',
    '体例',
    '专家1/2：括注挂在“因素”后悬空；移至行蕴。',
    norms='R12-6',
    th_pali='saṅkhāra',
)

# ========== 27. 三业门缺“门”字引导 ==========
apply(
    '2.  三业门（kamma-dvāra）：身（kāya-dvāra）、语（vacī-dvāra）和意（mano-dvāra）。通过这些门对世界做出行为和回应，从而产生身业（kāya-kamma）、语业（vacī-kamma）和意业（mano-kamma）。',
    '2.  三业门（kamma-dvāra）：即造作之门，包括身门（kāya-dvāra）、语门（vacī-dvāra）和意门（mano-dvāra）。通过这些门对世间做出行为和回应，从而产生身业（kāya-kamma）、语业（vacī-kamma）和意业（mano-kamma）。',
    '可读',
    '专家1/2：补“即造作之门”与“门”字；世界→世间。',
    norms='专家共识',
    th_pali='kamma-dvāra',
)

# ========== 28. 不适受 ==========
apply(
    '如果与所缘接触带来苦受或不适受（dukkha-vedanā）',
    '如果与所缘接触带来苦受（dukkha-vedanā）',
    '术语',
    '专家2：前文已定 dukkha-vedanā＝苦受，删自造“不适受”。',
    norms='专家2',
    th_pali='dukkha-vedanā',
)

# ========== 29. 身行和语行 ==========
# find the line
apply(
    '最后，人采取种种身行和语行，以达到渴望的目标，获得乐受。',
    '最后，人采取种种身体和言语上的行动，以达到渴望的目标，获得乐受。',
    '术语',
    '专家2/5：此处非缘起“身行／语行”术语，指普通行动。',
    norms='专家共识',
)

# ========== 30. 教义的纲要 ==========
apply(
    '即使只听到教义的纲要，也能获得洞察。',
    '即使只听到教法的纲要，也能获得洞察。',
    '词表',
    '专家2：禁“教义”（RT19-3）。',
    norms='RT19-3',
)

# ========== 31. 阿毗达摩书名号 in 附录一 if any ==========
# check 经藏阿毗达摩
apply(
    '还是阿毗达摩（Abhidhamma）',
    '还是论藏（Abhidhamma）',
    '体例',
    '专家1/2：与经藏对举时用论藏；Abhidhamma 保留括注。',
    norms='G6；专家共识',
)

# ========== 32. 五种受分号 - sample if present ==========
# Look for semicolon abuse in five feelings - may be multi-line; skip if complex

# ========== 33. SN 35.95 重复 nibbāna - keep first only in a pair? ==========
# The lines have 涅槃（nibbāna）多次 in verse - experts want to delete redundant ones in SN 35.95 continuous. Partial: leave verses, note in disposition.

# ========== 34. 根（āyatana） in 触段 ==========
apply(
    '根（āyatana）、所缘（ārammaṇa）、识（viññāṇa）三个因素都具备时，觉知便会生起。',
    '根处（āyatana）、所缘（ārammaṇa）、识（viññāṇa）三个因素都具备时，觉知便会生起。',
    '术语',
    '专家2/5：此处 āyatana 是内处，作“根处”以免与 indriya 根混。',
    norms='Q-D-022',
    th_pali='āyatana',
)

# Save
assert text != original
PATH.write_text(text, encoding='utf-8')
(ROUND / 'applied.json').write_text(json.dumps(edits, ensure_ascii=False, indent=2), encoding='utf-8')
(ROUND / 'applied-batch1.json').write_text(json.dumps(edits, ensure_ascii=False, indent=2), encoding='utf-8')
print('TOTAL EDITS', len(edits))
print('file changed bytes', len(text) - len(original))
