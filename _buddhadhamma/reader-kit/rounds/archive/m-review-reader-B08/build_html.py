#!/usr/bin/env python3
import sys, subprocess, html, json, collections, os
sys.path.insert(0, '/workspace/true-dhamma/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/true-dhamma'
BASE = 'd8f0d00'      # pre-application (B07 delivery HEAD)
APP  = '16df302'      # after application
N1C  = '95ec7ad'      # after N1 / book HEAD (N2 made 0 edits)
BOOK = N1C
OUT = sys.argv[1]
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'

esc = html.escape
KIT = '/workspace/true-dhamma/_buddhadhamma/reader-kit/rounds'
A0 = json.load(open(f'{KIT}/m-review-reader-B08/applied.json'))
A1 = json.load(open(f'{KIT}/m-review-reader-B08-N1/applied.json'))
PROMPT = open(f'{KIT}/m-review-reader-B08/prompts.txt', encoding='utf-8').read()

PASS_LABEL = {'B08-p1': '应用轮', 'B08-N1': 'N校第一遍'}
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

summary = f'''<h1>《佛法》读者润色 · B08 应用轮、N 校与交付</h1>
<section>
<p>分支 <code>m-review-reader-B08</code>：基线 <code>{BASE}</code> → 应用轮 <code>{APP}</code> → N 校第一遍 <code>{N1C}</code>。N 校第二遍 0 条，无新提交；第二遍已用完整 reader 规范，因此亦即第 N 次，书稿仍为 <code>{BOOK}</code>。本交付套件同步提交：<code>{SYNC}</code>。全部本地提交，未推送。没有开始 B09。未把 P-003 或其他英文替换待决项写入正文。B07 范围（第 1–1145 行）本批未改。</p>
<p><b>应用轮 {len(A0)} 条、{n0} 处</b>（用词 20，行文 11，格式 72），共 94 行。范围：<code>awakened-beings.md</code> 第 1146 行起至文末（第七章：觉悟者，下半；含附录约 L1986 起、脚注约 L2250 起）。</p>
<p><b>N 校第一遍 {len(A1)} 条、{n1} 处</b>（{cats(c1)}）。范围锁定应用轮已改处。</p>
<p><b>N 校第二遍 0 条、0 处</b>（二次翻译腔 0）。按完整 reader 规范复核第一遍 5 处，全部保持不动，故结束 N 校（第 2 次即第 N 次，N=2＜5）。</p>
<p>校验（书稿 <code>{BOOK}</code>，相对基线 <code>{BASE}</code>）：Kramdown 0 警告；脚注 2120/2120；AIPali 3300；内链 4325；硬换行 1540；列表项 2485，均未变。latin-allow 本批无新增。仅 <code>awakened-beings.md</code> 书稿有改（且仅 L1146 起）；DOM 骨架与基线及应用轮 <code>{APP}</code> 相同。wenyan_scan：应用轮 3 处候选（「亦收入」「即“次生词”」「其校长」）判定可接受；N1 扫描无新增文言候选。列表词头：HEAD=0，MIX=0（B07 移交的附录四 MIX 已在本批统一）。佛法／佛教计数只报告不强制：本段范围佛教 27→17、佛法 12→22；全书该文件佛教 40→30、佛法 37→47；哲学 1（L693，在 B07 范围）未变。</p>
</section>
<details><summary>用户原始 prompt（B08 应用轮、N 校与交付；默认收起）</summary>
<pre class="prompt">{esc(PROMPT)}</pre>
</details>'''

quotes = '<section><h2>一、照录用户要求：未直接采用、部分采纳，以及已照做的要点</h2>'
quotes += '<p>本批没有否定用户意见的条目。下列事项均按用户给出的规范处理：有的明确不改或只改该改的部分。先列这些「不改／部分处理」并照录相关原文，再列已落实的要点。</p>'
quotes += '<h3>按规范不改，或部分处理（照录原文）</h3>'

quotes += rej(
    '「目标」case by case',
    '逐处判断，不一律改写。L1148「达到目标」（EN “reached the goal”，完成训练后的目标）保留。L1254／1256 经文「终点、顶点、果报、最终目标」不改。L1486「人生的目标」、L1494「整个佛教界的目标」（EN “the Buddhist community as a whole”）、L1801「带着目标来持守」、L1826「特定社群的目标」、L1830「最高目标」、L1898「修行层次的目标」、L1915／1926／1930「最高目标」、L1932「有效目标」、L2039「达到目标的修行」均保留「目标」。仅 L1847 EN “the goal of Buddhism” 改为「佛法的目标」。本段没有改成「证悟道果涅槃」。'
)

quotes += rej(
    '缘起支 vs 因素 conservatively',
    '宁欠勿过。本段「因素」为修行品质、外在因素、正见因素等，不是十二缘起支，一律不改（含脚注 L2733「缘起中的因素」）。'
)

quotes += rej(
    '社群 vs 群体 by context … 3 社区 related to 须陀洹 at L1396, L1521, L1832',
    '三处均按语境改为「社群」：L1396 EN “helping their community and the Buddhist religion”（「佛教」指宗教本身，保留）；L1521 “for the benefit of the community”；L1832 “peace and harmony within a community”。同段另两处 EN 亦作 community：L1820 “virtuous or ideal community”、L1826 “Certain communities / that specific community” 原作「群体」，一并改为「社群」。非投生处「群体」。L1852 已是「社群」，不改。本段「社区」已清零。'
)

quotes += rej(
    'RT16-2 do not yourself replace English explanation words—register as pending with unique ID and a recommended version',
    '本批未发现须新立编号的英文解释词待决项，也未自行替换。P-003 仍开放，正文未动。无 P-004。'
)

quotes += rej(
    'Leave P-003 and any previously pending English-replacement items untouched in the book.',
    '均按此保留。P-003（缘起章约第 1822 行 me／mine 一段）建议稿 A／B 仍见第四节，未写入正文。本批无新的待决事项。'
)

quotes += rej(
    'Do not re-edit B07’s L1–1145 … Do not start B09.',
    '第 1–1145 行一字未改。没有开始 B09。'
)

quotes += '<h3>已按用户决定落实的要点（不是否定）</h3>'
quotes += '<ul>'
quotes += '<li>范围：<code>awakened-beings.md</code> 第 1146 行起至文末，含附录与脚注，与 PROJECT-PLAN 一致。</li>'
quotes += '<li>B07 移交的附录四列表 MIX（L2053+、L2063+）已统一句式；附录六上首弟子名单 47 条统作「中文（巴利）：说明」。扫描 HEAD=0、MIX=0。</li>'
quotes += '<li>R13-1：教法、教义、修行体系、戒行、目标、道路、提倡智慧等处「佛教」改为「佛法」（本段 27→17、12→22；全书该文件 40→30、37→47）。保留项见第三节。</li>'
quotes += '<li>规则 31：正文及脚注 11 处作者口吻改为无人称。经文中的「我」不改。</li>'
quotes += '<li>已决「四大种」：L2097 经文「我们由四大元素组成」、L1699「由四大构成」改为「四大种」。</li>'
quotes += '<li>3 处「灵修」改为「精神修行／修行方式」。本段已是「逼迫」，无「压力」需改。</li>'
quotes += '<li>R12-6／列表词头：L1156 与同列统一冒号；六和敬、五种悭吝词头统一；「参见附注」等说明移出巴利括注（N1 再修 L1494、L1501、L2292 的夹注位置）。L2033 中文斜线改为「或」。</li>'
quotes += '<li>t17u 打包约定已在 B07 写入规范；本交付按 <code>git archive &lt;commit&gt; _buddhadhamma</code> 打包。P-003 不写入正文。只用用户资料包，不上网，只改文字，不改图。</li>'
quotes += '</ul></section>'

rules = '''<section><h2>二、规范变更（本次交付）</h2>
<h3>本批规范增量清单</h3>
<p>见 <code>reader-kit/rounds/m-review-reader-B08/increment.md</code>。本批主要是把既有全部规范应用到觉悟者章下半及附录、脚注，并落实 B07 移交的「社区」、附录 MIX。没有新增独立规则编号，也没有改 <code>reader-style-guide.md</code>、<code>reader-workflow.md</code> 或 <code>glossary-final.csv</code>。t17u 打包约定已在 B07 写入，本交付按该约定执行，不另立新条。</p>
<ul>
<li>R13-1 使本章本段「佛教」27→17、「佛法」12→22（全书该文件 40→30／37→47；哲学 1 未变）。保留项见第三节。</li>
<li>已决「四大种」落到本段经文与相关表述。</li>
<li>RT15-2、RT16-1 按语境逐处判断，见第一节。</li>
</ul>
<h3>latin-allow.json 与词表</h3>
<p>词表无本批新增或修改条目。latin-allow 本批无新增：未增加拉丁词；附录六只是把已有巴利从说明括注改入「中文（巴利）：」结构，逐行拉丁词次数未变。</p>
<h3>PROJECT-PLAN</h3>
<p>仅更新文首状态行，标明 B08 已完成、本交付不启动 B09；不改批次表或设计说明。pending-items 中 P-003 仍为开放，正文建议稿未动。</p>
</section>'''

keep = '''<section><h2>三、不改／暂不改（缘由）</h2>
<ul>
<li><b>P-003</b>（缘起章 me／mine 一段）及既有英文替换待决项：按 RT16-2 与派工要求，不自行写入正文。建议稿见第四节。</li>
<li><b>B07 范围</b>：第 1–1145 行本批不回溯改写。</li>
<li><b>「目标」</b>：L1148「达到目标」、经文套语、L1494「佛教界的目标」等保留，见第一节。仅 L1847 改「佛法的目标」。</li>
<li><b>一般「因素」</b>：修行品质、外在因素、正见因素及脚注 L2733「缘起中的因素」不动。</li>
<li><b>「佛教」保留</b>（本段 17 处）：L1396 社群和佛教（EN “the Buddhist religion”）；L1398 佛教寺院；L1494 佛教界（EN “the Buddhist community”）；L1837 在家佛教徒；L1930 佛教弟子、佛教徒；L1993 非佛教、佛教徒；L1997／L2001 佛教徒；L2019 非佛教徒；L2047 佛教弟子（两处）；L2373 符合佛教原则、在佛教中（与婆罗门教对举）；L3000 将佛教视为悲观的宗教；L3156 佛教之外的所有学说。</li>
<li><b>行／行蕴／造作、染污、游方者、渴爱／我慢／见解</b>：本段用法已符合词表，不整批改写。执取／执着、修习／修行亦不整批转换。</li>
<li><b>规则 27</b>：本段已是「逼迫」（L1317、L1813），无「压力」需改。</li>
<li>经文中佛陀或比丘的「我」不改。L2097「我们由四大种组成」为经文包容性「我们」，不改。</li>
<li>本段专名首次括注多已齐全，本批不新增拉丁词。L1422 六和敬第 4 项无额外说明，保持「中文（巴利）」加脚注，不补译。</li>
</ul>
</section>'''

pend = f'''<section><h2>四、待决事项与已决登记</h2>
<h3>仍开放</h3>
<table>
<tr><th>编号</th><th>说明与建议</th></tr>
<tr><td><b>P-003</b></td><td>
<p>缘起章 me／mine 一段（勿自行替换；请用户手改）。位置：<code>dependent-origination.md</code> 约第 1822 行。现文以英语 me、mine（或 I、mine）解释图／表中渴爱、我慢、见解三类执着。用户起草了一份中文法义稿，要求在法义完全正确的前提下，从中文语境和读者习惯出发替换不必要的英文词；本条按 RT16-2 只登记、不直接写入正文。</p>
<p>法义依据：etaṁ mama＝「这是我的／我所」→渴爱（taṇhā）；eso'ham asmi＝「我是／我就是这个」→我慢（māna）；eso me attā＝「这是我的自我」→见解（diṭṭhi）。</p>
<p>对用户草稿的斟酌：只补出「我是」并说它能表达「我慢和见解的完整含义」，会把见解说窄了。见解需要「这是我的自我」，不是单靠「我是」。「我是什么」「我不是什么」有经证。「我比他如何」是我慢的高／等／下比较。「我比自己如何」不是标准我慢分类，建议不列为已证表述。应保持三分，同时说明我慢比骄傲、自卑、攀比更广。「我所（即“我的”）」只用一个「即」，符合 RB02-1。「图中」或「表中」均可。</p>
<p><b>建议 A</b>（推荐，写入时请整段替换）：{esc(REC_A)}</p>
<p><b>建议 B</b>（更贴近用户原稿，仍补正见解、不列「我比自己如何」）：{esc(REC_B)}</p>
</td></tr>
</table>
<p>B08 扫描：未发现须新立 P- 号的英文解释词候选。无 P-004。本批没有新的待决事项。B07 移交的 3 处「社区」、附录列表 MIX、附录与脚注均已在本批处理，不另留待 B09。</p>
<h3>已决（不再重新打开）</h3>
<p>P-001、P-002、D-B01-4（已废止原决定）以及 t15u／t16u／B04／B05／B06／B07 已决各项仍有效，详见 <code>_buddhadhamma/reader-kit/pending-items.md</code>。本批未改这些已决记录。</p>
</section>'''

n2sec = '''<section><h2>五、N 校第二遍（亦即第 N 次）</h2>
<p>范围锁定第一遍 5 处（<code>16df302</code>→<code>95ec7ad</code>）及必要上下文：L1494「随法行者……——参见附注 7.5……——他们的成员」；L1501「贤善凡夫」（独立中文括注参见）与「具足美好品质」「多闻圣弟子」并列；L1932「佛法修行者的一个有效目标」；L2059 同列「心想「…」」；L2292 语源公式破折号夹注「“次生词”后缀」。</p>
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
    f'<title>m-review-reader-B08 润色对照</title><style>{style}</style></head><body>'
    + summary + quotes + rules + keep + pend + n2sec
    + f'<section><h2>六、N 校第一遍单独对照（{APP} → {N1C}，{len(n1a)} 段，{len(A1)} 条）</h2></section>' + ''.join(n1a)
    + f'<section><h2>七、全部逐段对照（{BASE} → {BOOK}，{len(ab)} 段；应用轮与 N1 合并，改后为终稿）</h2></section>' + ''.join(ab)
    + '</body></html>'
)
open(OUT, 'w', encoding='utf-8').write(doc)
print('ok', os.path.getsize(OUT))
