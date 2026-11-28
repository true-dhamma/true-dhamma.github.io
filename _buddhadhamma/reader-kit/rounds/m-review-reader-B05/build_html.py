#!/usr/bin/env python3
import sys, subprocess, html, json, collections, os
sys.path.insert(0, '/workspace/true-dhamma/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/true-dhamma'
BASE = 'a097ca2'      # pre-application (B04 delivery HEAD)
APP  = '36080c4'      # after application
N1C  = '0b7aae4'      # after N1 / book HEAD (N2 made 0 edits)
BOOK = N1C
OUT = sys.argv[1]
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'

esc = html.escape
KIT = '/workspace/true-dhamma/_buddhadhamma/reader-kit/rounds'
A0 = json.load(open(f'{KIT}/m-review-reader-B05/applied.json'))
A1 = json.load(open(f'{KIT}/m-review-reader-B05-N1/applied.json'))
PROMPT = open(f'{KIT}/m-review-reader-B05/prompts.txt', encoding='utf-8').read()

PASS_LABEL = {'B05-p1': '应用轮', 'B05-N1': 'N校第一遍'}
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

summary = f'''<h1>《佛法》读者润色 · B05 应用轮、N 校与交付</h1>
<section>
<p>分支 <code>m-review-reader-B05</code>：基线 <code>{BASE}</code> → 应用轮 <code>{APP}</code> → N 校第一遍 <code>{N1C}</code>。N 校第二遍 0 条，无新提交；第二遍已用完整 reader 规范，因此亦即第 N 次，书稿仍为 <code>{BOOK}</code>。本交付套件同步提交：<code>{SYNC}</code>。全部本地提交，未推送。没有开始 B06。未把 P-003 或其他英文替换待决项写入正文。B04 范围（第 1–1016 行）未回改。</p>
<p><b>应用轮 {len(A0)} 条、{n0} 处</b>（{cats(c0)}）。范围：<code>law-of-kamma.md</code> 第 1017 行至章末。</p>
<p><b>N 校第一遍 {len(A1)} 条、{n1} 处</b>（{cats(c1)}；二次翻译腔 0）。范围锁定应用轮已改处。</p>
<p><b>N 校第二遍 0 条、0 处</b>（二次翻译腔 0）。按完整 reader 规范复核第一遍 3 处，全部保持不动，故结束 N 校（第 2 次即第 N 次，N=2＜5）。</p>
<p>校验（书稿 <code>{BOOK}</code>，相对基线 <code>{BASE}</code>）：Kramdown 0 警告；脚注 2120/2120；AIPali 3300；内链 4325；硬换行 1540；列表项 2485，均未变。latin-allow 本批新增 L1581：Sāriputta。仅 <code>law-of-kamma.md</code> 书稿有改，且仅在第 1017 行起；DOM 骨架与基线相同。wenyan_scan：应用轮 L1067 新增「即」、L1917「亦即」替换原有「即」，均判定可接受；N 校第一遍已改写这两处行文，扫描无新增文言。佛法／佛教计数只报告不强制：佛教 35→33，佛法 27→26（L1037、L1167、L1173 的用词调整）。</p>
</section>
<details><summary>用户原始 prompt（B05 应用轮、N 校与交付；默认收起）</summary>
<pre class="prompt">{esc(PROMPT)}</pre>
</details>'''

quotes = '<section><h2>一、照录用户要求：未直接采用、部分采纳，以及已照做的要点</h2>'
quotes += '<p>本批没有否定用户意见的条目。下列事项均按用户给出的规范处理：有的明确不改或只改该改的部分。先列这些「不改／部分处理」并照录相关原文，再列已落实的要点。</p>'
quotes += '<h3>按规范不改，或部分处理（照录原文）</h3>'

quotes += rej(
    'Known B04 leftovers to handle in this half: 「社区」 at L1362, 1370, 1418, 1489, 1491, 1493 (B04 changed L832 to 「群体」—judge each in context, do not blind-replace)',
    '六处均按语境改为「社群」，不盲改为「群体」。B04 L832 是投生处／趣的「土地或群体」；本半章是共业与社会规范语境（EN community / communities and societies，TH ชุมชน、กลุ่มชน）。与后文已有的「社群和谐」一致。章内已无「社区」。'
)

quotes += rej(
    '论名括注 at L1039, 1041, 1043 (brackets contain alternate titles or Chinese explanations—apply R12-6 carefully)',
    '只改 L1043：把「或偶然论」移出括注，写作「无因无缘论（ahetu-apaccaya-vāda；ahetu-vāda）：或称偶然论，认为……」。L1039 宿作因论（pubbekatahetu-vāda；pubbekata-vāda）、L1041 神意因论（issaranimmānahetu-vāda；issaranimmita-vāda）括注内已是两个巴利别称，本已合规，未改。附录 L1900、L1908 括注内的「或」同样去掉。'
)

quotes += rej(
    '行/行蕴/造作 must be read carefully',
    'L1023「身行、语行、意行（kāya-saṅkhāra、vacī-saṅkhāra、mano-saṅkhāra）」保持缘起／造作义，未改为行蕴。L1591「是谁在行造作之业」中的「行」是普通动词与「造作」叠用，改为「是谁在造作业」。'
)

quotes += rej(
    'R13-1',
    '逐处对照泰文。L1037 泰文只作「勿与业的原则（หลักกรรม）相混」，现稿「佛教业的教法」多余也不顺，改为「业的教法」。L1187 泰文对举 คำสอนในพระพุทธศาสนา 与 พุทธธรรม，现稿「佛教教义／更清楚地理解佛法」保留。L1196、L1381、L1400、L1477、L1587、L1591 等「佛教」对照 พระพุทธศาสนา，属教导、格言、僧伽、宗教整体或初学者，保留。'
)

quotes += rej(
    'RT15-2 「目标」不要一刀切。证悟的最高目标可酌改为「证悟道果涅槃」。',
    'L1173 EN 为 realization of the highest goal of Buddha-Dhamma，酌改为「与证悟道果涅槃之原则相符」。L1812 经文套语「证得最高目标」（attained to the highest goal）不改。'
)

quotes += rej(
    'RT16-1……「XX因素/XX元素」that actually refers to a numbered group may become e.g. 缘起支……宁欠勿过',
    '只把十二种业、十种受报分类里的「因素」改为「项」（L1958、L1987）。一般条件义的「因素」（如外部因素、辅助因素、心理因素、条件因素）不动，也不改为「缘起支」。'
)

quotes += rej(
    'RT16-2 (do not yourself replace English explanation words—register as pending with unique ID and a recommended version)',
    '本半章未发现须新立编号的英文解释词待决项，也未自行替换。P-003 仍开放，正文未动。无 P-004。'
)

quotes += '<h3>已按用户决定落实的要点（不是否定）</h3>'
quotes += '<ul>'
quotes += '<li>范围自第 1017 行「与业相关的其他事项」至章末；不回改 B04 的第 1–1016 行。</li>'
quotes += '<li>L1519「爱、慢和邪见」改为「渴爱、我慢和邪见」（EN craving, conceit, and wrong view；TH ตัณหา มานะ ทิฏฐิ）。「邪见」为复合词，保留。</li>'
quotes += '<li>L1051–1052 引用列表 1. 1. 1. 改为 1. 2. 3。</li>'
quotes += '<li>L1581 本章正文首次「舍利弗」补 Sāriputta（L381 仅在链接中），并当场登记 latin-allow。</li>'
quotes += '<li>L1229 欲（chanda）／善法欲／法欲改为中文在前；L1120 补救（paṭikamma）与节标题相应。</li>'
quotes += '<li>L1023「和/或」改为「或……（或两者）」；N1 再补「自身因素」，以免歧义。</li>'
quotes += '<li>P-003 及此前待决英译替换项一律不写入正文。只用用户资料包，不上网，只改文字，不改图。</li>'
quotes += '</ul></section>'

rules = '''<section><h2>二、规范变更（本次交付）</h2>
<h3>本批规范增量清单</h3>
<p>见 <code>reader-kit/rounds/m-review-reader-B05/increment.md</code>。本批主要是把既有全部规范应用到业章下半，并处理 B04 记下的遗留。没有新增独立规则编号，也没有改 <code>reader-style-guide.md</code>、<code>reader-workflow.md</code> 或 <code>glossary-final.csv</code>。</p>
<ul>
<li>「社区」在共业／社会规范语境作「社群」，与 B04 投生处「群体」分工，不盲改。</li>
<li>论名与附录分类括注按 R12-6 清理；L1039、L1041 已合规者不动。</li>
<li>十二种业、十种受报的「因素」改为「项」；一般「因素」不动。</li>
<li>L1173 按 RT15-2 酌改「证悟道果涅槃」；经文套语不改。</li>
</ul>
<h3>latin-allow.json 与词表</h3>
<p>词表无本批新增或修改条目。latin-allow 新增 1 条：</p>
<ul>
<li><code>law-of-kamma.md</code> 第 1581 行：before <code>Kakusandha</code>、<code>Konāgamana</code>、<code>Kassapa</code>，after 增收 <code>Sāriputta</code>。依据 RT15-8（本章正文首次出现「舍利弗」）。批准记录为「规范 RT15-8（专有名词首次括注）」。</li>
</ul>
<h3>PROJECT-PLAN</h3>
<p>仅更新文首状态行，标明 B05 已完成、本交付不启动 B06；不改批次表或设计说明。</p>
</section>'''

keep = '''<section><h2>三、不改／暂不改（缘由）</h2>
<ul>
<li><b>P-003</b>（缘起章 me／mine 一段）及既有英文替换待决项：按 RT16-2 与派工要求，不自行写入正文。建议稿见第四节。</li>
<li><b>B04 范围（第 1–1016 行）</b>：本批未回改。L534 词头检查误报仍在上半，本批不处理。</li>
<li><b>L1039、L1041 论名括注</b>：已是两个巴利别称，合规，未改。见第一节。</li>
<li><b>一般「因素」</b>：非法数分类项，不改为「支」或「项」。见第一节。</li>
<li><b>「佛教」</b>：除 L1037（泰文无「佛教」）及 L1167 去掉叠用外，其余对照泰文后保留。见第一节。</li>
<li><b>L1023 身行／语行／意行</b>：不是行蕴。见第一节。</li>
<li><b>L1812「证得最高目标」</b>：经文套语，不按 RT15-2 改写。见第一节。</li>
<li><b>L1023「按照因果法则进行」</b>：此处「进行」是展开／运作义，不是空洞的「加以／进行」，未改。</li>
<li><b>L1987 巴利在前的受报术语列举</b>：属专门讨论术语（规则 22），只改「十个因素／八个因素」为「十项／八项」，不改词头次序。</li>
<li>本半章未出现须按已决全书用语改写的「游方僧」「摩诃善见王」「思考者」；河水「污染」为物理义，保留。</li>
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
<p>B05 扫描：未发现须新立 P- 号的英文解释词候选。无 P-004。本批没有新的待决事项。</p>
<h3>已决（不再重新打开）</h3>
<p>P-001、P-002、D-B01-4（已废止原决定）以及 t15u／t16u／B04 已决各项仍有效，详见 <code>_buddhadhamma/reader-kit/pending-items.md</code>。本批未改这些已决记录。</p>
</section>'''

n2sec = '''<section><h2>五、N 校第二遍（亦即第 N 次）</h2>
<p>范围锁定第一遍 3 处（<code>36080c4</code>→<code>0b7aae4</code>）及必要上下文：「尼乾陀派（Nigaṇṭhā）所持，该派即耆那教徒」；「自身因素或外部因素（或两者）」；「存在领域（bhava），分类」。</p>
<p>3 处均已顺畅，<b>0 条、0 处</b>（二次翻译腔 0）。未改书稿，无新提交，无 N2 对照段。因此结束 N 校。</p>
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
    f'<title>m-review-reader-B05 润色对照</title><style>{style}</style></head><body>'
    + summary + quotes + rules + keep + pend + n2sec
    + f'<section><h2>六、N 校第一遍单独对照（{APP} → {N1C}，{len(n1a)} 段，{len(A1)} 条）</h2></section>' + ''.join(n1a)
    + f'<section><h2>七、全部逐段对照（{BASE} → {BOOK}，{len(ab)} 段；应用轮与 N1 合并，改后为终稿）</h2></section>' + ''.join(ab)
    + '</body></html>'
)
open(OUT, 'w', encoding='utf-8').write(doc)
print('ok', os.path.getsize(OUT))
