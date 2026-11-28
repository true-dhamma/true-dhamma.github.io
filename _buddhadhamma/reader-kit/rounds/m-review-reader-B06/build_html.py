#!/usr/bin/env python3
import sys, subprocess, html, json, collections, os
sys.path.insert(0, '/workspace/true-dhamma/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/true-dhamma'
BASE = 'f450128'      # pre-application (B05 delivery HEAD)
APP  = '599fcef'      # after application
N1C  = '2e22277'      # after N1 / book HEAD (N2 made 0 edits)
BOOK = N1C
OUT = sys.argv[1]
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'

esc = html.escape
KIT = '/workspace/true-dhamma/_buddhadhamma/reader-kit/rounds'
A0 = json.load(open(f'{KIT}/m-review-reader-B06/applied.json'))
A1 = json.load(open(f'{KIT}/m-review-reader-B06-N1/applied.json'))
PROMPT = open(f'{KIT}/m-review-reader-B06/prompts.txt', encoding='utf-8').read()

PASS_LABEL = {'B06-p1': '应用轮', 'B06-N1': 'N校第一遍'}
CAT_ZH = {
    '行文': '行文', '格式': '格式', '用词': '用词', '括注': '括注', '列表': '列表',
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

summary = f'''<h1>《佛法》读者润色 · B06 应用轮、N 校与交付</h1>
<section>
<p>分支 <code>m-review-reader-B06</code>：基线 <code>{BASE}</code> → 应用轮 <code>{APP}</code> → N 校第一遍 <code>{N1C}</code>。N 校第二遍 0 条，无新提交；第二遍已用完整 reader 规范，因此亦即第 N 次，书稿仍为 <code>{BOOK}</code>。本交付套件同步提交：<code>{SYNC}</code>。全部本地提交，未推送。没有开始 B07。未把 P-003 或其他英文替换待决项写入正文。</p>
<p><b>应用轮 {len(A0)} 条、{n0} 处</b>（用词 28 条／32 处，其中「四大种」1 条含 5 处；格式 29；行文 1）。范围：<code>nibbana-supreme-peace.md</code> 全章（第六章：涅槃：至上寂静）。</p>
<p><b>N 校第一遍 {len(A1)} 条、{n1} 处</b>（{cats(c1)}；二次翻译腔 0）。范围锁定应用轮已改处。</p>
<p><b>N 校第二遍 0 条、0 处</b>（二次翻译腔 0）。按完整 reader 规范复核第一遍 6 处，全部保持不动，故结束 N 校（第 2 次即第 N 次，N=2＜5）。</p>
<p>校验（书稿 <code>{BOOK}</code>，相对基线 <code>{BASE}</code>）：Kramdown 0 警告；脚注 2120/2120；AIPali 3300；内链 4325；硬换行 1540；列表项 2485，均未变。本批无 latin-allow 新增。仅 <code>nibbana-supreme-peace.md</code> 书稿有改；DOM 骨架与基线相同。wenyan_scan：应用轮若干「即／亦即／则」为候选，其中 L210「若干则」、L208 三连「亦即」、L426「亦即有爱」已由 N 校第一遍改写；其余「即／亦即」为 R12-6 外移后的同位说明，判定可接受。佛法／佛教计数只报告不强制：佛教 31→10，佛法 14→35；哲学 4 未变。</p>
</section>
<details><summary>用户原始 prompt（B06 应用轮、N 校与交付；默认收起）</summary>
<pre class="prompt">{esc(PROMPT)}</pre>
</details>'''

quotes = '<section><h2>一、照录用户要求：未直接采用、部分采纳，以及已照做的要点</h2>'
quotes += '<p>本批没有否定用户意见的条目。下列事项均按用户给出的规范处理：有的明确不改或只改该改的部分。先列这些「不改／部分处理」并照录相关原文，再列已落实的要点。</p>'
quotes += '<h3>按规范不改，或部分处理（照录原文）</h3>'

quotes += rej(
    '「目标」case by case including 证悟道果涅槃 vs 终点',
    '逐处判断，不一律改写。L389 清迈之喻泰文为 จุดหมายของการเดินทาง、EN the goal of the journey，按路径隐喻改为「旅程的终点」。L697「涅槃，佛教的最高目标」只把「佛教」改为「佛法」（R13-1 明例「佛法的最高目标」；EN the highest goal of Buddhism），<b>不</b>改为「证悟道果涅槃」，因为主语已经是涅槃，再改会同义反复。L699 经文套语「梵行的最高目标」「达到那个目标」不改（与 B05 经文套语处理相同）。L797「终极目标／究竟目标」、L835「最高的精神目标」、词表 L377 pariyosāna「究竟；目标」均保留。'
)

quotes += rej(
    '缘起支 vs 因素 conservatively',
    '宁欠勿过。只把 L137「随后的因素」（EN subsequent factors，渴爱之后的取、有、生等）改为「随后的缘起支」。L109「主要元素」（EN principal elements，经文抽出的环节，非法数）改为「主要环节」，不改为「缘起支」。L64「关键因素」、L490「区分因素」（upādi 的区分标记）、L1447「对治精神因素」均不改。'
)

quotes += rej(
    '社群 vs 群体 by context',
    'L387 同一段上文已用「社群」，后一处原作「群体」。泰文前后皆为 ชุมชน，改为「社群」。与 B04 投生处「土地或群体」不同，不盲改。'
)

quotes += rej(
    'RT16-2 do not yourself replace English explanation words—register as pending with unique ID and a recommended version',
    '本批未发现须新立编号的英文解释词待决项，也未自行替换。附注 6.1 讨论 dukkha 的多种英文译法（包括 stress「压力」），属讨论英译本身，不登记、不改其中的「压力」。P-003 仍开放，正文未动。无 P-004。'
)

quotes += rej(
    'Leave L1279 quote from the 安乐 chapter, footnote 6.1 on stress, 常见论／断见 distinctions, and kevala（梵文：kaivalya） as they were left.',
    '均按此保留。L1279 译者注引《安乐》章「佛教的最高目标——涅槃」，该章尚未润色，引文暂留，记到安乐批次（B12／B13）处理，不新立 P 号。L899–994 常见论／断灭论与常见／断见已按 vāda／diṭṭhi 分开，本批不改。L1309 kevala（梵文：kaivalya）按 RT15-10 不拆。'
)

quotes += rej(
    'L391 visuddhi／santi repeated brackets kept to preserve Latin token count',
    '应用轮把行文改为中文在前后，若后文不再括注，该行 visuddhi、santi 会各少一次，违反 latin_per_line。故后文「清净（visuddhi）是洁净……寂静（santi）是……」重复括注，以保持该行拉丁词次数。N1 只补「是洁净」，不删这些括注。'
)

quotes += '<h3>已按用户决定落实的要点（不是否定）</h3>'
quotes += '<ul>'
quotes += '<li>范围：<code>nibbana-supreme-peace.md</code> 全章，与 PROJECT-PLAN 一致。</li>'
quotes += '<li>规则 27：L40、L42 苦相「固有的压力」改为「固有的逼迫」；与后文已有的「苦的逼迫」一致。附注 6.1 讨论英译 stress 的「压力」不改。</li>'
quotes += '<li>B02 已决「四大种」落到本章：5 处「四大元素」及 Ud 引文「地、水、火、风元素」统作「四大种」（泰文 มหาภูต ๔）。</li>'
quotes += '<li>R13-1：教法、目标、术语、无我教说等处「佛教」改为「佛法」（佛教 31→10，佛法 14→35）。L210 泰文 ถือพุทธธรรมอย่างเป็นปรัชญา，改「佛法」并保留「哲学」。</li>'
quotes += '<li>规则 31：L210、L446、L660 去掉英译第一人称。N1 把 L210「择要列出若干则」改回「下面列出了一些精选」，只去「我」、不添文言。</li>'
quotes += '<li>R12-6／规则 17–19：行文巴利改中文在前，括注说明外移，斜线并列改为顿号或「或」。L215 起按巴利字母排的别名表依规则 22 保持巴利在前。</li>'
quotes += '<li>P-003 及此前待决英译替换项一律不写入正文。只用用户资料包，不上网，只改文字，不改图。</li>'
quotes += '</ul></section>'

rules = '''<section><h2>二、规范变更（本次交付）</h2>
<h3>本批规范增量清单</h3>
<p>见 <code>reader-kit/rounds/m-review-reader-B06/increment.md</code>。本批主要是把既有全部规范应用到涅槃章，并落实 B02 已决的「四大种」。没有新增独立规则编号，也没有改 <code>reader-style-guide.md</code>、<code>reader-workflow.md</code> 或 <code>glossary-final.csv</code>。</p>
<ul>
<li>B02「四大种」（mahābhūta）应用到本章，取代「四大元素」。</li>
<li>R13-1 使本章「佛教」31→10、「佛法」14→35（哲学 4 未变）。保留项见第三节。</li>
<li>RT15-2、RT16-1 按语境逐处判断，见第一节。</li>
</ul>
<h3>latin-allow.json 与词表</h3>
<p>词表无本批新增或修改条目。latin-allow 本批无新增：未增加拉丁词；L391 重复括注 visuddhi／santi，仅保持该行原有次数。</p>
<h3>PROJECT-PLAN</h3>
<p>仅更新文首状态行，标明 B06 已完成、本交付不启动 B07；不改批次表或设计说明。</p>
</section>'''

keep = '''<section><h2>三、不改／暂不改（缘由）</h2>
<ul>
<li><b>P-003</b>（缘起章 me／mine 一段）及既有英文替换待决项：按 RT16-2 与派工要求，不自行写入正文。建议稿见第四节。</li>
<li><b>L1279</b> 译者注所引《安乐》章「最终，佛教的最高目标——涅槃——被描述为一种安乐……」：引文暂留， deferred 到安乐批次，不新立 P 号。</li>
<li><b>附注 6.1</b> 讨论英译 stress 等的「压力」：讨论英译本身，不改。</li>
<li><b>L699</b> 经文套语「梵行的最高目标」不改。L797、L835、L377 的「目标」保留。见第一节。</li>
<li><b>一般「因素」</b>：L64「关键因素」、L490「区分因素」、L1447「对治精神因素」不动。见第一节。</li>
<li><b>「佛教」保留</b>：L563 佛教四大圣地（圣地／制度）；L623 佛教修学者；L674 佛教圈；L691 当代佛教徒；L875 与宣扬灵魂或上帝的宗教对举（两处）；L879「在佛教中」（紧接宗教比较段）；L895 早期佛教（史期）；L1309 佛教《巴利三藏》（对举耆那教）。L1279 见上。</li>
<li><b>L1309 kevala（梵文：kaivalya）</b>：RT15-10，不拆。</li>
<li><b>L215 起涅槃别名表</b>：按巴利字母排列的专门术语表，依规则 22 保持巴利在前。</li>
<li><b>L899–994 常见论／断灭论与常见／断见</b>：已按 vāda／diṭṭhi 分开，不改。</li>
<li><b>执取／执着</b>：大体符合词表（upādāna 作执取，一般 attachment 作执着），不整批改写。</li>
<li><b>L391 重复括注</b>：为保持该行拉丁词次数，见第一节。</li>
<li>本章已用「游方者」「染污」；无「社区」「游方僧」「摩诃善见王」。章内专名首次括注本已齐全，本批不新增拉丁词。</li>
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
<p>B06 扫描：未发现须新立 P- 号的英文解释词候选。无 P-004。本批没有新的待决事项。L1279《安乐》章引文不另立 P 号，记到该章批次处理。</p>
<h3>已决（不再重新打开）</h3>
<p>P-001、P-002、D-B01-4（已废止原决定）以及 t15u／t16u／B04／B05 已决各项仍有效，详见 <code>_buddhadhamma/reader-kit/pending-items.md</code>。本批未改这些已决记录。B02「四大种」已在本批落实。</p>
</section>'''

n2sec = '''<section><h2>五、N 校第二遍（亦即第 N 次）</h2>
<p>范围锁定第一遍 6 处（<code>599fcef</code>→<code>2e22277</code>）及必要上下文：L208 直接同位、无三连「亦即」；L210「下面列出了一些精选」；L391「是洁净」；L426「喜悦——有爱」；L548「相同」前逗号；L1381「简称灭尽定」破折号夹注。</p>
<p>6 处均已顺畅，<b>0 条、0 处</b>（二次翻译腔 0）。未改书稿，无新提交，无 N2 对照段。因此结束 N 校。</p>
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
    f'<title>m-review-reader-B06 润色对照</title><style>{style}</style></head><body>'
    + summary + quotes + rules + keep + pend + n2sec
    + f'<section><h2>六、N 校第一遍单独对照（{APP} → {N1C}，{len(n1a)} 段，{len(A1)} 条）</h2></section>' + ''.join(n1a)
    + f'<section><h2>七、全部逐段对照（{BASE} → {BOOK}，{len(ab)} 段；应用轮与 N1 合并，改后为终稿）</h2></section>' + ''.join(ab)
    + '</body></html>'
)
open(OUT, 'w', encoding='utf-8').write(doc)
print('ok', os.path.getsize(OUT))
