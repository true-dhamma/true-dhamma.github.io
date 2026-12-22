#!/usr/bin/env python3
import sys, subprocess, html, json, collections, os
sys.path.insert(0, '/workspace/true-dhamma/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/true-dhamma'
BASE = '3fa00f7'      # pre-application (kit-sync of t15u)
T16U = '7de4c9c'      # after application
N1C  = 'd5dc637'      # after N1 / book HEAD (N2 made 0 edits)
BOOK = N1C
OUT = sys.argv[1]
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'

esc = html.escape
KIT = '/workspace/true-dhamma/_buddhadhamma/reader-kit/rounds'
A0 = json.load(open(f'{KIT}/m-review-reader-fix-t16u/applied.json'))
A1 = json.load(open(f'{KIT}/m-review-reader-fix-t16u-N1/applied.json'))
A2 = []  # N2: 0 edits, no commit
PROMPT = open('/workspace/reader-work/m-review-reader-fix-t16u/pt16u.txt', encoding='utf-8').read()

PASS_LABEL = {'t16u': '应用轮', 't16u-N1': 'N校第一遍', 'N1': 'N校第一遍'}
CAT_ZH = {
    'preface': '前言', 'sanga': '僧团句', 'huozhe': '要么…要么', 'sucarita': '三善行',
    'asankhata': '无为法', 'manzu': '满足', 'vipallasa': '四颠倒', 'jianfa': '见法',
    'name': '专名', 'listhead': '列表词头', 'samelist': '同列表句式', 'enum': '列举标点',
    'p001': '法数后缀', '不顺': '不顺', '标点': '标点', '二次翻译腔': '二次翻译腔',
}

def git_show(rev, path):
    return subprocess.run(['git', '-C', REPO, 'show', f'{rev}:{path}'], capture_output=True, text=True).stdout

def para(lines, k):
    a = k
    while a > 0 and lines[a-1].strip():
        a -= 1
    b = k
    while b < len(lines)-1 and lines[b+1].strip():
        b += 1
    return a, b

def cats(c):
    return '、'.join(f'{CAT_ZH.get(k,k)} {v}' for k, v in c.most_common())

def occ(L):
    d = collections.Counter()
    for e in L:
        d[e['cat']] += e.get('count', 1) or 1
    return d, sum(d.values())

def arts(L, base, newrev):
    out = []
    for fn in sorted({e['file'] for e in L}):
        path = f'_buddhadhamma/{fn}'
        old = git_show(base, path).split('\n')
        new = git_show(newrev, path).split('\n')
        assert len(old) == len(new), (fn, len(old), len(new))
        groups = collections.OrderedDict()
        for e in sorted(L, key=lambda e: e['line']):
            if e['file'] == fn:
                groups.setdefault(para(new, e['line']-1), []).append(e)
        for (a, b), es in groups.items():
            B = '\n'.join(old[a:b+1])
            Af = '\n'.join(new[a:b+1])
            x, y, meta = render_pair(B, Af)
            assert strip_generated(x) == B and strip_generated(y) == Af, (fn, a+1)
            items = ''.join(
                f'<li><b>{esc(e["id"])} · {esc(PASS_LABEL.get(e["pass"], e["pass"]))} · {esc(CAT_ZH.get(e["cat"], e["cat"]))}</b>：'
                f'<span class="o">{esc(e["old"])}</span> → <span class="n">{esc(e["new"])}</span>'
                f'<br><i>理由：</i>{esc(e["why"])}</li>'
                for e in es
            )
            out.append(
                f'<article><h3>{esc(fn)}　第 {a+1}–{b+1} 行 · {len(es)} 条</h3>'
                f'<ul>{items}</ul>'
                f'<div class="pair"><div><b>改前（{base}）</b><div class="text">{x}</div></div>'
                f'<div><b>改后（{newrev}）</b><div class="text">{y}</div></div></div></article>'
            )
    return out

def rej(quote, body):
    return f'<div class="rej"><div class="q">{esc(quote)}</div><p>{body}</p></div>'

o0, n0 = occ(A0); c0 = collections.Counter(e['cat'] for e in A0)
o1, n1 = occ(A1); c1 = collections.Counter(e['cat'] for e in A1)
c2 = collections.Counter(); n2 = 0

REC_A = (
    '中文里，“我”和“我所”（即“我的”）通常不足以清楚区分图中渴爱、我慢、见解这三类执着。'
    '还需补出“我是”或“我就是这个”，才能表达我慢（māna）；补出“这是我的自我”，才能表达见解（diṭṭhi）。'
    '“我慢”一词往往只让人想到骄傲、自卑和攀比，其实它的内涵更广：凡是“我是”“我不是”'
    '“我比他高、与他相等或比他低”这类想法，都属我慢这一类的执着。对固定身份的执着——把某物认作“这是我的自我”'
    '——则属于见解。“我所”则属于渴爱这一类的执着。'
)
REC_B = (
    '中文中“我”和“我所”（即“我的”）这两个词通常不足以清楚区分图中渴爱、我慢、见解这三类执着；'
    '还须补出“我是”或“我就是这个”，才能表达我慢（māna），并补出“这是我的自我”，才能表达见解（diṭṭhi）。'
    '“我慢”一词往往和骄傲、自卑、攀比联系在一起，其实它的内涵远超于此——即便“我是什么”“我不是什么”'
    '“我比他如何”的想法，也属于我慢这一类的执着。对固定身份的执着，把某物认作“这是我的自我”，则属于见解。'
    '而“我所”则属于渴爱这一类的执着。'
)

summary = f'''<h1>《佛法》读者润色 · t16u 应用轮、N 校与交付</h1>
<section>
<p>分支 <code>m-review-reader-fix-t16u</code>：基线 <code>{BASE}</code> → 应用轮 <code>{T16U}</code> → N 校第一遍 <code>{N1C}</code>。N 校第二遍 0 条，无新提交；第二遍已用完整 reader 规范，因此亦即第 N 次，书稿仍为 <code>{BOOK}</code>。本交付套件同步提交：<code>{SYNC}</code>。全部本地提交，未推送。没有开始 B04。未把 P-003 或其他英文替换待决项写入正文。</p>
<p><b>应用轮 {len(A0)} 条、{n0} 处</b>（{cats(c0)}）。按批次：B00 3，B01 1（英文译者前言），B02 24，B03 26，后文点名 2（僧团句、足够的满足）。</p>
<p><b>N 校第一遍 {len(A1)} 条、{n1} 处</b>（{cats(c1)}；二次翻译腔 1）。范围锁定应用轮已改处。</p>
<p><b>N 校第二遍 0 条、0 处</b>（二次翻译腔 0）。按完整 reader 规范复核第一遍 7 处，全部保持不动，故结束 N 校（第 2 次即第 N 次，N=2＜5）。</p>
<p>校验（书稿 <code>{BOOK}</code>，相对基线 <code>{BASE}</code>）：Kramdown 0 警告；脚注 2120/2120；AIPali 3300；内链 4325；硬换行 1540；列表项 2485，均未变。latin-allow 本轮未新增词项（大善见王只改中文，Mahāsudassana 括注与白名单词项保留，仅更新 why 说明）。7 个改动书稿文件 DOM 骨架与基线相同。wenyan_scan：应用轮仅余善法想为与第 1 项平行而保留的「即」；N 校第一遍无新增文言。</p>
</section>
<details><summary>用户原始 prompt（t16u 待决决定与新 issue；默认收起）</summary>
<pre class="prompt">{esc(PROMPT)}</pre>
</details>'''

quotes = '<section><h2>一、照录用户要求：未直接采用、部分采纳，以及已照做的要点</h2>'
quotes += '<p>下列「用户原文」均照录 t16u 条目，不改写。先列未直接写入正文或部分采纳者，再列已按决定落实的要点，避免与「否定」混淆。</p>'

quotes += '<h3>未直接写入正文，或部分采纳</h3>'
quotes += rej(
'''英语中 me、mine（或 I、mine）这两个词，通常分别译为“我”与“我的”（我所），还不足以清楚区分表中渴爱、我慢、见解三类执着；还须补出“我是”或“我就是这个”，才能表达我慢这一类。不过，“我慢”这一类的英文译法有时不够精确，读来也不自然。面对这些灵活的用语，一种处理方式是只用“我”与“我所”，但须说明其中“我”可兼指见解（diṭṭhi）与我慢（māna）。指对固定身份的执着时，它属于见解；指个人地位、与他人的比较、自我评价或傲慢时，它属于我慢。“我的”（mine，即“我所”）则表达渴爱这一类的执着。
--中文中“我”和“我所”（即“我的”）这两个词通常不足以清楚区分图中渴爱、我慢、见解这三类执着；还须补出“我是”才能表达出我慢（māna）和见解（diṭṭhi）的完整含义。“我慢”一词往往和骄傲、自卑、攀比联系在一起，其实它的内涵远超于此——即便“我是什么”“我不是什么”“我比他如何”“我比自己如何”的想法，也属于我慢（māna）和见解（diṭṭhi）类的执着。而“我所”则属于渴爱这一类的执着。
--帮我看看，这个就属于把没必要的英文词替换掉，替换成中文法义的一种说法，并且从中文语境和读者习惯出发。帮我仔细推敲一下，这种只要法义完全正确就可以。
--后面有这类的英文词语可替换的，你都当做一个待决议的事项，给我个建议版本，然后我来手工修订。''',
'<b>未写入正文，登记为 P-003，请用户手改（建议 A）</b>。按用户要求，此类英文解释词不自行替换（已写入 RT16-2）。'
'法义依据：巴利公式 etaṁ mama＝「这是我的／我所」→渴爱（taṇhā）；esoʾham asmi／esohamasmi＝「我是／我就是这个」→我慢（māna）；eso me attā＝「这是我的自我」→见解（diṭṭhi）。英文本 E872 作 this is mine, I am this, this is my self；E886 说明须补出 I、mine、and this am I，并可将 I 兼摄 diṭṭhi 与 māna；E892 有 “I am” is a conceiving, “I am not” is a conceiving。'
'<b>只补出「我是」并说它能表达我慢和见解的完整含义，会把见解说窄</b>：见解需要「这是我的自我」，不是单靠「我是」。'
'「我是什么」「我不是什么」有经证；「我比他如何」是我慢的高／等／下比较。<b>「我比自己如何」不是标准我慢分类，建议不列为已证表述。</b>'
'不宜把这些想法都归入「我慢和见解类」，应保持三分，并说明我慢宽于骄傲、自卑、攀比。「我所（即“我的”）」只用一个「即」，符合 RB02-1。'
f'<br><b>建议 A（推荐）：</b><span class="n">{esc(REC_A)}</span>'
f'<br><b>建议 B</b>（更贴近用户原稿，仍补正见解、不列「我比自己如何」）：<span class="n">{esc(REC_B)}</span>'
' B00–B03 扫描除本段外，其余英文或是讨论英译本身（cessation、nonself／not-self、animated organism、脚注 I am），或是书名、出版社、巴利公式中的 me，不另立待决项。'
)

quotes += rej(
'''智（ñāṇa）生起，证悟真理，
--证悟真理这个说法很西方化，这个应该是见法的意思吧？''',
'<b>部分采纳，不一律替换</b>。用户点名处 six-sense-spheres.md 682：泰文 ประจักษ์แจ้งความจริง、英文 realize the truth，修道证果语境改为「见法」。同章 243「无法见法」、脚注 859「见法的助缘」；three-characteristics.md 899「见法的人」、1012「直接见法、心完全解脱」。dependent-origination.md 1741 作「他所见的法的名称」（所指为缘起与涅槃的同义词）；312 是生活方式语境，作「亲见实相」，不用「见法」。'
'<b>three-characteristics.md 712 笛卡尔「我思故我在」段保留「证悟真理」</b>，因其是西方哲学家语境，不是修道证果当下的见法。偈颂中「真理向清净……显现」未改。后章不在本批回溯范围，未一律替换。'
)

quotes += rej(
'''无为法超越此缘性，不是由缘起支造成的；
--无为法是造成的？
--分号是怎么回事？''',
'<b>已改写，但不用「造成」，也不用「缘起支」</b>。泰文 นอกจากธรรมที่เป็นสังขตธรรมหรือสังขาร ก็ยังมีธรรมที่เป็นอสังขตธรรม ซึ่งพ้นเหนืออิทัปปัจจยตา ไม่ถูกปัจจัยปรุงแต่ง จึงเป็นนิจจา ไม่เป็นทุกขา เป็นทุกขนิโรธ；英文 the Unconditioned, which transcends specific conditionality and is not created by conditioning factors。ปัจจัย／conditioning factors 是一般因缘，不是十二支。现文：「无为法超越此缘性，不被因缘所造作，因此是常（nicca）、无苦的，也就是苦灭（dukkha-nirodha）。这对应于第三圣谛苦灭圣谛（nirodha-ariyasacca），即涅槃。」分号改为「因此」顺接；即／也就是共 2 处，合 RB02-1。这是 t15u 把「缘起因素」改成「缘起支」的过度加标，本轮已收回。'
)

quotes += rej(
'''P001 同意，但内容范围以及规则略改如下
……宁可稍欠，不可过度加标。
- ……注意六处的「色」、缘起的「行／识」并不等于「色蕴／行蕴／识蕴」。
- X 和 X觉支、X盖：总标题已经是「七觉支」「五盖」时，应酌情加……
- 书中还建议按同一原则纳入：念住、漏、取、界、结。''',
'<b>修订稿已采纳为 RT16-1，B00–B03 回溯从宽，不过度加标</b>。只把明确指十二缘起支（或该序列支分）的「因素」改为「支」，如「十一个因素」→「十一支」、「十二个因素」→「十二支」。一般条件、社会因素、十二支以外的因素、道的八个因素（不纳入道支）不改。dhātu 作十八界／界差别处，「元素」改为「界」；四大种「扩张元素」等改为「扩张或坚固的界」。六处的「色」、缘起的「行／识」未标成蕴。觉支／盖按用户把「可以从短」改为「应酌情加」执行，本批未做额外系统加标。'
)

quotes += '<h3>已按用户决定落实的要点（不是否定）</h3>'
quotes += rej(
'''，中文版则没有保留这些页码
这去掉吧，因为是英文译者的前言，所以不在人家的内容中加了，回头我自己找地方人工加。''',
'已干净删去该分句，前言语气恢复为「方便对照英文与原文。不过我相信……」。D-B01-4 已废止；用户将另行人工加注。'
)
quotes += rej(
'''佛陀希望在家居士把比丘当作僧团来支持和交往，而不是凭私人关系去支持个别比丘，而应把他们视为僧团的代表。
--而。。而。。很奇怪
--佛陀希望在家居士把比丘当作僧团来支持和交往，并把他们视为僧团的代表，而不是凭个人关系去支持个别比丘。''',
'已按用户稿整句替换（含「个人关系」），未改后句。'
)
quotes += rej(
'''或者……或者……
--或者 或者，改成 要么 要么''',
'已改为「要么……要么……」，脚注标记保持不动。'
)
quotes += rej(
'''四念住有它们的滋养：三种善行
--前面是 三恶行 这应当是 三善行''',
'对举列表两处已改为「三善行」，与「三恶行」一致。后章另有「三种善行」未盲目改动。'
)
quotes += rej(
'''2. 六别境心所（pakiṇṇaka-cetasika），通善、不善与无记，但并非每个心识生起时都有：……
--2. 六别境心所（pakiṇṇaka-cetasika）：通善、不善与无记，但并非每个心识生起时都有，包括……''',
'已按用户形式改写，并修了 B00–B03 同型兄弟姐妹项；父项子列前改用句号，避免一句两冒号。诊断：先前规则只部分落实（有的只改了第 1 项）。已加强 RT15-4，并加入机械扫描。'
)
quotes += rej(
'''也无法给人足够的满足
--足 足
--真正的满足''',
'已改为「真正的满足」。'
)
quotes += rej(
'''1. 戏论想（papañca-saññā）：即……
2. 源于善法思维、源于正确理解的想。这种想称为善法想……
--句式未统一……需要增加这个检查的流程''',
'第 2 项已改为「善法想（kusala-saññā）：即……，又称……」。N 校第一遍把「能促进……」改成「这种想能促进……」，以免被读成修饰「名称」。已把同一列表句式检查写入流程，并增加 check_list_patterns.py。'
)
quotes += rej(
'''共十六种，包括凝聚界……营养物质（āhāra-rūpa），或称营养精髓（ojā）……
--这顿号分号用的挺乱''',
'因项内已有顿号，顶层一律用分号；别称并入「营养物质（āhāra-rūpa，又称营养精髓／ojā）」。规则已写入 RT15-5。'
)
quotes += rej(
'''> 1. 将无常视为常的想、心和见的颠倒。 …… 将不净视为美……
1. 将无常视为常，这是想颠倒、心颠倒、见颠倒。
……
4. 将不净视为净，这是想颠倒、心颠倒、见颠倒。''',
'引用列表本身是多行 <code>&gt; 1.</code>，并未损坏，只改措辞。全书仅此一处完整公式；第四项作「将不净视为净」，不用「美」。脚注保留在第 4 项。未改列表计数或硬换行。'
)
quotes += rej(
'''摩诃善见王
--全书统作 大善见王''',
'正文仅一处「摩诃善见王」，已作「大善见王（Mahāsudassana）」。《大善见经》本来已是此名。latin-allow 词项不变。'
)
quotes += rej(
'''建议：每批带一份本批规范增量清单，回溯时只按增量勾；拉丁词若因首次括注而新增，当场登记白名单。--同意''',
'已写入 reader-workflow，本批增量清单见 rounds/m-review-reader-fix-t16u/increment.md。'
)
quotes += '</section>'

rules = '''<section><h2>二、规范变更（本次交付）</h2>
<h3>reader-style-guide</h3>
<ul>
<li><b>RT16-1</b>（原 P-001 修订稿，已采纳）：需标明或省了会歧义时加后缀；「XX因素／XX元素」实指法数成员时酌改；已有总标题可从短；宁可稍欠。六处「色」、缘起「行／识」不作蕴。觉支／盖在总标题下「应酌情加」。神足极少从短。法印／相按义区分。只扩到念住、漏、取、界、结；不纳入处、谛、道支、正勤、禅那、神通、食、无量、有支。「缘起支」不得用于一般因缘；无为法不可写成「由缘起支造成」。</li>
<li><b>RT16-2</b>：可用中文法义替换的英文解释词，不自行替换，登记待决由用户手改。讨论英译本身或书名中的英文不列入。</li>
<li><b>RT16-3</b>：四颠倒条目用语；第四项「将不净视为净」；摩诃善见王统作大善见王，Mahāsudassana 括注保留。</li>
<li><b>RT15-4 加强</b>：词头作「概念（pali）：定义，包括…」；同一列表句式必须一致。</li>
<li><b>RT15-5</b>：多层列举仅当项内已有顿号或逗号时顶层用分号，且须一贯；别称并入同一括注。</li>
</ul>
<h3>reader-workflow</h3>
<ul>
<li>每批「本批规范增量清单」，回溯只勾增量。</li>
<li>首次括注新增拉丁词当场登记 latin-allow。</li>
<li>机械扫描 <code>tools/check_list_patterns.py</code>：抓「（pali），…：」「（pali），即…」以及同一列表句式混用。</li>
<li>英文解释词可替换者只登记待决，不自行写入正文。</li>
</ul>
<h3>latin-allow.json 与词表</h3>
<ul>
<li>three-characteristics.md:1648 的 Ānanda、Mahāsudassana 词项保留；why 改为说明中文统作大善见王，拉丁括注不变。</li>
<li>本轮 glossary-final.csv 无新增行。</li>
</ul>
<p>另已同步 pending-items.md、PROJECT-PLAN.md、reader-notes.md，以及本批 increment.md。</p>
</section>'''

keep = '''<section><h2>三、不改／暂不改（缘由）</h2>
<ul>
<li><b>P-003 me／mine 一段</b>：按用户要求与 RT16-2，不写入正文，只给建议稿，由用户手改。见第一节与第四节。</li>
<li><b>笛卡尔段「证悟真理」</b>（three-characteristics.md 712）：西方哲学家语境，保留，不改为「见法」。</li>
<li><b>缘起章偈颂中的「真理」</b>：作为所显现之法的译词保留，未改。</li>
<li><b>二十四所造色子项</b>：多数为「概念（pali）。」，少数带「即」释义。不强行补译统一；机械扫描仍会报这几处 HEAD，属已知例外。</li>
<li><b>法处第 5 项「涅槃。」</b>：原文无定义，不加 nibbāna（避免新拉丁词／补译）。</li>
<li><b>TC 728–733 六见公式</b>：第 6 项「或者他有这样的见解：」被扫描判为词头，实为经文片段，属误报，不动，以免改冻结列表结构。</li>
<li><b>一般「因素」与道的八个因素</b>：不强制改为「缘起支／道支」，以免过度加标。</li>
<li><b>后章「三种善行」</b>：非与「三恶行」对举的那一列表，未盲目统改。</li>
<li>讨论英译本身或书名中的英文（cessation、nonself、animated organism、书名 Good, Evil and Beyond 等）不列入待决，也不替换。</li>
</ul>
</section>'''

pend = f'''<section><h2>四、待决事项与已决登记</h2>
<h3>仍开放</h3>
<table>
<tr><th>编号</th><th>事项</th><th>建议</th></tr>
<tr><td>P-003</td><td>缘起章 me／mine 一段（dependent-origination.md 约第 1822 行）。勿自行替换，请用户手改。法义与理由见第一节。</td><td>
<b>建议 A（推荐）</b>：{esc(REC_A)}<br><br>
<b>建议 B</b>（更贴近用户原稿，仍补正见解、不列「我比自己如何」）：{esc(REC_B)}
</td></tr>
</table>
<h3>已决（不再重新打开）</h3>
<p><b>P-001</b> 法数后缀规则：用户修订稿已写入 RT16-1，并已在 B00–B03 按「宁可稍欠、不可过度」回溯。后续章节按该规则随章执行。</p>
<p><b>P-002</b> 「思考者」与「被思考的概念」：采纳建议 A，只改已点名处（t15u 已做），不再扩大。</p>
<p><b>D-B01-4</b> 英文译者前言花括号页码：t15u 原决定（加一句说明中文版没有保留这些页码）<b>已被 t16u 废止</b>；该句已删，用户将另行人工加注。</p>
<p>此前 t15u 已决事项（D-B01-1–3、D-B01-5–8，D-B02、D-B03 各条）仍有效；其中 D-B01-4 以本轮废止为准。详见 <code>_buddhadhamma/reader-kit/pending-items.md</code>。</p>
</section>'''

n2sec = '''<section><h2>五、N 校第二遍（亦即第 N 次）</h2>
<p>范围锁定第一遍 7 处（<code>7de4c9c</code>→<code>d5dc637</code>）及必要上下文，按完整 reader 规范复核： 「定为今生后，包含十二支的三个阶段就可以……」；「其中各支与个人层面的那一组并不相同」；「他所见的法的名称」；「智生起而见法，这时道产生果」；「直接见法、心完全解脱」；五根词头去掉赘余「也就是」；善法想拆出「这种想能促进……」。</p>
<p>7 处均已顺畅，<b>0 条、0 处</b>（二次翻译腔 0）。未改书稿，无新提交，无 N2 对照段。因此结束 N 校。</p>
</section>'''

style = (
    'body{background:#0f1115;color:#e6e6e6;font:15px/1.75 "Noto Sans CJK SC","PingFang SC",sans-serif;margin:0 auto;max-width:1400px;padding:24px}'
    'h1,h2,h3{color:#9cdcfe}h2{font-size:18px}h3{font-size:16px}'
    'article,section{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:12px 16px;background:#161a22}'
    '.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}'
    '.text{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:10px}'
    'ul{padding-left:20px}li{margin:6px 0}.o{color:#ff9aa8}.n{color:#8fe3b5}'
    'table{border-collapse:collapse;width:100%}td,th{border:1px solid #2d3340;padding:6px;vertical-align:top}th{background:#1d2330}'
    'code{color:#ce9178}details{border:1px solid #2d3340;border-radius:8px;padding:8px 16px;margin:18px 0;background:#161a22}'
    'summary{cursor:pointer;color:#9cdcfe;font-weight:600}'
    'pre.prompt{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:12px;color:#c8c8c8}'
    '.rej{border-top:1px solid #2d3340;padding-top:8px;margin-top:12px}.q{background:#0b0d12;border-left:3px solid #ce9178;padding:8px 12px;white-space:pre-wrap}'
    + CSS
)

print('building arts...', flush=True)
n1a = arts(A1, T16U, N1C)
allA = A0 + A1
ab = arts(allA, BASE, BOOK)
print('arts', 'N1', len(n1a), 'all', len(ab), flush=True)

doc = (
    f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
    f'<title>m-review-reader-fix-t16u 润色对照</title><style>{style}</style></head><body>'
    + summary + quotes + rules + keep + pend + n2sec
    + f'<section><h2>六、N 校第一遍单独对照（{T16U} → {N1C}，{len(n1a)} 段，{len(A1)} 条）</h2></section>' + ''.join(n1a)
    + f'<section><h2>七、全部逐段对照（{BASE} → {BOOK}，{len(ab)} 段；应用轮与 N1 合并，改后为终稿）</h2></section>' + ''.join(ab)
    + '</body></html>'
)
open(OUT, 'w', encoding='utf-8').write(doc)
print('ok', os.path.getsize(OUT))
