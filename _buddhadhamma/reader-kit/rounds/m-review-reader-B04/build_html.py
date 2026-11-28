#!/usr/bin/env python3
import sys, subprocess, html, json, collections, os
sys.path.insert(0, '/workspace/true-dhamma/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/true-dhamma'
BASE = 'ba55beb'      # pre-application (t16u delivery HEAD)
APP  = 'f610b4f'      # after application
N1C  = 'aace233'      # after N1 / book HEAD (N2 made 0 edits)
BOOK = N1C
OUT = sys.argv[1]
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'

esc = html.escape
KIT = '/workspace/true-dhamma/_buddhadhamma/reader-kit/rounds'
A0 = json.load(open(f'{KIT}/m-review-reader-B04/applied.json'))
A1 = json.load(open(f'{KIT}/m-review-reader-B04-N1/applied.json'))
A2 = []  # N2: 0 edits, no commit
PROMPT = open(f'{KIT}/m-review-reader-B04/prompts.txt', encoding='utf-8').read()

PASS_LABEL = {'B04-p1': '应用轮', 'B04-N1': 'N校第一遍'}
CAT_ZH = {
    '行文': '行文', '格式': '格式', '用词': '用词', '括注': '括注',
    '不顺': '不顺', '翻译腔': '翻译腔', '二次翻译腔': '二次翻译腔',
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

summary = f'''<h1>《佛法》读者润色 · B04 应用轮、N 校与交付</h1>
<section>
<p>分支 <code>m-review-reader-B04</code>：基线 <code>{BASE}</code> → 应用轮 <code>{APP}</code> → N 校第一遍 <code>{N1C}</code>。N 校第二遍 0 条，无新提交；第二遍已用完整 reader 规范，因此亦即第 N 次，书稿仍为 <code>{BOOK}</code>。本交付套件同步提交：<code>{SYNC}</code>。全部本地提交，未推送。没有开始 B05。未把 P-003 或其他英文替换待决项写入正文。</p>
<p><b>应用轮 {len(A0)} 条、{n0} 处</b>（{cats(c0)}）。范围：<code>law-of-kamma.md</code> 第 1–1016 行（按 PROJECT-PLAN 在第 1017 行「与业相关的其他事项」之前切开）。</p>
<p><b>N 校第一遍 {len(A1)} 条、{n1} 处</b>（{cats(c1)}；二次翻译腔 1）。范围锁定应用轮已改处。</p>
<p><b>N 校第二遍 0 条、0 处</b>（二次翻译腔 0）。按完整 reader 规范复核第一遍 5 处，全部保持不动，故结束 N 校（第 2 次即第 N 次，N=2＜5）。</p>
<p>校验（书稿 <code>{BOOK}</code>，相对基线 <code>{BASE}</code>）：Kramdown 0 警告；脚注 2120/2120；AIPali 3300；内链 4325；硬换行 1540；列表项 2485，均未变。latin-allow 本批新增 L662：Kosala、Pasenadi、Ānanda。仅 <code>law-of-kamma.md</code> 书稿有改，DOM 骨架与基线相同。wenyan_scan：应用轮与 N 校均无新增文言。</p>
</section>
<details><summary>用户原始 prompt（B04 应用轮、N 校与交付；默认收起）</summary>
<pre class="prompt">{esc(PROMPT)}</pre>
</details>'''

quotes = '<section><h2>一、照录用户要求：未直接采用、部分采纳，以及已照做的要点</h2>'
quotes += '<p>本批没有否定用户意见的条目。下列事项均按用户给出的规范处理：有的明确不改或只改该改的部分。先列这些「不改／部分处理」并照录相关原文，再列已落实的要点。</p>'
quotes += '<h3>按规范不改，或部分处理（照录原文）</h3>'

quotes += rej(
    'RT16-1 (revised P-001: add suffix when the dhamma group must be marked or omitting it would be ambiguous; 「XX因素/XX元素」that actually refers to a numbered group may become e.g. 缘起支; when a heading exists, later mentions may shorten as appropriate; 宁欠勿过; includes 蕴, 觉支, 盖, 神足, 法印, 相, 念住, 漏, 取, 界, 结)',
    '按「宁可稍欠、不可过度」执行，不把一般条件义的「因素」改成「支」。已改的是业的分类项里的翻译腔：L172「四种因素」→「四种」，L183「十二种因素，即三个四因素的组别」→「十二种，即三个四项的组别」（N1 又补回「的组别」），L318「根本因素」→「根本」，L553「子因素」→「分项」。这些都不是缘起支或其它法数成员。其余如「主要因素或主题」「心理健康的条件和因素」「考量因素」「促进和阻碍业果成熟的因素」「四对因素」等，保持「因素」。L28 原有「其他缘起支」未动。七觉支等已有后缀处不扩改。'
)

quotes += rej(
    'R13-1',
    '逐处对照泰文。L15「存在的精髓或佛教的整体」、L40「佛教教导的真理」、L85「佛教非常强调业的原则／业因此是佛教中至关重要的教义」等，泰文为 พระพุทธศาสนา，属宗教／教界义，保留「佛教」。不回改现稿已用且读来妥当的「佛法」（如 L13「佛法的各项教导」、L42「依佛法的思路」）。L947「佛教是一种实践和应用的宗教」显然指宗教，保留。本半章未把「佛教」改成「佛法」。'
)

quotes += rej(
    '行/行蕴/造作 must be read carefully',
    'L117 说明十二缘起中的「行」（saṅkhāra）是心的造作／心理造作，并与「思」区分；L174 黑白业分类中的「身行、语行和意行（kāya-saṅkhāra、vacī-saṅkhāra、mano-saṅkhāra）」同属行／造作，不是五蕴的行蕴。两处均未改为「行蕴」。'
)

quotes += rej(
    'RT16-2 (do NOT yourself replace English explanation words with Chinese-dhamma formulations; register each as a new pending item with unique ID and a recommended version for the user to hand-edit)',
    '本半章未发现须新立编号的英文解释词待决项，也未自行替换。L477 讨论英文版用 intention（意图）翻译「思」（cetanā），属于对英译本身的说明，按 RT16-2 例外不登记、不改。P-003（缘起章 me／mine）仍开放，正文未动。'
)

quotes += rej(
    'Do not widen the scope (including the noted-but-unfixed L406 「所期望的含义细微差别」).',
    'N 校范围锁定已改处。L406 只在应用轮去掉「加以」（「重新加以界定」→「重新界定」）；后半「使其符合所期望的含义细微差别」略生硬，但不是删「加以」造成的，N1、N2 均未扩大改写。'
)

quotes += rej(
    'L534 list-head false positive left',
    '词头扫描标出 L534「考虑思是否源于善根（kusala-mūla），即无贪、无嗔、无痴……」。这是完整句中的「即」，不是「中文概念（pali），即……」的失效词头，属检查器误报，本批未改。同一列表 MIX=0。'
)

quotes += '<h3>已按用户决定落实的要点（不是否定）</h3>'
quotes += '<ul>'
quotes += '<li>范围按 PROJECT-PLAN 切在第 1–1016 行，不把第 1017 行起的 B05 做进本批。</li>'
quotes += '<li>L44 时节法则括注只留 <code>utu-niyāma</code>，「亦称物理法则」移作冒号后同义列举首项，避免「（pali），…：」，并与后四项词头一致。</li>'
quotes += '<li>L282 第四组十一项改为中文（pali）；nibbuta 仍作「寂灭」，拉丁词项不变。</li>'
quotes += '<li>L249／L251 的 kusala、akusala 改为中文在前；L1000《须跋经》（Subha Sutta），节译——「节译」移出括注。</li>'
quotes += '<li>L161 身语意分类处 dvāra 作「业门」；L583「咬人的苍蝇」改为「牛虻」（PROJECT-PLAN 既决遗留）。</li>'
quotes += '<li>L832 投生处「社区」改为「群体」（「社区」仅用于现代居住小区义）。B05 其余六处只记录，不改。</li>'
quotes += '<li>L662 本章首次补拘萨罗国（Kosala）、波斯匿王（Pasenadi）、尊者阿难（Ānanda），并当场登记 latin-allow。</li>'
quotes += '<li>P-003 及此前待决英译替换项一律不写入正文。只用用户资料包，不上网，只改文字，不改图（含 L9 插图行）。</li>'
quotes += '</ul></section>'

rules = '''<section><h2>二、规范变更（本次交付）</h2>
<h3>本批规范增量清单</h3>
<p>见 <code>reader-kit/rounds/m-review-reader-B04/increment.md</code>。本批主要是把既有全部规范应用到新章（业章上半），没有新增独立规则编号，也没有改 <code>reader-style-guide.md</code>、<code>reader-workflow.md</code> 或 <code>glossary-final.csv</code>。</p>
<ul>
<li>沿用 RT15、RT16-1／2、R12-6／7、R13-1、R14、RB01-1、RB02 及引文体例等既有规范。</li>
<li>业的分类「四种／十二种因素」与「子因素」改为「四种／十二种／四项／分项」，不作缘起支。</li>
<li>dvāra 在身、语、意分类处统作「业门」。</li>
<li>投生处语境的「社区」作「群体」；经文「咬人的苍蝇」作「牛虻」。</li>
</ul>
<h3>latin-allow.json 与词表</h3>
<p>词表无本批新增或修改条目。latin-allow 新增 1 条：</p>
<ul>
<li><code>law-of-kamma.md</code> 第 662 行：before <code>[]</code>，after <code>Kosala</code>、<code>Pasenadi</code>、<code>Ānanda</code>。依据 RT15-8（本章首次出现的重要国名、人名）。批准记录为「规范 RT15-8（专有名词首次括注）」。</li>
</ul>
<h3>PROJECT-PLAN</h3>
<p>仅更新文首状态行，标明 B04 已完成、本交付不启动 B05；不改批次表或设计说明。</p>
</section>'''

keep = '''<section><h2>三、不改／暂不改（缘由）</h2>
<ul>
<li><b>P-003</b>（缘起章 me／mine 一段）及既有英文替换待决项：按 RT16-2 与派工要求，不自行写入正文，留给用户手改。建议稿见第四节。</li>
<li><b>L9 插图行</b>：本项目只改文字，不改图。</li>
<li><b>一般「因素」</b>：非法数成员，不改为「支」。见第一节。</li>
<li><b>「佛教」</b>：本半章对照泰文 พระพุทธศาสนา 后保留。见第一节。</li>
<li><b>L117／L174「行／造作」</b>：不是行蕴。见第一节。</li>
<li><b>L477 intention</b>：讨论英译本身，不按 RT16-2 登记。见第一节。</li>
<li><b>L406「所期望的含义细微差别」</b>：N 校不扩大范围。见第一节。</li>
<li><b>L534</b>：词头检查误报，未改。见第一节。</li>
<li><b>L457「按照业的法则进行」</b>：此处「进行」是展开／运作义，不是空洞的「加以／进行」，未改。</li>
<li><b>L251 字面义近义列举</b>（「善巧的」「熟练的」等）：是在列举巴利词的多种字面义，不是行文里的英文近义双词，未合并。</li>
<li><b>nibbuta 仍作「寂灭」</b>：译法待决／冻结，本批只把词头改为中文在前，不改译名，不改拉丁词。</li>
<li><b>B05 范围</b>（第 1017 行起）：不在本批改。遗留见第四节，不另立新的 P- 号。</li>
<li>本半章未出现须按已决全书用语改写的「游方僧」「摩诃善见王」「思考者」「污染」或「爱、慢、见」短称。</li>
</ul>
</section>'''

pend = f'''<section><h2>四、待决事项与已决登记</h2>
<h3>仍开放</h3>
<table>
<tr><th>编号</th><th>说明与建议</th></tr>
<tr><td><b>P-003</b></td><td>
<p>位置：<code>dependent-origination.md</code> 约第 1822 行。现文以英语 me、mine（或 I、mine）解释图／表中渴爱、我慢、见解三类执着。按 RT16-2 只登记、不直接写入正文。本批仍开放，<b>推荐建议 A，未写入正文</b>。</p>
<p>法义依据：etaṁ mama＝「这是我的／我所」→渴爱（taṇhā）；eso'ham asmi＝「我是／我就是这个」→我慢（māna）；eso me attā＝「这是我的自我」→见解（diṭṭhi）。</p>
<p><b>建议 A</b>（推荐，写入时请整段替换）：{esc(REC_A)}</p>
<p><b>建议 B</b>（更贴近用户原稿，仍补正见解、不列「我比自己如何」）：{esc(REC_B)}</p>
</td></tr>
</table>
<p>B04 上半扫描：除 L477 属于讨论英译本身外，未发现须新立 P- 号的英文解释词候选。无 P-004。</p>
<h3>推迟到 B05（不新立待决号）</h3>
<ul>
<li>「社区」其余六处，均在第 1017 行之后：L1362、L1370、L1418、L1489、L1491、L1493。本批只改了上半的 L832。</li>
<li>论名括注格式：L1039 宿作因论（pubbekatahetu-vāda；pubbekata-vāda）；L1041 神意因论（issaranimmānahetu-vāda；issaranimmita-vāda）；L1043 无因无缘论（或偶然论；ahetu-apaccaya-vāda；ahetu-vāda）。括注内含别称或中文说明，留给 B05 按 R12-6 处理。</li>
<li>B05 范围内其余「佛教」、业的分类表等，随下半章处理。</li>
</ul>
<h3>已决（不再重新打开）</h3>
<p>P-001、P-002、D-B01-4（已废止原决定）以及 t15u／t16u 已决各项仍有效，详见 <code>_buddhadhamma/reader-kit/pending-items.md</code>。本批未改这些已决记录。</p>
</section>'''

n2sec = '''<section><h2>五、N 校第二遍（亦即第 N 次）</h2>
<p>范围锁定第一遍 5 处（<code>f610b4f</code>→<code>aace233</code>）及必要上下文：「可以从许多不同的层面来解释业」；「三个四项的组别」；「一词的字面意思」；「重点在于心的内部运作」；「生活在知识和技能不被他人欣赏的土地或群体中」。不扩大到 L406。</p>
<p>5 处均已顺畅，<b>0 条、0 处</b>（二次翻译腔 0）。未改书稿，无新提交，无 N2 对照段。因此结束 N 校。</p>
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
n1a = arts(A1, APP, N1C)
allA = A0 + A1
ab = arts(allA, BASE, BOOK)
print('arts', 'N1', len(n1a), 'all', len(ab), flush=True)

doc = (
    f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
    f'<title>m-review-reader-B04 润色对照</title><style>{style}</style></head><body>'
    + summary + quotes + rules + keep + pend + n2sec
    + f'<section><h2>六、N 校第一遍单独对照（{APP} → {N1C}，{len(n1a)} 段，{len(A1)} 条）</h2></section>' + ''.join(n1a)
    + f'<section><h2>七、全部逐段对照（{BASE} → {BOOK}，{len(ab)} 段；应用轮与 N1 合并，改后为终稿）</h2></section>' + ''.join(ab)
    + '</body></html>'
)
open(OUT, 'w', encoding='utf-8').write(doc)
print('ok', os.path.getsize(OUT))
