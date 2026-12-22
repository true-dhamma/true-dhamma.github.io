#!/usr/bin/env python3
import sys, subprocess, html, json, collections, os
sys.path.insert(0, '/workspace/true-dhamma/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/true-dhamma'
BASE = 'e979976'      # pre-application (B06 delivery HEAD)
APP  = 'c2a9015'      # after application
N1C  = '4e4a8a8'      # after N1 / book HEAD (N2 made 0 edits)
BOOK = N1C
OUT = sys.argv[1]
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'

esc = html.escape
KIT = '/workspace/true-dhamma/_buddhadhamma/reader-kit/rounds'
A0 = json.load(open(f'{KIT}/m-review-reader-B07/applied.json'))
A1 = json.load(open(f'{KIT}/m-review-reader-B07-N1/applied.json'))
PROMPT = open(f'{KIT}/m-review-reader-B07/prompts.txt', encoding='utf-8').read()

PASS_LABEL = {'B07-p1': '应用轮', 'B07-N1': 'N校第一遍'}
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

summary = f'''<h1>《佛法》读者润色 · B07 应用轮、N 校与交付</h1>
<section>
<p>分支 <code>m-review-reader-B07</code>：基线 <code>{BASE}</code> → 应用轮 <code>{APP}</code> → N 校第一遍 <code>{N1C}</code>。N 校第二遍 0 条，无新提交；第二遍已用完整 reader 规范，因此亦即第 N 次，书稿仍为 <code>{BOOK}</code>。本交付套件同步提交：<code>{SYNC}</code>。全部本地提交，未推送。没有开始 B08。未把 P-003 或其他英文替换待决项写入正文。</p>
<p><b>应用轮 {len(A0)} 条、{n0} 处</b>（用词 14，行文 13，格式 33），共 52 行。范围：<code>awakened-beings.md</code> 第 1–1145 行（第七章：觉悟者，上半；第 1146 行起「## 阿罗汉的种类」属 B08）。</p>
<p><b>N 校第一遍 {len(A1)} 条、{n1} 处</b>（{cats(c1)}）。范围锁定应用轮已改处。</p>
<p><b>N 校第二遍 0 条、0 处</b>（二次翻译腔 0）。按完整 reader 规范复核第一遍 9 处，全部保持不动，故结束 N 校（第 2 次即第 N 次，N=2＜5）。</p>
<p>校验（书稿 <code>{BOOK}</code>，相对基线 <code>{BASE}</code>）：Kramdown 0 警告；脚注 2120/2120；AIPali 3300；内链 4325；硬换行 1540；列表项 2485，均未变。latin-allow 新增 3 条（L478 Ānanda，L535 Bimbisāra，L919 Kosala、Pasenadi），校验已按允许名单通过。仅 <code>awakened-beings.md</code> 书稿有改；DOM 骨架与基线及应用轮 <code>{APP}</code> 相同。wenyan_scan：应用轮若干「者／即／亦」为候选，其中 L34 三连「即」、L322「亦即……方面」、L837「即」列举已由 N 校第一遍改写；L70／L140「应供者」为术语对译；其余「即／亦即」为 R12-6 外移后的同位说明，判定可接受。N1 扫描无新增文言候选。列表词头：B07 范围内 HEAD=0；仅附录 L2053+ 两处 MIX，属 B08，未改。佛法／佛教计数只报告不强制：本段范围佛教 20→13、佛法 18→25；全书该文件佛教 47→40、佛法 30→37；哲学 1（L693）未变。</p>
</section>
<details><summary>用户原始 prompt（B07 应用轮、N 校与交付；默认收起）</summary>
<pre class="prompt">{esc(PROMPT)}</pre>
</details>'''

quotes = '<section><h2>一、照录用户要求：未直接采用、部分采纳，以及已照做的要点</h2>'
quotes += '<p>本批没有否定用户意见的条目。下列事项均按用户给出的规范处理：有的明确不改或只改该改的部分。先列这些「不改／部分处理」并照录相关原文，再列已落实的要点。</p>'
quotes += '<h3>按规范不改，或部分处理（照录原文）</h3>'

quotes += rej(
    '「目标」case by case including 证悟道果涅槃 vs 终点',
    '逐处判断，不一律改写。L30 泰文为 จุดหมาย（มองเห็นจุดหมาย…จะต้องบรรลุถึงจุดหมายนั้น），路径终点之义，将「初次瞥见目标／将达到目标」改为「初次瞥见终点／将到达终点」。L334、L385、L397「目的或目标／目的、目标」指活动宗旨，不改。L656「梵行的重要目标」、L901「梵行的目标」保留「目标」（与 B06 经文套语处理相同），只把 L901「整个佛教」改为「整个佛法」。L729「目标无法企及」指欲望所求，不改。本段没有改成「证悟道果涅槃」。'
)

quotes += rej(
    '缘起支 vs 因素 conservatively',
    '宁欠勿过。本段 L418–656 等「因素」为修行方面或一般因素，不是缘起支，一律不改。'
)

quotes += rej(
    '社群 vs 群体 by context',
    'L60 已是「新社群」，不改。L435 EN “relationship to society or to one’s community”，对齐旧译作「社区」、现行作「群体」，改为「社群」（社会／共同体，不是投生处「群体」）。计划所列须陀洹相关 3 处「社区」（L1396、L1521、L1832）在 B08 范围，本批不动，记下待 B08。'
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
    'Scope: the first half … split at L1146 … Do not start B08.',
    '严格停在第 1145 行。第 1146 行「## 阿罗汉的种类」及以下（含约 L1986 起附录、约 L2251 起脚注）本批一字未改，留给 B08。'
)

quotes += rej(
    'L16–25 两行道果巴利不合并（冻结硬换行与逐行拉丁词）',
    '道果名的巴利仍分列次行，不合并到上一行，以免改硬换行数与 latin_per_line。'
)

quotes += '<h3>已按用户决定落实的要点（不是否定）</h3>'
quotes += '<ul>'
quotes += '<li>范围：<code>awakened-beings.md</code> 第 1–1145 行，与 PROJECT-PLAN 一致。</li>'
quotes += '<li>t17u：已把交付 zip 路径约定写入 <code>reader-workflow.md</code> 第六节与 <code>delivery-policy-current.md</code>，并记入本批增量清单；本交付按 <code>git archive &lt;commit&gt; _buddhadhamma</code> 打包，只保留 43 个顶层 MD 与 <code>_buddhadhamma/reader-kit/...</code>，去掉顶层非 MD、图片和 <code>__pycache__</code>。不用顶层 <code>book/</code>＋<code>reader-kit/</code>。</li>'
quotes += '<li>R13-1：教法、修行体系、教义、悲观主义之辩等处「佛教」改为「佛法」（本段 20→13、18→25；全书该文件 47→40、30→37）。L693「哲学」保留。</li>'
quotes += '<li>规则 31：11 处作者口吻「让我们／我们可以看到／我们不妨／我们现在回到」等改为无人称。包容性「我们」（如 L401「我们通过眼、耳」、L505「我们与外界」）不改。</li>'
quotes += '<li>R12-6／规则 17–19：行文术语中文在前，括注说明外移；计划已标的 L409、L432、L751 已处理。斜线「看/注视、听/倾听」改「或」。N1 再修 L34 三连「即」、L322／L697／L837 破折号夹注、L409 列表头、L520 逗号、L600 嵌套括注、L177 叠床、L1040 二次翻译腔。</li>'
quotes += '<li>RT15-8：本章首次出现「阿难」「频婆娑罗王」「拘萨罗国」「波斯匿王」，补 Ānanda、Bimbisāra、Kosala、Pasenadi，并当场登记 latin-allow。</li>'
quotes += '<li>RT15-10：L34 改为 <code>ariya（梵文：ārya），即雅利安人</code>。L62 已合格式，不拆。不补英译 Aryan（RB01-1）。</li>'
quotes += '<li>规则 27：本段无「压力」需改；L624 已是「逼迫」。无「四大元素」。</li>'
quotes += '<li>P-003 及此前待决英译替换项一律不写入正文。只用用户资料包，不上网，只改文字，不改图。</li>'
quotes += '</ul></section>'

rules = '''<section><h2>二、规范变更（本次交付）</h2>
<h3>本批规范增量清单</h3>
<p>见 <code>reader-kit/rounds/m-review-reader-B07/increment.md</code>。本批主要是把既有全部规范应用到觉悟者章上半，并记下 t17u 打包约定。没有新增独立规则编号，也没有改 <code>reader-style-guide.md</code> 或 <code>glossary-final.csv</code>。</p>
<ul>
<li><b>t17u 打包约定</b>（过程约定，已写入规范文件）：面向用户的 <code>buddhadhamma-latest-complete-md.zip</code> 必须保持仓库相对路径 <code>_buddhadhamma/*.md</code>（43 个书稿 MD）加上 <code>_buddhadhamma/reader-kit/...</code>。不要使用顶层 <code>book/</code> + <code>reader-kit/</code>（B05、B06 误用，已由用户重打）。打包方式：<code>git archive &lt;commit&gt; _buddhadhamma</code>，再去掉 <code>_buddhadhamma/</code> 顶层的非 MD 文件、图片和 <code>__pycache__</code>。已写入 <code>reader-workflow.md</code> 第六节（约第 51 行）和 <code>delivery-policy-current.md</code>（t17u 条）。</li>
<li>R13-1 使本章本段「佛教」20→13、「佛法」18→25（全书该文件 47→40／30→37；哲学 1 未变）。保留项见第三节。</li>
<li>RT15-2、RT16-1 按语境逐处判断，见第一节。</li>
</ul>
<h3>latin-allow.json 与词表</h3>
<p>词表无本批新增或修改条目。latin-allow 本批新增 3 条（原有条目缩进与内容未改）：L478 补 Ānanda；L535 补 Bimbisāra；L919 补 Kosala、Pasenadi。均为 RT15-8 本章首次括注。</p>
<h3>PROJECT-PLAN</h3>
<p>仅更新文首状态行，标明 B07 已完成、本交付不启动 B08；不改批次表或设计说明。pending-items 中 P-003 仍为开放，正文建议稿未动。</p>
</section>'''

keep = '''<section><h2>三、不改／暂不改（缘由）</h2>
<ul>
<li><b>P-003</b>（缘起章 me／mine 一段）及既有英文替换待决项：按 RT16-2 与派工要求，不自行写入正文。建议稿见第四节。</li>
<li><b>留给 B08</b>：第 1146 行起「## 阿罗汉的种类」及以下正文；约 L1986 起附录、约 L2251 起脚注；须陀洹相关 3 处「社区」（L1396、L1521、L1832）；附录列表 MIX（L2053+）。</li>
<li><b>L16–25</b> 道果巴利分列次行：冻结硬换行与逐行拉丁词，不合并。</li>
<li><b>「梵行的目标」</b>：L656「梵行的重要目标」、L901「梵行的目标」不改成「终点」或「证悟道果涅槃」。L334、L385、L397「目的和目标」、L729「目标无法企及」保留。见第一节。</li>
<li><b>一般「因素」</b>：L418–656 等不是缘起支，不动。见第一节。</li>
<li><b>「佛教」保留</b>（本段 13 处）：L13 佛教经文；L60 佛教弟子（ชุมชนชาวพุทธ）；L70 佛教僧团；L83 佛教社会结构（พระพุทธศาสนา）；L166 佛教中三宝（พระพุทธศาสนา）；L227、L330 佛教徒；L443 非佛教徒；L535 第一个佛教寺院；L672 佛教徒；L693 佛教界；L695 佛教传统；L993 佛教比丘。L693「哲学」保留。</li>
<li><b>L32</b> 后文讨论 ariya-puggala 一词本身处，保持巴利在前（仅首次介绍改为「圣者（…）」）。</li>
<li><b>L62</b> <code>yañña；梵文：yajña</code> 已合 RT15-10，不拆。不补英译 Aryan、不补巴利 sudda 等（RB01-1）。</li>
<li><b>L181 起词表式尊号</b>：已是「中文（巴利）：」，不改。</li>
<li><b>行／行蕴／造作、染污、游方者、渴爱／我慢／见解</b>：本段用法已符合词表（L99 行蕴、L853 心理造作、L140／319 染污、L469 游方者、L884 渴爱／我慢／见解），不整批改写。执取／执着、修习／修行亦不整批转换。</li>
<li><b>规则 27／四大种</b>：本段无「压力」需改（L624 已是「逼迫」），无「四大元素」。</li>
<li>包容性「我们」（L401、L505 等）不改。本段已用「游方者」；无「游方僧」「摩诃善见王」。</li>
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
<p>B07 扫描：未发现须新立 P- 号的英文解释词候选。无 P-004。本批没有新的待决事项。须陀洹相关 3 处「社区」（L1396、L1521、L1832）及本章附录、脚注不另立 P 号，记到 B08 处理。</p>
<h3>已决（不再重新打开）</h3>
<p>P-001、P-002、D-B01-4（已废止原决定）以及 t15u／t16u／B04／B05／B06 已决各项仍有效，详见 <code>_buddhadhamma/reader-kit/pending-items.md</code>。本批未改这些已决记录。</p>
</section>'''

n2sec = '''<section><h2>五、N 校第二遍（亦即第 N 次）</h2>
<p>范围锁定第一遍 9 处（<code>c2a9015</code>→<code>4e4a8a8</code>）及必要上下文：L34 直接同位、无三连「即」；L177「佛法是实用的」；L322「增上慧——亦即戒行…智慧——方面」；L409「认知之门（phassa-dvāra）：」与 L411 同列；L520「字面意思是“坐卧之处”，极为重要」；L600「欲望，这是一种渴爱（taṇhā）」；L697「殊胜梵行（brahmacariya）——即佛陀的教法——长久住世」（硬换行行末两空格保留）；L837「三法印——无常…无我——以及对语言的理解」；L1040「在精神修行中起增上作用」。</p>
<p>9 处均已顺畅，<b>0 条、0 处</b>（二次翻译腔 0）。未改书稿，无新提交，无 N2 对照段。因此结束 N 校。</p>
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
    f'<title>m-review-reader-B07 润色对照</title><style>{style}</style></head><body>'
    + summary + quotes + rules + keep + pend + n2sec
    + f'<section><h2>六、N 校第一遍单独对照（{APP} → {N1C}，{len(n1a)} 段，{len(A1)} 条）</h2></section>' + ''.join(n1a)
    + f'<section><h2>七、全部逐段对照（{BASE} → {BOOK}，{len(ab)} 段；应用轮与 N1 合并，改后为终稿）</h2></section>' + ''.join(ab)
    + '</body></html>'
)
open(OUT, 'w', encoding='utf-8').write(doc)
print('ok', os.path.getsize(OUT))
