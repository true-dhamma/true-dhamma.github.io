#!/usr/bin/env python3
"""t19u application + new-norm retrospective. Logs every replacement."""
from __future__ import annotations
import json, re, sys
from pathlib import Path

ROOT = Path("/workspace/true-dhamma/_buddhadhamma")
LOGP = Path("/workspace/reader-work/m-review-reader-fix-t19u/applied-pass1.json")

# Each item: file, old, new, type, item_id, note
# old must occur exactly once in that file unless allow_multi is set.

REPLACEMENTS = []

def R(file, old, new, typ, item, note="", allow_multi=False):
    REPLACEMENTS.append({
        "file": file, "old": old, "new": new, "type": typ,
        "item": item, "note": note, "allow_multi": allow_multi,
    })

# ---------- P-003 (user wording; dashes adapted to parens per new dash rule) ----------
R("dependent-origination.md",
"英语中 me、mine（或 I、mine）这两个词，通常分别译为“我”与“我的”（我所），还不足以清楚区分表中渴爱、我慢、见解三类执着；还须补出“我是”或“我就是这个”，才能表达我慢这一类。不过，“我慢”这一类的英文译法有时不够精确，读来也不自然。面对这些灵活的用语，一种处理方式是只用“我”与“我所”，但须说明其中“我”可兼指见解（diṭṭhi）与我慢（māna）。指对固定身份的执着时，它属于见解；指个人地位、与他人的比较、自我评价或傲慢时，它属于我慢。“我的”（mine，即“我所”）则表达渴爱这一类的执着。",
"“我”和“我所”（即“我的”）通常不足以清楚区分图中渴爱、我慢、见解这三类执着。因此，须将笼统的“我”进一步明晰：“我是”或“我就是这个”，是我慢的表达。“这是我的自我”（即对固定身份的执着）是见解的表达。至于“我所”，则是渴爱的表达。其中，“我慢”一词在中文语境中往往只让人想到傲慢和攀比，其实它的内涵更广。它不仅包含各种形式的比较，例如“我比他高”“我比他低”或“我与他相等”，甚至连生起“我是”或“我不是”的自我感，也包含在内。",
"行文", "P-003",
"采用用户提供的正文；将原稿中的破折号改为括注；将两项并列定义之间的分号改为句号。作为之缺陷的括注不属于本段（见 law-of-kamma L832），不写入此处。")

# ---------- B04 物理法则 分号 ----------
R("law-of-kamma.md",
"亦称物理法则；能量法则；物理现象法则；物理无机秩序；物理定律。",
"亦称物理法则、能量法则、物理现象法则、物理无机秩序、物理定律。",
"标点", "B04-分号",
"短别称并列，内层无顿号，按列举规则用顿号。")

# ---------- B05-1 尼乾陀 不用破折号 ----------
R("law-of-kamma.md",
"第一个教义（宿作因论）是由尼乾陀派（Nigaṇṭhā）所持，该派即耆那教徒，此经文证实了这一点：",
"第一个教义（宿作因论）由尼乾陀派（nigaṇṭhā，即耆那教徒）所持，此经文证实了这一点：",
"行文", "B05-1",
"不用双破折号；将派别说明并入括注。Nigaṇṭhā 按正文拉丁小写规范改为 nigaṇṭhā。")

# ---------- B05-2 或者说 ----------
R("law-of-kamma.md",
"根据果报的地点（pākaṭṭhāna），亦即存在领域（bhava），分类：",
"根据果报的地点（pākaṭṭhāna），或者说存在领域（bhava）分类：",
"行文", "B05-2", "采用用户建议。")

# ---------- B05-3 kamma 括注前移，保留泰/英原有的工作、职业、行为说明，不用破折号 ----------
R("law-of-kamma.md",
"一个人并非因出生而成为婆罗门。因其行动而成为婆罗门；因其行动而成为非婆罗门。因为人们因其行动（kamma）——工作、职业、行为——而成为农夫；人们因其行动而成为工匠、商人、仆人、盗贼、士兵、祭司，以及统治者。真正有智慧的人，缘起的见者，善于了知业及其果报的人，如实地看待业。业使得世间运转；业使得这一代人流转。",
"一个人并非因出生而成为婆罗门。因其行动（kamma）而成为婆罗门；因其行动而成为非婆罗门。因为人们因其行动（工作、职业、行为）而成为农夫，人们因其行动而成为工匠、商人、仆人、盗贼、士兵、祭司，以及统治者。真正有智慧的人，缘起的见者，善于了知业及其果报的人，如实地看待业。业使得世间运转，业使得众生流转。",
"行文", "B05-3+4",
"kamma 括注前移；TH/EN 均有（工作、职业、行为／lifestyle）说明，不以破折号而用括注保留。农夫后分号改为逗号。这一代人（EN this generation of beings；泰 หมู่ประชา；巴利 pajā）改为众生。")

# 同行另一处引文
R("law-of-kamma.md",
"行动让世间运转；行动让这一代的众生轮回不止。",
"行动让世间运转，行动让众生轮回不止。",
"用词", "B05-4", "同一pajā/หมู่ประชา，去掉“这一代的”翻译腔。")

# ---------- B05-5 回退 ----------
R("law-of-kamma.md",
"第三，监督和管理行为，使其符合这些准则或系统。",
"第三，对行为加以监督和管理，使其符合这些准则或系统。",
"行文", "B05-5", "按用户要求回退，避免“监督和管理行为”的歧义。")

# ---------- B05-6 过去佛 + 舍利弗 vocative ----------
R("law-of-kamma.md",
"舍利弗（Sāriputta），拘留孙（Kakusandha）、拘那含牟尼（Konāgamana）和迦叶（Kassapa）等世尊，皆精勤详尽地向弟子传授正法，他们有许多散文、散文诗……以及问答式的论述。他们为弟子制定了学处，并制定了波罗提木叉。当这些佛陀、这些世尊以及他们觉悟的弟子们般涅槃后，后代弟子们，无论其姓名、家族和宗族如何，都出家并长期保存了教法。这就像各种散落在木板上的鲜花，被一根线牢牢地系在一起，不会被一阵风吹散。这是因为它们被线牢牢地系在一起……正是因为这个原因，拘留孙、拘那含牟尼和迦叶等世尊的教法得以长久住世。",
"舍利弗（Sāriputta），过去的拘留孙佛（Kakusandha）、拘那含牟尼佛（Konāgamana）和迦叶佛（Kassapa），皆精勤详尽地向弟子传授正法，他们有许多散文、散文诗……以及问答式的论述。他们为弟子制定了学处，并制定了波罗提木叉。当这些佛陀、这些世尊以及他们觉悟的弟子们般涅槃后，后代弟子们，无论其姓名、家族和宗族如何，都出家并长期保存了教法。这就像各种散落在木板上的鲜花，被一根线牢牢地系在一起，不会被一阵风吹散。这是因为它们被线牢牢地系在一起……正是因为这个原因，拘留孙佛、拘那含牟尼佛和迦叶佛等世尊的教法得以长久住世。",
"用词", "B05-6",
"过去佛名加“佛”；加“过去的”以免舍利弗（呼格）被读成佛。后文三佛亦补“佛”。")

R("three-characteristics.md",
"正是由于这个原因，拘留孙、拘那含牟尼和迦叶诸世尊的教法得以长久住世。",
"正是由于这个原因，拘留孙佛、拘那含牟尼佛和迦叶佛诸世尊的教法得以长久住世。",
"用词", "B05-6-retro", "回溯：同段后文补“佛”。前文 L1775 已有“拘留孙佛”等。")

# ---------- B05-7 阿毗达摩段落 ----------
R("law-of-kamma.md",
"    在现世，即在此生中结果的业；无论善恶，在第一个速行心（javana-citta）生起时所造的业。（在一个认知系列——javana-vīthi——中共有七个这样的心刹那；第一个 javana-citta 中的思，也称为第一个“速行思”——javana-cetanā）。这种业只在此生中结果。如果在此生中没有机会结果，它就会成为 ahosi-kamma，即不再结果（见下文）。它在此生中结果的原因在于它构成了思的第一个刹那，并且不受其他形式的业的影响；它表现为最初的意志活动，发挥着独特的影响。尽管有其影响，但它不会在此生之外结果，因为它没有习惯性重复，因此其效果微小或可忽略不计。这比作一个猎人看到一头鹿，拿起箭，立即射击。如果他击中目标，鹿当场倒下，但如果他失手，鹿就逃走了。",
"    在现世，即在此生中结果的业：无论善恶，在第一个速行心（javana-citta）生起时所造的业。（一个速行心路过程〔javana-vīthi〕中共有七个这样的心识刹那。第一个速行心中的思，也称为第一个“速行思”〔javana-cetanā〕。）这种业只在此生中结果。如果在此生中没有机会结果，它就会成为无效业（ahosi-kamma），即不再结果（见下文）。它在此生中结果的原因在于，它构成了思的第一个刹那，并且不受其他形式的业的影响。它表现为最初的思造作，发挥着独特的影响。尽管有其影响，但它不会在此生之外结果，因为它没有重复习行，因此其效果微小或可忽略不计。这比作一个猎人看到一头鹿，拿起箭，立即射击。如果他击中目标，鹿当场倒下，但如果他失手，鹿就逃走了。",
"用词", "B05-7", "阿毗达摩译名 + 去掉英文分号和破折号。")

R("law-of-kamma.md",
"    在来世，即在下一个存在状态中结果的业；无论善恶，在最后一个“速行心”（javana-citta）生起时所造的业，即在一个认知系列中第七个心刹那；这最后一个 javana-citta 中的思，也称为第七个“速行思”。这种业只在来世中结果。如果它在来世没有机会结果，它就会成为 ahosi-kamma。它在来世结果的原因在于它包含了思的最后一个刹那。它使意欲之事得以成就，并继承了先前思刹那的习惯性重复。然而，与此同时，它的力量是有限的，因为它是认知系列（javana-vīthi）结束的心刹那。",
"    在来世，即在下一个存在状态中结果的业：无论善恶，在最后一个速行心（javana-citta）生起时所造的业，也就是一个速行心路过程中的第七个心识刹那。这最后一个速行心中的思，也称为第七个“速行思”。这种业只在来世中结果。如果它在来世没有机会结果，它就会成为无效业（ahosi-kamma）。它在来世结果的原因在于，它包含了思的最后一个刹那。它使意欲之事得以成就，并继承了先前思刹那的重复习行。然而，与此同时，它的力量是有限的，因为它是速行心路过程（javana-vīthi）结束时的心识刹那。",
"用词", "B05-7b", "")

R("law-of-kamma.md",
"    在随后的存在状态中结果的业；无论善恶，在中间的五个“速行心”（javana-citta）生起时所造的业，即在一个认知系列中第二个到第六个速行心中的“速行思”。这种业在未来会持续结果，超越来世，即只要有机会就会结果。只要仍在轮回（saṁsāra-vaṭṭa）中，它就不会成为 ahosi-kamma。这比作一只猎犬追逐一头鹿；每当它追上鹿时，它就会用牙齿咬住它。",
"    在随后的存在状态中结果的业：无论善恶，在中间五个速行心（javana-citta）生起时所造的业，也就是一个速行心路过程中第二个到第六个速行心中的“速行思”。这种业在未来会持续结果，超越来世，即只要有机会就会结果。只要仍在轮回（saṁsāra-vaṭṭa）中，它就不会成为无效业（ahosi-kamma）。这比作一只猎犬追逐一头鹿。每当它追上鹿时，它就会用牙齿咬住它。",
"用词", "B05-7c", "")

R("law-of-kamma.md",
"4.  停止结果的业（ahosi-kamma）：",
"4.  无效业（ahosi-kamma）：",
"用词", "B05-7d", "标题改用阿毗达摩译名；正文仍解释“停止结果”及“先前已造作”两义，后一义不强制改译。")

# ---------- B06 终点 → 终极目标（读者已改过的两处） ----------
R("nibbana-supreme-peace.md",
"我们会看到清迈，作为旅程的终点，并非路径或旅行行为的结果。",
"我们会看到清迈，作为旅程的终极目标，并非路径或旅行行为的结果。",
"用词", "B06-8", "B06 曾将“旅程的目标”改为“终点”；现按新规范改为“终极目标”。此喻正是修行目标义。")

R("awakened-beings.md",
"那些初次瞥见终点并因此被保证将到达终点的人",
"那些初次瞥见终极目标并因此被保证将到达终极目标的人",
"用词", "B07-8", "B07 曾将“瞥见目标／达到目标”改为“终点”；现改为“终极目标”。")

# ---------- B06 清净 visuddhi ----------
R("nibbana-supreme-peace.md",
"清净（visuddhi）是洁净，没有玷污和遮蔽的烦恼，指的是能够清晰地看待事物。",
"所谓清净（visuddhi），是指没有烦恼的玷污与遮蔽，因而能够清晰地看待事物。",
"行文", "B06-9", "整句润色，不按字面逐词对译。")

# ---------- anabhinandita ----------
R("nibbana-supreme-peace.md",
"对他而言，所有所感受（vedayita），不被贪恋（anabhinandita），亦即不被迷恋，将在此处彻底清凉。",
"对他而言，一切感受（vedayita）都已离于贪恋（anabhinandita），将在此处彻底清凉。",
"行文", "B06-10", "去掉“不被贪恋，亦即不被迷恋”的叠床；顺句。")

# ---------- akāliko ----------
R("nibbana-supreme-peace.md",
"涅槃，佛法的最高目标，可以在此生中被人们证得，只要他们精进努力并具备必要的精神素质。无需等到来世，正如涅槃的双重特质所揭示的：亲证（sandiṭṭhiko），即当下可见、此生可证；以及不受时间限制（akāliko），即无时间性的、即刻的。",
"涅槃，佛法的终极目标，可以在此生中被人们证得，只要他们精进努力并具备必要的精神素质。无需等到来世，正如涅槃的双重特质所揭示的：亲证（sandiṭṭhiko），即当下可见、此生可证，以及不受时间限制（akāliko）、即刻可证。",
"行文", "B06-11", "去掉“无时间性的”同义反复；最高目标→终极目标；分号改逗号。")

# ---------- 指代涅槃 分号 ----------
R("nibbana-supreme-peace.md",
"无取般涅槃（anupādā-parinibbāna）是一个重要的指代涅槃的术语；它总是独立存在，并常用来表达佛法的目标，例如：",
"无取般涅槃（anupādā-parinibbāna）是指代涅槃的重要术语，它总是独立出现，并常用来表达佛法的终极目标，例如：",
"行文", "B06-12", "去掉英文分号；顺句；目标→终极目标。")

# ---------- 认知之门 ----------
R("awakened-beings.md",
"1.  认知之门（phassa-dvāra）：通常称为感官（indriya）；眼、耳、鼻、舌和身（连同意的交汇点，这构成了六门）；这些门使得看或注视、听或倾听、嗅、尝和触觉接触成为可能，最终在心中形成对法所缘（dhammārammaṇa）的认知。",
"1.  认知之门（phassa-dvāra），通常称为感官（indriya），即眼、耳、鼻、舌和身（连同意门，合为六门）。这些门使人能看或注视、听或倾听、嗅、尝，以及身触，并最终在心中形成对法所缘（dhammārammaṇa）的认知。",
"行文", "B06-13", "去掉列举性英文分号，改成通顺中文。")

# ---------- 种姓拉丁小写 ----------
R("awakened-beings.md",
"当地人民被置于最低等的首陀罗（Śūdra）阶层，即劳动者。ariya（“高尚的”）一词则指三个上层种姓：刹帝利（Kṣatriyaḥ），武士、国王、行政官；婆罗门（brāhmaṇa），学者、祭司、教师；和吠舍（Vaishya），商人。",
"当地人民被置于最低等的首陀罗（śūdra）阶层，即劳动者。ariya（“高尚的”）一词则指三个上层种姓：刹帝利（kṣatriya），即武士、国王、行政官；婆罗门（brāhmaṇa），即学者、祭司、教师；以及吠舍（vaiśya），即商人。",
"格式", "B06-14", "种姓名在正文中小写；Kṣatriyaḥ 改为词目形式 kṣatriya；Vaishya 改为 vaiśya。分号保留：内层已有顿号。")

# ---------- 佛法教义中的 dakkhiṇā ----------
R("awakened-beings.md",
"而佛法教义中的 dakkhiṇā 指的是",
"而佛法中的 dakkhiṇā 指的是",
"用词", "B06-15", "去掉赘余的“教义”。")

# ---------- 嵌套括号 ----------
R("awakened-beings.md",
"最终误入歧途或陷入极端的修习形式（例如修习极端苦行（tapa）），而非走在圣道上。",
"最终误入歧途或陷入极端的修习形式（例如修习极端苦行〔tapa〕），而非走在圣道上。",
"格式", "B06-16", "内层改用方括号〔〕。")

# ---------- 精神训练 + 一段两处破折号 ----------
R("awakened-beings.md",
"总而言之，佛法的精神训练体系——三学（tisso sikkhā）——建立在必要要素之间的关系之上，并符合特定的自然法则。人类生命由三个要素组成——与外部世界的戒行（sīla）、心的活动（citta）和理解（paññā）——它们协同运作并相互依存，以带来修行上的进展。",
"总而言之，佛法的修学体系，也就是三学（tisso sikkhā），建立在必要要素之间的关系之上，并符合特定的自然法则。人的生命由三个要素组成：与外部世界相关的戒行（sīla）、心的活动（citta）和理解（paññā）。它们协同运作、相互依存，从而带来修行上的进展。",
"行文", "B06-17", "精神训练→修学（对 tisikkhā／三学）；去掉两处双破折号；人类生命→人的生命。")

# ---------- bhāvita-kāya 句号括注 ----------
R("awakened-beings.md",
"并将其称为“身的修习圆满”（bhāvita-kāya）。（这里的“身”（kāya）指的是“五门之集”（pañcadvārika-kāya））。",
"并将其称为“身的修习圆满”（bhāvita-kāya），这里的“身”（kāya）指“五门之集”（pañcadvārika-kāya）。",
"行文", "B06-18", "合并句末叠床括注，读成一句。")

# ---------- 不退法 / 佛法教义中（例如 ----------
R("awakened-beings.md",
"佛陀在佛法教义中（例如“不退法”（aparihāniya-dhamma）",
"PLACEHOLDER_672",
"行文", "B06-19", "temp")

# We'll do 672 as a full-sentence replace below after I put the exact string.

def apply_one(text, rec):
    n = text.count(rec["old"])
    if n == 0:
        return text, {"ok": False, "reason": "OLD NOT FOUND", **{k: rec[k] for k in rec if k!="old"}, "old": rec["old"][:80]}
    if n > 1 and not rec.get("allow_multi"):
        return text, {"ok": False, "reason": f"OLD FOUND {n} TIMES", "item": rec["item"], "file": rec["file"]}
    text = text.replace(rec["old"], rec["new"])
    return text, {"ok": True, "file": rec["file"], "item": rec["item"], "type": rec["typ"] if "typ" in rec else rec["type"], "note": rec["note"], "n": n}

def main():
    # patch 672 now that we're in main? it's already in list with placeholder — remove it
    recs = [r for r in REPLACEMENTS if r["new"] != "PLACEHOLDER_672"]
    # add 672 full
    p = (ROOT / "awakened-beings.md").read_text()
    # find exact 672 sentence start
    recs.append({
        "file": "awakened-beings.md",
        "old": "佛陀在佛法教义中（例如“不退法”（aparihāniya-dhamma）[\[90\]](#fn-fn90){:id=\"fr-fn90\"}，以及强调以法为师[\[91\]](#fn-fn91){:id=\"fr-fn91\"}），以及戒律中，特别是那些关于僧团正式行为（saṅgha-kamma）的戒律，都持续强调僧团的和合。",
        "new": "佛陀在佛法中，例如在“不退法”（aparihāniya-dhamma）[\[90\]](#fn-fn90){:id=\"fr-fn90\"}以及强调以法为师的教说中[\[91\]](#fn-fn91){:id=\"fr-fn91\"}，也在戒律中，特别是关于僧团正式行为（saṅgha-kamma）的学处里，都持续强调僧团的和合。",
        "type": "行文", "item": "B06-19", "note": "去掉佛法教义；拆开嵌套括注与“例如”；顺句。", "allow_multi": False,
    })
    recs.append({
        "file": "awakened-beings.md",
        "old": "阿罗汉的智慧有助于消除“佛法是悲观主义教义”的说法。",
        "new": "阿罗汉的智慧有助于消除“佛教是悲观主义教义”的说法。",
        "type": "用词", "item": "B06-20", "note": "R13-1：教义与佛教搭配，不与佛法搭配。", "allow_multi": False,
    })
    recs.append({
        "file": "awakened-beings.md",
        "old": "那些与社会或社群关系相关的方面",
        "new": "那些与社会或群体关系相关的方面",
        "type": "用词", "item": "B06-21", "note": "回退 B07 将“群体”改为“社群”的过度统一。原文“社会或群体关系”已清楚准确。", "allow_multi": False,
    })
    recs.append({
        "file": "awakened-beings.md",
        "old": "对于已“修习诸根”（bhāvitindriya）的阿罗汉来说——这被归入身的修习圆满（bhāvita-kāya）的一部分——它并非必需的修行。然而，这里将其纳入讨论，是为了展示修行的各个阶段。",
        "new": "对于已“修习诸根”（bhāvitindriya）的阿罗汉来说，根律仪已归入身的修习圆满（bhāvita-kāya），并非必需的修行。然而，这里将其纳入讨论，是为了展示修行的各个阶段。",
        "type": "行文", "item": "B06-22", "note": "不用破折号：点明“它”即根律仪，并改句式。", "allow_multi": False,
    })
    recs.append({
        "file": "nibbana-supreme-peace.md",
        "old": "确实，「不摇摆」（anata）——不倾向于生、无渴爱的境界，即涅槃——难见。",
        "new": "确实，“不摇摆”（anata），即不倾向于生、无渴爱的境界，也就是涅槃，难见。",
        "type": "格式", "item": "B06-23", "note": "方引号改为“”；去掉双破折号。", "allow_multi": False,
    })
    recs.append({
        "file": "nibbana-supreme-peace.md",
        "old": "意为「无余燃料」",
        "new": "意为“无余燃料”",
        "type": "格式", "item": "B06-23b", "note": "禁止方引号。", "allow_multi": False,
    })
    recs.append({
        "file": "six-sense-spheres.md",
        "old": "最终仍会成为障碍，使人无法见法。",
        "new": "最终仍会成为障碍，使人不能见法。",
        "type": "用词", "item": "B06-24", "note": "按用户改为“不能见法”。见解／见法对照可留。", "allow_multi": False,
    })
    recs.append({
        "file": "law-of-kamma.md",
        "old": "他公开放弃此类不当行为，并决心不再重复，并将此决心告知他人，以便在未来受到约束。",
        "new": "他公开放弃此类不当行为，决心不再重复，并将此决心告知他人，以便在未来受到约束。",
        "type": "行文", "item": "B06-25", "note": "去掉叠床的“并…并”。", "allow_multi": False,
    })
    recs.append({
        "file": "law-of-kamma.md",
        "old": "加强社群的努力并非为了提升某种集体认同，而是为了为每个个体成熟和繁荣创造一个支持性的环境。",
        "new": "巩固社群的努力，并非为了提升某种集体认同，而是为每个个体的成熟与兴盛创造支持的环境。",
        "type": "行文", "item": "B06-26", "note": "EN: The effort to strengthen one’s community… 并去掉“为了为”。", "allow_multi": False,
    })

    # remaining corner quotes in awakened-beings 心想「
    recs.append({
        "file": "awakened-beings.md",
        "old": "心想「",
        "new": "心想“",
        "type": "格式", "item": "B06-23c", "note": "方引号改为“”。", "allow_multi": True,
    })
    recs.append({
        "file": "awakened-beings.md",
        "old": "」而施",
        "new": "”而施",
        "type": "格式", "item": "B06-23d", "note": "方引号改为”。", "allow_multi": True,
    })

    logs = []
    files_needed = {}
    for r in recs:
        files_needed.setdefault(r["file"], []).append(r)

    errors = []
    applied = []
    for fn, recs_f in files_needed.items():
        path = ROOT / fn
        text = path.read_text(encoding="utf-8")
        for rec in recs_f:
            text2, info = apply_one(text, rec)
            if not info["ok"]:
                errors.append(info)
                print("FAIL", info)
            else:
                text = text2
                applied.append(info)
                print("OK", rec["item"], rec["file"], rec["type"])
        if errors and any(e.get("file")==fn and not e for e in []):
            pass
        path.write_text(text, encoding="utf-8")

    LOGP.write_text(json.dumps({"applied": applied, "errors": errors}, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print("applied", len(applied), "errors", len(errors))
    if errors:
        sys.exit(1)

if __name__ == "__main__":
    main()
