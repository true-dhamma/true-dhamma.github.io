#!/usr/bin/env python3
"""t25u B07 dark full-context review HTML."""
import collections, html, json, os, subprocess, sys
from pathlib import Path

sys.path.insert(0, '/workspace/true-dhamma/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/true-dhamma'
BASE = 'ca70cbe'
APPLY = '8e58717'
N1C = '16609b1'
N2C = 'd96e804'
BOOK = 'd96e804'  # N3 = 0
FILE = 'awakened-beings.md'
PATH = f'_buddhadhamma/{FILE}'
B07_END = 1145  # inclusive
OUT = sys.argv[1]
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'
ROUND = Path('/workspace/true-dhamma/_buddhadhamma/reader-kit/rounds/m-review-reader-B07-t25u')
esc = html.escape

def git_show(rev, path=PATH):
    t = subprocess.run(['git', '-C', REPO, 'show', f'{rev}:{path}'],
                       capture_output=True, text=True).stdout
    if not t.endswith('\n'):
        t += '\n'
    return t

def paras(nlines, limit):
    """Yield (start, end) inclusive 0-based paragraph spans in [0, limit)."""
    i = 0
    while i < limit:
        while i < limit and not nlines[i].strip():
            # keep blank lines attached to following para, or emit trailing blanks at end
            j = i
            while j < limit and not nlines[j].strip():
                j += 1
            if j >= limit:
                yield (i, limit - 1)
                return
            # leading blanks belong to the next paragraph
            a = i
            b = j
            while b < limit - 1 and nlines[b + 1].strip():
                b += 1
            yield (a, b)
            i = b + 1
        else:
            if i >= limit:
                return
            a = i
            b = i
            while b < limit - 1 and nlines[b + 1].strip():
                b += 1
            yield (a, b)
            i = b + 1

def load_json(name):
    p = ROUND / name
    return json.loads(p.read_text()) if p.exists() else []

A_app = load_json('applied.json')
A_n1 = load_json('applied-n1.json')
A_n2 = load_json('applied-n2.json')

def by_line(recs, default_cat='标点'):
    d = collections.defaultdict(list)
    for e in recs:
        lns = e.get('lines') or ([e['line']] if 'line' in e else [])
        for ln in lns:
            d[ln].append(e)
    return d

APP_L = by_line(A_app)
N1_L = by_line(A_n1)
N2_L = by_line(A_n2)

old = git_show(BASE).splitlines()
new = git_show(BOOK).splitlines()
if len(old) != len(new):
    raise SystemExit(f'line count {len(old)} vs {len(new)}')
if old[B07_END:] != new[B07_END:]:
    raise SystemExit('lines after 1145 differ from baseline; B08 range should be untouched')

changed = [i + 1 for i in range(B07_END) if old[i] != new[i]]

def last_cat(ln, es):
    cats = [e.get('cat') for e in es if e.get('cat')]
    non = [c for c in cats if c != '过于文言']
    return (non[-1] if non else (cats[-1] if cats else ''))

def para_meta(a, b):
    """Passes and cats for lines a..b inclusive 0-based."""
    passes, cats, ids = [], [], []
    for i in range(a, b + 1):
        ln = i + 1
        if ln in N2_L:
            passes.append('N2')
            for e in N2_L[ln]:
                cats.append(e.get('cat') or '不顺')
                ids.append(e.get('id', 'N2'))
        if ln in N1_L:
            passes.append('N1')
            for e in N1_L[ln]:
                cats.append(e.get('cat') or '')
                ids.append(e.get('id', 'N1'))
        if ln in APP_L:
            passes.append('应用遍')
            for e in APP_L[ln]:
                c = last_cat(ln, [e])
                if c:
                    cats.append(c)
                ids.append(e.get('id', ''))
    # unique preserve order
    def uniq(xs):
        s, o = set(), []
        for x in xs:
            if x and x not in s:
                s.add(x); o.append(x)
        return o
    return uniq(passes), uniq(cats), uniq(ids)

def render_changed(a, b):
    B = '\n'.join(old[a:b+1])
    Af = '\n'.join(new[a:b+1])
    x, y, meta = render_pair(B, Af)
    if strip_generated(x) != B or strip_generated(y) != Af:
        raise SystemExit(f'render mismatch L{a+1}-{b+1}')
    ps, cats, ids = para_meta(a, b)
    cap = f'第 {a+1}–{b+1} 行'
    if a == b:
        cap = f'第 {a+1} 行'
    bits = []
    if ps:
        bits.append('／'.join(ps))
    if cats:
        bits.append('、'.join(cats))
    if ids:
        bits.append('、'.join(ids))
    sub = ' · '.join(bits)
    return (
        f'<article class="chg" id="L{a+1}">'
        f'<h3>{esc(cap)}</h3>'
        f'<p class="meta">{esc(sub)}</p>'
        f'<div class="pair"><div><div class="lab">改前（ca70cbe／7b628af）</div>'
        f'<div class="text">{x}</div></div>'
        f'<div><div class="lab">改后（d96e804 终稿）</div>'
        f'<div class="text">{y}</div></div></div></article>\n'
    )

def render_unchanged(a, b):
    text = esc('\n'.join(new[a:b+1]))
    cap = f'第 {a+1}–{b+1} 行（未改）' if a != b else f'第 {a+1} 行（未改）'
    # t26u：未改段落默认折叠，点开可见
    return (
        f'<details class="same" id="L{a+1}">'
        f'<summary>{esc(cap)}</summary>'
        f'<div class="text dim">{text}</div></details>\n'
    )

# full B07 context
blocks = []
n_chg = n_same = 0
for a, b in paras(new, B07_END):
    if any(old[i] != new[i] for i in range(a, b + 1)):
        blocks.append(render_changed(a, b))
        n_chg += 1
    else:
        blocks.append(render_unchanged(a, b))
        n_same += 1

# N1-only and N2-only pair views (paragraph of each N1/N2 line)
def arts_for(line_map, rev_before, rev_after, label):
    before = git_show(rev_before).splitlines()
    after = git_show(rev_after).splitlines()
    out = []
    seen = set()
    for ln in sorted(line_map):
        # paragraph in after
        k = ln - 1
        a = k
        while a > 0 and after[a-1].strip():
            a -= 1
        b = k
        while b < B07_END - 1 and after[b+1].strip():
            b += 1
        key = (a, b)
        if key in seen:
            continue
        seen.add(key)
        B = '\n'.join(before[a:b+1])
        Af = '\n'.join(after[a:b+1])
        if B == Af:
            continue
        x, y, meta = render_pair(B, Af)
        if strip_generated(x) != B or strip_generated(y) != Af:
            raise SystemExit(f'{label} render mismatch L{a+1}-{b+1}')
        ps, cats, ids = para_meta(a, b)
        cap = f'第 {a+1}–{b+1} 行' if a != b else f'第 {a+1} 行'
        out.append(
            f'<article class="chg"><h3>{esc(cap)}</h3>'
            f'<p class="meta">{esc(" · ".join(filter(None, ["、".join(cats), "、".join(ids)])))}</p>'
            f'<div class="pair"><div><div class="lab">改前</div><div class="text">{x}</div></div>'
            f'<div><div class="lab">改后</div><div class="text">{y}</div></div></div></article>\n'
        )
    return out

n1_arts = arts_for(N1_L, APPLY, N1C, 'N1')
n2_arts = arts_for(N2_L, N1C, N2C, 'N2')

USER_PROMPT = '''之前B07开始质量已经衰退严重，现在基于最新的规范，以中文母语上座部佛法读者为视角，从B07开始做。以是当前最新的底本来做'''

style = (
    'body{background:#0f1115;color:#e6e6e6;font:15px/1.75 "Noto Sans CJK SC","PingFang SC",sans-serif;margin:0 auto;max-width:1400px;padding:24px}'
    'h1,h2,h3{color:#9cdcfe}h1{font-size:22px}h2{font-size:18px}h3{font-size:15px;margin:0 0 8px}'
    'article,section{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:12px 16px;background:#161a22}'
    'details.same{background:#12151c;border-color:#252a33;margin:8px 0;padding:6px 16px}details.same summary{color:#8a94a6;font-weight:400}'
    '.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}'
    '.text{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:10px}'
    '.dim{color:#b0b4bc}'
    '.lab{color:#8aa;font-size:12px;margin-bottom:4px}'
    '.meta{color:#9aa3b2;font-size:13px;margin:0 0 8px}'
    'ul{padding-left:20px}li{margin:6px 0}'
    'table{border-collapse:collapse;width:100%}td,th{border:1px solid #2d3340;padding:6px;vertical-align:top}th{background:#1d2330}'
    'code{color:#ce9178}details{border:1px solid #2d3340;border-radius:8px;padding:8px 16px;margin:18px 0;background:#161a22}'
    'summary{cursor:pointer;color:#9cdcfe;font-weight:600}'
    'pre.prompt{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:12px;color:#c8c8c8}'
    + CSS
)

summary = f'''<h1>m-review-reader-B07-t25u 润色对照</h1>
<section>
<p>分支 <code>m-review-reader-B07-t25u</code>：起点 <code>{BASE}</code>（书稿正文等于 <code>7b628af</code>）→ 应用遍 <code>{APPLY}</code> → N 校第一遍 <code>{N1C}</code> → N 校第二遍 <code>{N2C}</code>。N 校第三遍 0 处，无新提交；第三遍已用完整 reader 规范只复核 L863，因此亦即第 N 次，书稿终稿仍为 <code>{BOOK}</code>。本交付套件同步提交：<code>{SYNC}</code>。全部本地提交，未推送。没有开始 B08／B10。未把 P-004 写入书稿。</p>
<p>范围：<code>awakened-beings.md</code> 第 1–1145 行（B07）。第 1146 行起（B08）与 <code>7b628af</code> 一致，未改。</p>
<p>本 HTML 于 t26u 按新样式重建：未改段落默认折叠、点开可见，改动段落照常展开。书稿、计数与 zip 均未变。</p>
<p><b>应用遍 89 处</b>（标点 43、体例 15、用词 15、不顺 9、通行译名 3、概念统一 2、二次翻译腔 2）。按性质计，二次翻译腔约 12 处（若干主类记在用词或体例，如精神价值／证悟／品质／成就、利他主义、潜意识、「在精神上和文字上」改为「义理和文句」等）。这是按最新完整规范对 B07 的完整重读，不是增量回溯。</p>
<p><b>N 校第一遍 13 处</b>（不顺 7、体例 2、标点 2、用词 1、二次翻译腔 1）。范围锁定应用遍改句。其中 11 处有新措辞。</p>
<p><b>N 校第二遍 1 处</b>（不顺 1；二次翻译腔 0）。范围锁定 N1 的 13 处。改正 L863 后半「不对他人相信那些……事物」。有新措辞。</p>
<p><b>N 校第三遍 0 处</b>（不顺 0、二次翻译腔 0）。按完整 reader 规范只复核 L863 全句，保持不动，故结束 N 校（第 3 次即第 N 次，N=3＜5）。</p>
<p>校验（书稿 <code>{BOOK}</code>，相对书稿终稿基线 <code>7b628af</code>）：Kramdown 0 警告；脚注 2120／2120；AIPali 3300；内链 4325；硬换行 1540；列表项 2485，均未变。<code>check_punctuation.py</code>：总分号由本批起点 7337 降至 7331（全角 7324→7318，半角 13，半角仅在巴利偈颂），「」= 0。DOM 骨架无差异；wenyan 无新增文言。</p>
</section>'''

prompt = f'''<details><summary>用户原始条目（t25u；默认收起）</summary>
<pre class="prompt">{esc(USER_PROMPT)}</pre>
<p>本批是按用户要求、以当前最新底本（<code>ca70cbe</code>／书稿 <code>7b628af</code>）对 B07 的完整重读。工作范围与流程由父代理按现行 reader-workflow 展开，不把展开说明当成用户原文。</p>
</details>'''

quotes = '''<section><h2>一、照录用户要求：未直接采用或部分采纳</h2>
<p><b>无此类条目。</b> t25u 没有逐条点名文句清单；用户要求是按最新规范、从中文母语上座部佛法读者的视角，从 B07 起用当前最新底本重做。本批在 1–1145 行范围内按该要求做了完整重读与 N 校，没有需要照录原文再说明「未采纳／部分采纳」的条目。</p>
</section>'''

rules = '''<section><h2>二、本批规范／词表变更</h2>
<p>本批主要沿用 t20u 已写入 <code>reader-workflow.md</code> 第〇节的最高指示（中文读者视角、润色为先然后校对、质检顺序不可颠倒）以及 style-guide、唯一词表的现行规则，并遵守 t24u 已修正的训诫定式「你们要四方游化」（不改园林「往返游行」、语源「游行」、冻结 URL）。<b>未新增与上述相左的行文规范，也未改 glossary-final.csv。</b></p>
<ul>
<li><b>latin-allow</b>：登记 <code>awakened-beings.md</code> 第 13 行导论术语 <code>Nibbāna</code>→<code>nibbāna</code>（RT19-8 正文转写小写；专名、书名、URL、ID 未改）。</li>
<li>套件记录：<code>PROJECT-PLAN.md</code> 进度、<code>reader-notes.md</code> 本轮备忘、以及 <code>rounds/m-review-reader-B07-t25u/</code> 的应用遍／N 校清单与本审阅 HTML。</li>
</ul>
</section>'''

keep = '''<section><h2>三、不改／暂不改（缘由）</h2>
<ul>
<li><b>L435「社会或群体关系」</b>：保持 t19u 已核表述，不改回「社群」。</li>
<li><b>L921 园林「往返游行」</b>：按 RT15-1／t24u，只保留于园林往返、语源与冻结 URL，不改成「四方游化」。</li>
<li><b>L832「佛教是悲观主义教义」</b>：按 R13-1 保留「佛教」，不改作「佛法」。 </li>
<li><b>L894「增上心（abhicitta）」</b>：随英文与 AN 4.35 的 ābhicetasika 用法，不改为 adhicitta。</li>
<li><b>L62 应供者在婆罗门教中的原意</b>：只理顺语序，不按语源改写成「指人」（与泰文／英文「指祭祀所得报酬」的表述一致）。</li>
<li><b>第 1146 行起</b>：属 B08，本批不改，与 <code>7b628af</code> 一致。</li>
<li><b>P-004</b>：已决建议 A 暂不写入书稿（见第四节）。</li>
<li><b>半角分号</b>：仅存于巴利偈颂，不动。</li>
<li>本批未把英文解释词自行换成中文法义（RT16-2 仍有效）；未补译（RB01-1）。</li>
</ul>
</section>'''

pend = '''<section><h2>四、待决事项与已决登记</h2>
<p><b>当前无开放待决。</b></p>
<p><b>P-004</b>（已决，尚未写入书稿）：<code>calm-and-insight.md</code> 脚注〔105〕（约第 1375 行）「勤行」的英文解释语。t21u／t22u 已按建议 A 决定为「勤行」（精勤的造作）；建议 B「勤行」（精进之行）不采用。位置在 B09，本批不写入。</p>
<p>此前已决的 P-001、P-002、P-003 及 t15u／t16u 各 D- 项仍有效，见 <code>pending-items.md</code>。本批无新增 P- 号。</p>
</section>'''

n3sec = f'''<section><h2>五、N 校第二遍与第三遍</h2>
<h3>N 校第二遍（{N1C} → {N2C}）</h3>
<p>范围锁定第一遍 13 处。按完整 reader 规范复读后，<b>1 处</b>（不顺 1、二次翻译腔 0）：L863 后半「不对他人相信那些……事物」改为「对这些……事物，他也不再凭他人的话而相信」。前半 N1「不对他人抱有信心，无论是沙门……」保留。对照见第六节。</p>
<p>其余 12 处复核通过，包括「作……想而住」、「“自我”感」、残句「所谓……并不意味着」、四梵住「成功增长」改回妥帖，以及人称与「这里所说的解脱（vimokkha）」的指代。</p>
<h3>N 校第三遍（亦即第 N 次）</h3>
<p>范围只锁定第二遍这一句（L863 全句）。中文已顺，两半平行，指代清楚；法义为亲自现见、不必依他人而信。「于他自己已显现」略偏书面，但是引文里可懂的对应（evident to himself），不再改，以免另起新行文。</p>
<p><b>0 处</b>（不顺 0、二次翻译腔 0）。未改书稿，无新提交，无 N3 对照段。因此结束 N 校（N=3＜5）。</p>
</section>'''

doc = (
    f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
    f'<title>m-review-reader-B07-t25u 润色对照</title><style>{style}</style></head><body>'
    + summary + prompt + quotes + rules + keep + pend + n3sec
    + f'<section><h2>六、N 校第二遍单独对照（{N1C} → {N2C}，{len(n2_arts)} 段，{len(A_n2)} 处）</h2></section>'
    + ''.join(n2_arts)
    + f'<section><h2>七、N 校第一遍单独对照（{APPLY} → {N1C}，{len(n1_arts)} 段，{len(A_n1)} 处）</h2></section>'
    + ''.join(n1_arts)
    + (f'<section><h2>八、B07 全文对照（{BASE} → {BOOK}，第 1–1145 行；'
       f'改动段落 {n_chg}，未改段落 {n_same}；改后为终稿。第 1146 行起未改，不列入）</h2>'
       f'<p>下列按段落顺序给出 B07 全部正文：有改动的段落左右对照、默认展开，左侧为起点，右侧为终稿；未改段落默认折叠，点开可见终稿全文（t26u）。不要只看抽句。</p></section>')
    + ''.join(blocks)
    + '</body></html>'
)
Path(OUT).write_text(doc, encoding='utf-8')
print('ok', os.path.getsize(OUT), 'changed_paras', n_chg, 'same_paras', n_same,
      'n1_arts', len(n1_arts), 'n2_arts', len(n2_arts), 'changed_lines', len(changed))
