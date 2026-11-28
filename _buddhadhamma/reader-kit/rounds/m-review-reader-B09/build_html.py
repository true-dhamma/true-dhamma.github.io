#!/usr/bin/env python3
import sys, subprocess, html, json, collections, os
sys.path.insert(0, '/workspace/true-dhamma/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/true-dhamma'
BASE = '84e9daa'      # pre-application (B08 delivery HEAD)
APP  = 'f8c4872'      # after application
N1C  = '5b3fca7'      # after N1 / book HEAD (N2 made 0 edits)
BOOK = N1C
OUT = sys.argv[1]
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'

esc = html.escape
KIT = '/workspace/true-dhamma/_buddhadhamma/reader-kit/rounds'
A0 = json.load(open(f'{KIT}/m-review-reader-B09/applied.json'))
A1 = json.load(open(f'{KIT}/m-review-reader-B09-N1/applied.json'))
PROMPT = open(f'{KIT}/m-review-reader-B09/prompts.txt', encoding='utf-8').read()

PASS_LABEL = {'B09-p1': '应用轮', 'B09-N1': 'N校第一遍'}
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

summary = f'''<h1>《佛法》读者润色 · B09 应用轮、N 校与交付</h1>
<section>
<p>分支 <code>m-review-reader-B09</code>：基线 <code>{BASE}</code> → 应用轮 <code>{APP}</code> → N 校第一遍 <code>{N1C}</code>。N 校第二遍 0 条，无新提交；第二遍已用完整 reader 规范，因此亦即第 N 次，书稿仍为 <code>{BOOK}</code>。本交付套件同步提交：<code>{SYNC}</code>。全部本地提交，未推送。没有开始 B10。未把 P-003、P-004 或其他英文替换待决项写入正文。</p>
<p><b>应用轮 {len(A0)} 条、{n0} 处</b>（用词 7，行文 9，格式 28），共 40 行。范围：<code>calm-and-insight.md</code> 全书（第八章：止与观；含附录与全部脚注）。L9、L1061 插图未改。</p>
<p><b>N 校第一遍 {len(A1)} 条、{n1} 处</b>（{cats(c1)}）。范围锁定应用轮已改处。</p>
<p><b>N 校第二遍 0 条、0 处</b>（二次翻译腔 0）。按完整 reader 规范复核第一遍 11 处，全部保持不动，故结束 N 校（第 2 次即第 N 次，N=2＜5）。</p>
<p>校验（书稿 <code>{BOOK}</code>，相对基线 <code>{BASE}</code>）：Kramdown 0 警告；脚注 2120/2120；AIPali 3300；内链 4325；硬换行 1540；列表项 2485，均未变。latin-allow 本批无新增。仅 <code>calm-and-insight.md</code> 书稿有改；DOM 骨架与基线及应用轮 <code>{APP}</code> 相同。wenyan_scan：应用轮与 N1 的「即」说明判定可接受，无新增文言。列表词头：HEAD=0，MIX=0。佛法／佛教计数只报告不强制：本文件佛教 9→2、佛法 10→17；哲学 1（L1306 英文书名）未变。</p>
</section>
<details><summary>用户原始 prompt（B09 应用轮、N 校与交付；默认收起）</summary>
<pre class="prompt">{esc(PROMPT)}</pre>
</details>'''

quotes = '<section><h2>一、照录用户要求：未直接采用、部分采纳，以及已照做的要点</h2>'
quotes += '<p>本批没有否定用户意见的条目。下列事项均按用户给出的规范处理：有的明确不改或只改该改的部分。先列这些「不改／部分处理」并照录相关原文，再列已落实的要点。</p>'
quotes += '<h3>按规范不改，或部分处理（照录原文）</h3>'

quotes += rej(
    '「目标」case by case',
    '逐处判断，不一律改写。L21／L28 观的目标／止的目标、L28 观智、L53 修行目标、L169 这梵行的目标、L1390 更高目标，均保留「目标」。仅将「佛教的目标／精髓／最高目标」中的「佛教」改为「佛法」（L32、L165、L578、L903 等），「目标」本身不改。本批没有改成「终点」或「证悟道果涅槃」。'
)

quotes += rej(
    '缘起支 vs 因素 conservatively',
    '宁欠勿过。本章「因素」4 处（L314 八正道其余六个因素、L1207 成熟因素 paripācaniya-dhamma、L1471 因素列表的顺序观照等）均非十二缘起支，一律不改。'
)

quotes += rej(
    'RT16-2 do not yourself replace English explanation words—register as pending with unique ID and a recommended version',
    '脚注 L1375「勤行」（volitional formations of striving）已登记为 P-004，建议 A「勤行」（精勤的造作）、建议 B「勤行」（精进之行），未自行替换。P-003 仍开放，正文未动。'
)

quotes += rej(
    'Leave P-003 and any previously pending English-replacement items untouched in the book. / Do not write P-003 or P-004 into the book.',
    '均按此保留。P-003（缘起章约第 1822 行 me／mine 一段）与 P-004（本章脚注「勤行」英文解释语）建议稿 A／B 仍见第四节，未写入正文。'
)

quotes += rej(
    'Not 审校, not translation comparison, not 补译 (RB01-1)',
    '未作对译或补译。L1297 八种智第 4、6、7、8 项原无说明，保持原状并在报告中注明。TH／EN 只核义。'
)

quotes += rej(
    'Do not start B10. / this pass does not package（应用轮与 N1）',
    '应用轮与 N1 均未打包、未启动 B10。本交付在 N2 为 0 改之后按 t17u 打包，仍不启动 B10。'
)

quotes += '<h3>已按用户决定落实的要点（不是否定）</h3>'
quotes += '<ul>'
quotes += '<li>范围：<code>calm-and-insight.md</code> 全书，与 PROJECT-PLAN 一致（未再拆半）。B08 未向本批移交未了项。</li>'
quotes += '<li>R13-1：经英文核对，L32／145／165／572／574／578／903「佛教」改为「佛法」（本文件 9→2、10→17）。保留 L199「佛教修行者和学者」（EN “Buddhist scholars and practitioners”）及 L1306 已出版书名中的「佛教」「哲学」。</li>'
quotes += '<li>规则 31：8 处作者口吻改为无人称（L26「我使用」→「译作」；L147／808／977／1010「我们可以…」；L500／580／812「让我们…」）。经文中的「愿我」「让我」及包容性「我们」不改。</li>'
quotes += '<li>不顺：L34「佛法中止」改为「佛法中，止的真正目的」；L147「并非……的证据在于」改为「都不是……的证据，因为…」。</li>'
quotes += '<li>R12-6：「参见附注」等说明移出巴利括注（N1 再修破折号切开主谓、当……时夹注、动词与宾语被切开等处）；L1306 书名与出版地／年分括；L1297 有说明的项改作「中文（巴利）：说明」。</li>'
quotes += '<li>t17u 打包约定已在流程中写明；本交付按 <code>git archive &lt;commit&gt; _buddhadhamma</code> 打包。P-003、P-004 不写入正文。只用用户资料包，不上网，只改文字，不改图。</li>'
quotes += '</ul></section>'

rules = '''<section><h2>二、规范变更（本次交付）</h2>
<p>本批没有新立全书规则，也没有修改既有 R／RB／RT 条文。只把既有全部规范应用到第八章，并登记新的待决项 P-004（RT16-2，英文解释语不自行替换）。latin-allow 无新增。</p>
<p>交付布局仍按已写入的 t17u 约定：<code>git archive</code> 后仅保留 <code>_buddhadhamma/*.md</code>（43 个）与 <code>_buddhadhamma/reader-kit/...</code>，去掉图片和 <code>__pycache__</code>，不要顶层 <code>book/</code> 或 <code>reader-kit/</code>。</p>
<p>仅更新文首状态行，标明 B09 已完成、本交付不启动 B10；不改批次表或设计说明。pending-items 中 P-003、P-004 仍为开放，正文建议稿未动。</p>
</section>'''

keep = '''<section><h2>三、不改／暂不改（缘由）</h2>
<ul>
<li><b>P-003</b>（缘起章 me／mine 一段）及 <b>P-004</b>（本章脚注「勤行」英文解释语）：按 RT16-2 与派工要求，不自行写入正文。建议稿见第四节。</li>
<li><b>「目标」</b>：止／观的目标、梵行的目标、更高目标等保留，见第一节。仅改「佛教」为「佛法」的搭配，不改「目标」本身。</li>
<li><b>一般「因素」</b>：八正道因素、成熟因素、因素列表等不动。</li>
<li><b>「佛教」保留</b>（2 处）：L199「佛教修行者和学者」（EN “Buddhist scholars and practitioners”，指人／学界）；L1306 已出版书名《因果关系：佛教的核心哲学》（Causality: The Central Philosophy of Buddhism）不改写，其中「哲学」一并保留。</li>
<li><b>行／行蕴／造作、染污、游方者、渴爱／我慢／见解</b>：本章用法已符合词表，不整批改写。L808「十五种行（caraṇa）」是行方／行迹，不是行蕴，不改。执取／执着、修习／修行亦不整批转换。</li>
<li><b>规则 27、社区／社群、四大种、灵修</b>：本章无「压力」「社区／社群／群体」「四大元素／四大种」「灵修」需改。先前已决旧词无残留。</li>
<li>经文中「愿我能……」「让我在此世……」不改。L331「它们不属于我们」为包容性「我们」，不改。</li>
<li>本章专名首次括注多已齐全，本批不新增拉丁词。L1297 八种智第 4、6、7、8 项原无说明，不补译。L1032 心路图式破折号说明可接受，N1／N2 未再改。L9、L1061 插图未改。其他章节本批不改。</li>
</ul>
</section>'''

pend = f'''<section><h2>四、待决事项与已决登记</h2>
<table>
<tr><th>编号</th><th>说明与建议</th></tr>
<tr><td><b>P-003</b></td><td>
<p>位置：<code>dependent-origination.md</code> 约第 1822 行。现文以英语 me、mine（或 I、mine）解释图／表中渴爱、我慢、见解三类执着。按 RT16-2 只登记、不直接写入正文。</p>
<p>法义依据：etaṁ mama＝「这是我的／我所」→渴爱（taṇhā）；eso'ham asmi＝「我是／我就是这个」→我慢（māna）；eso me attā＝「这是我的自我」→见解（diṭṭhi）。见解不能单靠「我是」说完；「我比自己如何」不是标准我慢分类，建议不列为已证表述。</p>
<p><b>建议 A</b>（推荐，写入时请整段替换）：{esc(REC_A)}</p>
<p><b>建议 B</b>（更贴近用户原稿，仍补正见解、不列「我比自己如何」）：{esc(REC_B)}</p>
</td></tr>
<tr><td><b>P-004</b></td><td>
<p>位置：<code>calm-and-insight.md</code> 约第 1375 行（脚注 [105]）。现文：「勤行」（volitional formations of striving）。对应神足公式中的 padhāna-saṅkhāra（欲定勤行等）。按 RT16-2 只登记，不写入正文。</p>
<p><b>建议 A</b>（推荐）：「勤行」（精勤的造作）</p>
<p><b>建议 B</b>：「勤行」（精进之行）</p>
</td></tr>
</table>
<p>B08 未向 B09 移交未了项。本批无其他新的待决事项，也无遗留 deferral。</p>
<h3>已决（不再重新打开）</h3>
<p>P-001、P-002、D-B01-4（已废止原决定）以及 t15u／t16u／B04／B05／B06／B07／B08 已决各项仍有效，详见 <code>_buddhadhamma/reader-kit/pending-items.md</code>。本批未改这些已决记录。</p>
</section>'''

n2sec = '''<section><h2>五、N 校第二遍（亦即第 N 次）</h2>
<p>范围锁定第一遍 11 处（<code>f8c4872</code>→<code>5b3fca7</code>）及必要上下文：L13／L19 音译夹注；L26、L131、L927 并列引号；L28「即“安止定”」；L118「当……即“品质”时」；L133「暂时解脱，包括……也可以」；L165「由心解脱与慧解脱相结合的不动心解脱」；L388 纯观行者说明后句号再接「这些术语」；L745「审察（abhiññā）一切，即“亲知”“注意”」。</p>
<p>11 处均已顺畅，<b>0 条、0 处</b>（二次翻译腔 0）。未改书稿，无新提交，无 N2 对照段。因此结束 N 校。</p>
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
    f'<title>m-review-reader-B09 润色对照</title><style>{style}</style></head><body>'
    + summary + quotes + rules + keep + pend + n2sec
    + f'<section><h2>六、N 校第一遍单独对照（{APP} → {N1C}，{len(n1a)} 段，{len(A1)} 条）</h2></section>' + ''.join(n1a)
    + f'<section><h2>七、全部逐段对照（{BASE} → {BOOK}，{len(ab)} 段；应用轮与 N1 合并，改后为终稿）</h2></section>' + ''.join(ab)
    + '</body></html>'
)
open(OUT, 'w', encoding='utf-8').write(doc)
print('ok', os.path.getsize(OUT))
