#!/usr/bin/env python3
import sys, subprocess, html, json, collections, os
sys.path.insert(0, '/workspace/true-dhamma/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/true-dhamma'
BASE = '781f59a'      # pre-application
T15U = '415d928'      # after application
N1C  = '5b1e708'      # after N1
N2C  = '59fc1ee'      # after N2 / book HEAD (N3 made 0 edits)
BOOK = N2C
OUT = sys.argv[1]
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'

esc = html.escape
KIT = '/workspace/true-dhamma/_buddhadhamma/reader-kit/rounds'
A0 = json.load(open(f'{KIT}/m-review-reader-fix-t15u/applied.json'))
A1 = json.load(open(f'{KIT}/m-review-reader-N1/applied.json'))
A2 = json.load(open(f'{KIT}/m-review-reader-N2/applied.json'))
PROMPT = open('/workspace/reader-work/m-review-reader-fix-t15u/pt15u.txt', encoding='utf-8').read()

PASS_LABEL = {'t15u': '应用轮', 'N1': 'N校第一遍', 'N2': 'N校第二遍'}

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
    return '、'.join(f'{k} {v}' for k, v in c.most_common())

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
                f'<li><b>{esc(e["id"])} · {esc(PASS_LABEL.get(e["pass"], e["pass"]))} · {esc(e["cat"])}</b>：'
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

def table(title, rows, heads, intro=''):
    body = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return (f'<section><h2>{esc(title)}</h2>{intro}'
            f'<table><tr>{"".join(f"<th>{esc(h)}</th>" for h in heads)}</tr>{body}</table></section>')

def rej(quote, body):
    return f'<div class="rej"><div class="q">{esc(quote)}</div><p>{body}</p></div>'

o0, n0 = occ(A0); c0 = collections.Counter(e['cat'] for e in A0)
o1, n1 = occ(A1); c1 = collections.Counter(e['cat'] for e in A1)
o2, n2 = occ(A2); c2 = collections.Counter(e['cat'] for e in A2)

summary = f'''<h1>《佛法》读者润色 · t15u 待决落实、人工复核与 N 校</h1>
<section>
<p>分支 <code>m-review-reader-fix-t15u</code>：基线 <code>{BASE}</code> → 应用轮 <code>{T15U}</code> → N 校第一遍 <code>{N1C}</code> → N 校第二遍 <code>{N2C}</code>。N 校第三遍 0 条，无新提交，书稿仍为 <code>{BOOK}</code>。本交付套件同步提交：<code>{SYNC}</code>。全部本地提交，未推送。没有开始 B04。未做未确认的 P-001 系统替换，P-002 仍只处理已点名处。</p>
<p><b>应用轮 {len(A0)} 条、{n0} 处</b>（条数：{cats(c0)}；处数：概念统一 63／87、人工复核 97／97、用词 13／24、体例 36／36、专名 4／4）。按批次：B00（三法印）38／45，B01 25／26，B02 45／47，B03 69／73，他章（全书统一所及）36／57。</p>
<p><b>N 校第一遍 {len(A1)} 条、{n1} 处</b>（{cats(c1)}；二次翻译腔 4）。范围锁定应用轮已改处。</p>
<p><b>N 校第二遍 {len(A2)} 条、{n2} 处</b>（{cats(c2)}；二次翻译腔 1）。按完整 reader 规范复核第一遍 17 处。</p>
<p><b>N 校第三遍 0 条、0 处</b>（二次翻译腔 0）。按完整规范复核第二遍 6 处，全部保持不动，故结束 N 校（N=3＜5）。</p>
<p>校验（书稿 <code>{BOOK}</code>，相对基线 <code>{BASE}</code>）：Kramdown 0 警告；脚注 2120/2120；AIPali 3300；内链 4325；硬换行 1540；列表项 2485，均未变。latin-allow 本轮新增 6 行（dhammaniyāmatā 两处；三弥提、舍利弗、阿难、摩诃善见王首次括注），frozen_check 0 违规。26 个改动书稿文件 DOM 骨架与基线相同。wenyan_scan 候选（游方者、得定者、列表体例中的「即」、经文「所感受的」、对照「则」等）均已人工判断，属已决用词或现代用法，不是新增文言。</p>
</section>
<details><summary>用户原始 prompt（t15u 待决决定、人工复核、流程更新，以及此前已生效的相关约束；默认收起）</summary>
<pre class="prompt">{esc(PROMPT)}</pre>
</details>'''

quotes = '<section><h2>一、照录用户要求：未按最先建议用词处理、部分采纳，以及已照做的要点</h2>'
quotes += '<p>下列「用户原文」均照录 t15u 条目，不改写。先列未按最先建议用词处理或部分采纳者，再列若干已照做的核对结果，避免与「否定」混淆。</p>'

quotes += '<h3>未按最先建议用词处理，或部分采纳</h3>'
quotes += rej(
'''再追溯这些问题的根源，然后深入探讨苦的原因、修行的最终目标，以及解决问题、实现目标的实际方法。
--再追溯这些问题的原因，然后深入探讨苦的根源、修行的最终目标
--目标这里可以用，但用 终点、目的地 是否更好？
--以及解决问题、实现目标的实际方法。--这句和前面不太顺，似乎又很浅层？''',
'<b>部分采纳，未对调「根源／原因」</b>：英译为 traces back to the source… deeper inspection of the causes of suffering… ultimate goal… practical methods；按英／泰顺序，对调「根源／原因」会与原文相反。已改为「源头／苦的起因／目的地／切实方法」。路径隐喻下的「目的地」按用户可选建议采纳，不是把全书「目标」一律换成「终点」。'
)
quotes += rej(
'''“知者”即佛陀，只是鼓励人们留意这一自然真理
--这个知者在泰语中是有独特的意思吧？所以是不是用觉悟者或者是什么的更合适？另外这个把那破折号改掉之后，这句话的意思好像是什么什么就是佛陀，反而不对？''',
'<b>未改作「觉悟者」，保留「知者」</b>：随喜文无泰文；英译 The One Who Knows, i.e. the Buddha。附录亦说明泰语ผู้รู้是特有称谓。同意用户所说，不宜读成简单等同，故用破折号标明「也就是佛陀」，而不用「觉悟者」替换。'
)
quotes += rej(
'''如今常有人问：佛教是宗教
--check TH看这里是 佛教 还是 佛法''',
'<b>核对后保留「佛教」</b>：此处泰文为พระพุทธศาสนา，英译 Buddhism，属宗教体制／身份义，不是 พุทธธรรม。按 R13-1，确指宗教时用「佛教」，故未改成「佛法」。'
)
quotes += rej(
'''但我至今没有找到简洁的替代词
--TH中用的是 我 还是 作者？''',
'<b>核对后保留「我」</b>：英译用第一人称 I，是作者口吻，不是编辑转述。未改成「作者」。'
)
quotes += rej(
'''L1911 正文写“不善根”，L1895 的公式里是“善根”，内容可能对不上。这批没改正文，请你核对。
1. 请你进行核对，然后根据核对后的结果进行修改：A 核对泰文／英文本节公式是否缺“不善根”一行，再决定是否改正文或公式；''',
'<b>核对后不改公式，只澄清正文</b>：泰文公式是กุศลมูล（善根）；注说第一项可空缺，或从อกุศลมูล（不善根）开始，且仅七种不善异熟心。英文公式写 Kusala-mūla，说明却写 unwholesome，内部不一致。因此保留公式「善根」，正文改为说明括号项可空缺，也可从不善根开始（仅七种不善异熟心）。N 校把前一分号改成了句号。'
)
quotes += rej(
'''按照佛法，女性和男性同样都能证得最高目标。
--目标 没错，改成 证悟道果涅槃 如何？
--其他全书的 目标，需要留意，酌情判断需不需要改。''',
'<b>部分采纳，未一刀切</b>：明确指证悟最高目标的几处改为「证悟道果涅槃」；路径隐喻下用「终点／目的地」；其余保留「目标」。已写入 RT15-2。'
)
quotes += rej(
'''- 中文译者前言（智宁居士）是译者本人的文字，不润色，有问题列入待决。
--这条规则去掉，这里也可以润色，解除限制''',
'<b>部分采纳</b>：已废除「不润色」规则，并按体例改了点名问题（如「美国译者罗宾·摩尔（Robin Philip Moore）」已合体例）。仍保持译者口吻，<b>未整篇重写</b>智宁居士前言。'
)
quotes += rej(
'''4. 从“中道教法与中道的关系”开始的附录，大部分在泰文第 12 章，不在第 4 章，这批主要靠英文核对。建议以后用包里的第 12 章泰文补核。
	1. OK，另外你认为需要补充核定的化，直接做就可以了''',
'<b>本轮未做附录第 12 章泰文全文对勘</b>：已允许直接补核（D-B03-4）。应用轮未发现必须立刻改写的互悖处，故未展开全文对勘，建议在第 12 章批次补。不是否定这条许可，而是本轮范围上暂搁。'
)

quotes += '<h3>已按用户决定或核对结果落实的要点（不是否定）</h3>'
quotes += rej(
'''帕·婆罗摩衮纳蓬
--就改回去吧，这个名字对中文读者来说实在匹配不上。''',
'<b>已照做</b>：随喜署名改回「巴育陀比丘（Phra Brahmagunabhorn，P. A. Payutto）」；传记里的正式僧衔列表未改。'
)
quotes += rej(
'''1. 训诫里的"你们要游行"：……是否全书改为"游化"？
	1. 改为“四方游化”，全书统一''',
'<b>已照做</b>：训诫统作「你们要四方游化」。不改园林往返、语源「游行」、冻结 URL。'
)
quotes += '<p>其余已决事项（尊者作者、花括号说明、正文「例如」改回、向涅槃流／倾／注、应修习法、得定者的智慧、游方者、渴爱／我慢／见解、染污、梵文格式、《如是语》、《苦蕴大经》《苦蕴小经》、dhammaniyāmatā、FN20 维持原文、标准偈不改得更白话、基金会年份不处理等）见第四节已决栏，以及应用轮逐段对照。</p>'
quotes += '</section>'

rules = '''<section><h2>二、规范变更（本次交付）</h2>
<h3>reader-style-guide：RT15-1–RT15-11</h3>
<ul>
<li>RT15-1 已定全书用词：四方游化、尊者作者、游方者、得定者的智慧、应修习法／应遍知法／应断除法、渴爱／我慢／见解、须陀洹（入流果）、《如是语》、《苦蕴大经》《苦蕴小经》、心法「染污」、与泰／英／中并列时用「梵文」、dvāra 倾向「根门」、通行中文名巴育陀比丘。</li>
<li>RT15-2 「目标」不要一刀切：证悟最高目标可作「证悟道果涅槃」；路径隐喻可用「终点／目的地」；其余保留「目标」。</li>
<li>RT15-3 缘起法、缘起支、X 性法则：确指 nidāna／aṅga 时用「缘起支」（须逐处判断）；教法优先「缘起法」；作为自然法则时可保留「缘起法则」；同一组统为「X 性法则」。</li>
<li>RT15-4 列表体例：<code>中文概念（pali）：说明</code>；冒号前不要堆说明；同一列表形式统一；Markdown 数字列表统一连续 1. 2. 3.。</li>
<li>RT15-5 标点：分号按 R12-7，两个完整句子宜用句号；不要一遇到括号、破折号就改成「逗号＋短解释＋逗号」；「X 等」写成「X、Y 等」或「X……等」。</li>
<li>RT15-6 引号与特殊概念：如「三离」「二无量」「有」「有尽」。</li>
<li>RT15-7 经文尺度：也按全书风格润色，可比正文略多一点文言，仅仅一点。</li>
<li>RT15-8 专有名词首次括注：人名、寺庙、机构、重要地名，以章为单位，原文有拼写且中文缺的才补；不重要地名不加；新增拉丁词必须登记白名单。</li>
<li>RT15-9 行、行蕴、造作须细看；X／X蕴／觉支等对举先按 P-001 请用户确认，确认前不得系统替换。</li>
<li>RT15-10 括号中巴混写：「梵文：dṛishṭi」不拆；「三个道支（正精进 sammā-vāyāma……）」去掉外层混写括号；六外处「色（可见物）」不改；附注中未配中文的巴利语酌情补中文，不删原有拉丁词。</li>
<li>RT15-11 英文解释词能准确换成中文就换；正文「例如」（非出处体例）不要按 R14-2 改成「如」。废除「中文译者前言不润色」。</li>
</ul>
<h3>reader-workflow：N 次校对</h3>
<p>改稿后再做 N 次校对（N＜5，即最多 4 次）。每次范围锁定为上一次改过的内容。没有进一步问题或已做完第 4 次则结束。第 2 次与最后一次必须用完整 reader 规范。每次只发统计消息（须含「二次翻译腔」）；全部完成后再发报告和文件包。各次由后续派工逐次执行。每次人工问题后须复盘指南；更新规范后只回溯新增或变更的规范；发现须全书统一的译法立即统一。</p>
<h3>glossary-final.csv 本轮行</h3>
<ul>
<li>修订：dvāra 倾向「根门」；应修习法定为全书标准；渴爱、我慢、见解；《苦蕴大经》《苦蕴小经》；《如是语／如是语义注》一般不加「经」。</li>
<li>新增 reader-t15u 行：四方游化、游方者、得定者的智慧、梵文、染污、须陀洹（入流果）、尊者作者、《如是语》。</li>
</ul>
<h3>latin-allow.json 本轮新增 6 行</h3>
<ul>
<li>dependent-origination.md:1554、:2467：dhammāniyāmatā → dhammaniyāmatā（用户 t15u B03-1）。</li>
<li>nature-of-human-life.md:9：补 Samiddhi（三弥提）。</li>
<li>five-aggregates.md:95、:129：补 Ānanda（阿难）、Sāriputta（舍利弗）。</li>
<li>three-characteristics.md:1648：补 Ānanda、Mahāsudassana（摩诃善见王）。</li>
</ul>
<p>另已同步 pending-items.md（持久编号）、PROJECT-PLAN.md、reader-notes.md、revision-guide.md 指针。</p>
</section>'''

keep = '''<section><h2>三、不改／暂不改（缘由）</h2>
<ul>
<li><b>P-001</b> 对举表：已写出原则与建议条目，等待用户确认。确认前不做系统替换。明显单点错误仍可先改；本轮未做此类系统替换。</li>
<li><b>P-002</b> 「思考者／被思考的概念」：只改已点名处（建议 A）。未扩到全章，以免牵动面过大（如「真正的思考者」指杰出思想家，不可盲替）。</li>
<li><b>基金会成立年份</b>（1985 年底／1987 年）：原文本身不一致，用户决定不处理（D-B01-6）。</li>
<li><b>attributes-of-life 标准偈</b>：不改得更白话，全书统一；入流句作「都比不上须陀洹（入流果）。」（D-B01-5）。</li>
<li><b>「目标」</b>：未全书替换，见 RT15-2 与第一节部分采纳。</li>
<li><b>智宁居士前言</b>：可润色，但未整篇重写，见第一节。</li>
<li><b>附录「中道教法与中道的关系」</b>：未用第 12 章泰文做全文对勘，见第一节与 D-B03-4。</li>
<li><b>FN20「压力、冲突、逼迫」</b>：用户同意维持原文（D-B03-3）。</li>
<li><b>「行、行蕴、造作」</b>：已写入必须细看的规范；本轮未发现必须立刻改正的明显误用，系统替换并入 P-001。</li>
<li>已完成章节中作解释的英文词：B00–B03 里剩下的属于讨论英译本身（如 cessation）或书名，已保留。</li>
</ul>
</section>'''

pend = '''<section><h2>四、待决事项与已决登记</h2>
<h3>仍开放</h3>
<table>
<tr><th>编号</th><th>事项</th><th>建议</th></tr>
<tr><td>P-001</td><td>色／X蕴、X／X觉支、X盖、X神足、X法印／X相，以及处、谛、道支、念住、正勤、禅、通、食、漏、取、界、结、无量、缘起「有／有支」等对举：何时用短名、何时加后缀。确认前不得系统替换。</td><td><b>建议采纳报告中的原则</b>：需要标明所属法数、或省略后会歧义时才加后缀；已有总标题统摄的列表里，后文可从短。宁可稍欠，不可过度加标。确认后再回看已完成章节并在后续批次执行。</td></tr>
<tr><td>P-002</td><td>六处章「思考者」与「被思考的概念」是否扩到全章或同组前后文。</td><td><b>建议 A（推荐）</b>：仅改已点名处（已做），其余维持。<b>建议 B</b>：在同一组对举的前后文里谨慎统一，须逐处阅读，不盲替。</td></tr>
</table>
<h3>已决（不再重新打开）</h3>
<p>D-B01-1 四方游化；D-B01-2 尊者作者；D-B01-3 中文译者前言语可润色、按体例改；D-B01-4 花括号页码加说明；D-B01-5 标准偈不改得更白话；D-B01-6 基金会年份不处理；D-B01-7 正文「例如」改回；D-B01-8 向海／向涅槃「流、倾、注」立即统一。</p>
<p>D-B02-1 应修习法、应遍知法、应断除法为全书标准；D-B02-2 得定者的智慧；D-B02-3 经文也统一风格、仅可略多一点文言；D-B02-4 梵文结构不拆，注 55 类去掉外层混写括号，六外处「色（可见物）」不改。</p>
<p>D-B03-1 统一 dhammaniyāmatā；D-B03-2 公式保留善根、正文澄清不善根条件；D-B03-3 FN20 维持原文；D-B03-4 附录可用第 12 章泰文补核（本轮未全文对勘）；D-B03-5 缘起章注 53 可按普通脚注来润。</p>
<p>详见 <code>_buddhadhamma/reader-kit/pending-items.md</code>。</p>
</section>'''

n3sec = '''<section><h2>五、N 校第三遍</h2>
<p>范围锁定第二遍 6 处（<code>5b1e708</code>→<code>59fc1ee</code>）及必要上下文，按完整 reader 规范复核：「一旦证悟」；花括号句「中文版则没有保留这些页码」；僧团句「而应把他们视为僧团的代表」；思考者对仗；注 55 无破折号；「有无明」。</p>
<p>6 处均已顺畅，<b>0 条、0 处</b>（二次翻译腔 0）。未改书稿，无新提交，无 N3 对照段。</p>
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
n2a = arts(A2, N1C, N2C)
n1a = arts(A1, T15U, N1C)
allA = A0 + A1 + A2
ab = arts(allA, BASE, BOOK)
print('arts', len(n2a), len(n1a), len(ab), flush=True)

doc = (
    f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
    f'<title>m-review-reader-fix-t15u 润色对照</title><style>{style}</style></head><body>'
    + summary + quotes + rules + keep + pend + n3sec
    + f'<section><h2>六、N 校第二遍单独对照（{N1C} → {N2C}，{len(n2a)} 段，{len(A2)} 条）</h2></section>' + ''.join(n2a)
    + f'<section><h2>七、N 校第一遍单独对照（{T15U} → {N1C}，{len(n1a)} 段，{len(A1)} 条）</h2></section>' + ''.join(n1a)
    + f'<section><h2>八、全部逐段对照（{BASE} → {BOOK}，{len(ab)} 段；应用轮与 N1、N2 合并，改后为终稿）</h2></section>' + ''.join(ab)
    + '</body></html>'
)
open(OUT, 'w', encoding='utf-8').write(doc)
print('ok', os.path.getsize(OUT))
