#!/usr/bin/env python3
"""C11 dark full-context review HTML (B11 + t45u groups + t48u four perspectives).
用法: build_html.py OUT.html [SYNC_HASH]
范围：前置与各部篇首 15 个文件。
"""
import collections, html, os, json, subprocess, sys
from pathlib import Path

sys.path.insert(0, '/workspace/bd-thai-all/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/bd-thai-all'
ROUND = Path('/workspace/bd-thai-all/_buddhadhamma/reader-kit/rounds/m-review-reader-C11')
BASE = 'ab80e8b6fc4319816cedb0417e8bb8b9851ac171'
APP = '3d1880f'   # 书稿终稿（N1 0 处，书稿同此）
N1_REC = '5b45d21'
FILES = [
    'anumodana.md','abbreviations.md',
    'foreword-by-ajahn-jayasaro.md','foreword-by-translator.md','foreword-by-khun-yongyuth.md',
    'introduction.md','middle-teaching.md','nature-of-human-life.md','attributes-of-life.md',
    'process-of-life.md','goal-of-life.md','a-noble-life.md','middle-way.md','a-worthy-life.md',
    'path-factors.md',
]
FILE_TITLES = {
    'anumodana.md': 'anumodana.md（随喜）',
    'abbreviations.md': 'abbreviations.md（缩写）',
    'foreword-by-ajahn-jayasaro.md': 'foreword-by-ajahn-jayasaro.md（尊者阿姜查雅萨罗前言）',
    'foreword-by-translator.md': 'foreword-by-translator.md（译者前言）',
    'foreword-by-khun-yongyuth.md': 'foreword-by-khun-yongyuth.md（佛法基金会主席前言）',
    'introduction.md': 'introduction.md（导论）',
    'middle-teaching.md': 'middle-teaching.md（第一部：中道法义）',
    'nature-of-human-life.md': 'nature-of-human-life.md（第一篇：生命是什么？）',
    'attributes-of-life.md': 'attributes-of-life.md（第二篇：生命是怎样的？）',
    'process-of-life.md': 'process-of-life.md（第三篇：生命如何运作？）',
    'goal-of-life.md': 'goal-of-life.md（第四篇：生命应成为什么？）',
    'a-noble-life.md': 'a-noble-life.md（第五篇：生命应如何度过？）',
    'middle-way.md': 'middle-way.md（第二部：中道）',
    'a-worthy-life.md': 'a-worthy-life.md（第六篇：美好的生命是怎样的？）',
    'path-factors.md': 'path-factors.md（第七篇：道支）',
}
OUT = sys.argv[1]
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'
esc = html.escape

def show(rev, fn):
    return subprocess.run(['git', '-C', REPO, 'show', f'{rev}:_buddhadhamma/{fn}'],
                          capture_output=True, text=True, check=True).stdout.splitlines()

texts = {}
for fn in FILES:
    old, app = show(BASE, fn), show(APP, fn)
    assert len(old) == len(app)
    assert show(N1_REC, fn) == app
    texts[fn] = dict(old=old, app=app, new=app)

recs = {
    '应用遍': json.loads((ROUND / 'applied-apply.json').read_text()),
    'N1': json.loads((ROUND / 'applied-n1.json').read_text()),
}
bylab = {lab: collections.defaultdict(list) for lab in recs}
for lab, L in recs.items():
    for e in L:
        fn = e.get('file')
        for ln in (e.get('lines') or [e.get('line')]):
            bylab[lab][(fn, ln)].append(e)

def para_spans(lines):
    i, e = 0, len(lines)
    while i < e:
        a = i
        while i < e and lines[i].strip():
            i += 1
        while i < e and not lines[i].strip():
            i += 1
        yield a, i - 1

def edits_in(lab, fn, a, b):
    seen, out = set(), []
    for ln in range(a + 1, b + 2):
        for x in bylab[lab].get((fn, ln), []):
            if x['id'] not in seen:
                seen.add(x['id']); out.append(x)
    return out

def counts(L):
    if not L:
        return '0 处'
    c = collections.Counter(e['cat'] for e in L)
    return f"{len(L)} 处（" + '、'.join(f'{k} {v}' for k, v in c.most_common()) + '）'

def pair_html(B, A, lab_l, lab_r):
    x, y, _ = render_pair(B, A)
    assert strip_generated(x) == B and strip_generated(y) == A
    return (f'<div class="pair"><div><div class="lab">{esc(lab_l)}</div><div class="text">{x}</div></div>'
            f'<div><div class="lab">{esc(lab_r)}</div><div class="text">{y}</div></div></div>')

def four_view(es):
    if not es:
        return ''
    parts = ['<div class="fv"><div class="lab">四视角</div>']
    for e in es:
        parts.append(
            f'<p class="fv-id"><code>{esc(e["id"])}</code>　{esc(e.get("cat",""))}：{esc(e.get("reason",""))}</p>'
            f'<ul class="fv-list">'
            f'<li><b>TH／Pali</b>：{esc(e.get("th_pali") or "无需对照")}</li>'
            f'<li><b>EN</b>：{esc(e.get("en") or "无需对照")}</li>'
            f'<li><b>规范</b>：{esc(e.get("norms") or "")}</li>'
            f'<li><b>CN 读者</b>：{esc(e.get("cn_reader") or "")}</li>'
            f'</ul>'
        )
    parts.append('</div>')
    return ''.join(parts)

blocks, n_chg, n_same = [], 0, 0
for fn in FILES:
    old, app, new = texts[fn]['old'], texts[fn]['app'], texts[fn]['new']
    blocks.append(f'<h2 id="{esc(fn)}">{esc(FILE_TITLES[fn])}</h2>')
    for a, b in para_spans(new):
        cap = (f'{fn} 第 {a+1}–{b+1} 行' if a != b else f'{fn} 第 {a+1} 行')
        o = '\n'.join(old[a:b+1]); ap = '\n'.join(app[a:b+1]); nt = '\n'.join(new[a:b+1])
        ch_app = (o != ap)
        if not ch_app:
            blocks.append(
                f'<details class="same"><summary>{esc(cap)}（未改）</summary>'
                f'<div class="text dim">{esc(nt)}</div></details>\n')
            n_same += 1
            continue
        es = edits_in('应用遍', fn, a, b)
        cats = []
        if es:
            cats.append(f"应用遍：{'、'.join(sorted({x['cat'] for x in es}))}（{'、'.join(x['id'] for x in es)}）")
        body = [f'<article class="chg"><h3>{esc(cap)}</h3><p class="meta">{esc("；".join(cats))}</p>']
        body.append(pair_html(o, ap, f'改前（起点 {BASE}）', f'改后（应用遍 {APP}）'))
        body.append(four_view(es))
        body.append('<p class="nx dim">N1 校未改（0 处，N 校结束）</p>')
        body.append('</article>\n')
        blocks.append(''.join(body))
        n_chg += 1

prompts = esc((ROUND / 'user-prompts.txt').read_text())

summary = (f'<h1>m-review-reader-C11 润色对照</h1><section>'
  f'<p>分支 <code>m-review-reader-C11</code>：起点 <code>{BASE}</code>（C10 交付）→ '
  f'开工 <code>c5ddc9a</code> → 应用遍 <code>{APP}</code> '
  f'→ N1 0 处（记录 <code>{N1_REC}</code>）。书稿终稿 <code>{APP}</code>；'
  f'套件同步提交 <code>{SYNC}</code>。全部本地提交，未推送，未开 C12。</p>'
  f'<p>范围：前置与各部篇首 15 个文件。标题冻结。三篇前言保留各自口吻。'
  f'不改 C04 已处理的 <code>titlepage.md</code>、<code>index.md</code>、<code>nav.md</code>、后记、书目、版权等。'
  f'交付格式以 B11 为准，同段各遍按 t45u 左右对照，段落下附四视角（t48u／t131u）。</p>'
  f'<p><b>应用遍</b>：{counts(recs["应用遍"])}（17 行：正文 18 处，脚注 0 处；'
  f'introduction 7、译者前言 5、主席前言 3、随喜 2、阿姜查雅萨罗前言 1）。</p>'
  f'<p><b>N1</b>：0 处，N 校结束（N=1）。</p>'
  f'<p>开放待决：无。</p>'
  '</section>')

status = """<section><h2>本批状态</h2>
<p><b>前置与各部篇首 15 个文件</b>。
<b>应用遍 18 处</b>（二次翻译腔 10、用词 5、不顺 3；17 行：正文 18 处、脚注 0 处）。
<b>N1 0 处</b>，N 校结束（N=1）。</p>
<p>本批对应 B01，属 C10–C21。不再以「应用遍 200 处」为指标，也不为凑数而改两可之句。已逐篇逐句品读全部 15 个文件。改动较少，是因为：本批约 17.0k 汉字且 B01 原文已较整；缩写表与经号体例不宜改写（0 处）；各部篇首多为扉页题词、偈颂或经文引录（0 处）；三篇前言各有口吻，只改不伤口吻的翻译腔与非术语「人类」。未为凑数而改通顺或两可之句。</p>
<p>已落实非术语「全人类／人类生命／人类的种种／人类共同／为……人类所善说」按语境改为「世人／人生／人的种种／人所共有／为天人及人所善说」；习语「人类文明」及身份／历史／传统名「佛教／佛教徒」保留。「对于／通过／加以／进行」等按语境理顺。</p>
<p>frozen_check（基线 <code>ab80e8b</code>，<code>--allow tools/latin-allow.json</code>）0 违规：脚注 2120／2120、AIPali 3300、内链 4325、硬换行 1540、列表项 2485；latin-allow 本批无新增；kramdown 0 警告；DOM 十五个范围文件与基线相同。wenyan_scan 0 处。「」= 0；标点相对基线 delta=0。check_list_patterns 与基线相同。脚注 introduction 19／19／19、译者前言 1／1／1，顺序一致。其他章节与基线无差异。标题未改。</p>
<p>开放待决：无。新规范：无。</p></section>
"""

prompts_sec = f'<details><summary>用户原始条目与派遣转达（t130u 续做 C11；默认收起）</summary><pre class="prompt">{prompts}</pre></details>'

sec1 = """<section><h2>一、照录用户要求：未直接采用或部分采纳</h2>
<p>标题全部冻结，未改。配图不改。C00–C10 已定章节未改。C04 已处理的 titlepage、index、nav、后记、书目、版权等未改。英语释义可换成中文法义词的，按 RT16-2 不直接改，本批未因此新开待决。「应用遍少于 200 处须自查」不再作为本批指标。三篇前言保留各自口吻，未改写为统一书面语。</p>
<p>t131u 视角一、二可写「无需对照」；触及意思的改动仍对照 EN（TH 材料按需要）。「即」「之」不作文言处理。blockquote 经文括号不是重点。列表另做整体审读。应用遍 18 处，未凑数；改动较少的原因已写在增量清单与本页「本批状态」。</p>
</section>"""

sec2 = """<section><h2>二、本批规范／词表变更</h2>
<p>无新开规范条文，亦未改 <code>glossary-final.csv</code>。本批落实已有规范与已决译名：</p>
<ul>
<li>二次翻译腔：「对于」「通过」「加以」「进行」等，按语境改为「对」「凭」或删去赘余成分。</li>
<li>用词：非术语「全人类／人类生命／人类」改为「世人／人生／人」；习语「人类文明」保留。</li>
</ul>
</section>"""

sec3 = """<section><h2>三、不改／暂不改（缘由）</h2>
<ul>
<li><b>配图、各级标题</b>：不改／冻结。</li>
<li><b>C00–C10 已定章节，以及 C04 已处理的 titlepage、index、nav、后记、书目、版权等</b>：未改。</li>
<li><b>缩写表与经号体例</b>（abbreviations.md）：专名、编号、表头不宜改写。</li>
<li><b>各部篇首扉页、偈颂、经文引录</b>：标题冻结，引文已顺，不改。</li>
<li><b>三篇前言的口吻</b>：阿姜查雅萨罗的评议与赞叹（如「做得非常出色」）、罗宾·摩尔的叙事、中文译者的礼敬文言、永育主席的正式礼敬（如「我感到非常高兴」），除上列翻译腔外不改。</li>
<li><b>习语「人类文明」</b>、随喜中书名里的「佛教」、自然用法的「依赖」：保留。</li>
<li><b>导论中作为身份／历史／传统名的「佛教／佛教徒／佛教经典」</b>，以及习语「心智能力」：保留。</li>
<li><b>「即」「之」</b>：不作文言处理。</li>
</ul></section>"""

pend_sec = ('<section><h2>四、待决事项（A／B、推荐；RT33-1）</h2>'
            '<p>本批无开放待决。当前 pending-items.md「开放」栏仍为「当前无开放待决」。</p>'
            '</section>')

style = (
    'body{background:#0f1115;color:#e6e6e6;font:15px/1.75 "Noto Sans CJK SC","PingFang SC",sans-serif;margin:0 auto;max-width:1400px;padding:24px}'
    'h1,h2,h3{color:#9cdcfe}h1{font-size:22px}h2{font-size:18px}h3{font-size:15px;margin:0 0 8px}'
    'article,section{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:12px 16px;background:#161a22}'
    'details{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:8px 16px;background:#161a22}summary{cursor:pointer;color:#9cdcfe;font-weight:600}'
    'details.same{background:#12151c;border-color:#252a33;margin:8px 0;padding:6px 16px}details.same summary{color:#8a94a6;font-weight:400}'
    '.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}.text{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:10px}'
    '.dim{color:#b0b4bc}.lab{color:#8aa;font-size:12px;margin-bottom:4px}.meta{color:#9aa3b2;font-size:13px;margin:0 0 8px}'
    '.nx{color:#9aa3b2;font-size:13px;margin:8px 0 4px}'
    '.fv{margin:8px 0 16px;padding:8px 12px;background:#12151c;border:1px solid #252a33;border-radius:6px}'
    '.fv-id{color:#c8c8c8;font-size:13px;margin:8px 0 4px}.fv-list{margin:0 0 8px;padding-left:20px;color:#c8c8c8;font-size:13px}'
    'ul{padding-left:20px}li{margin:6px 0}code{color:#ce9178}pre.prompt{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:12px;color:#c8c8c8}'
    + CSS
)

doc = (
    f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
    f'<title>m-review-reader-C11 润色对照</title><style>{style}</style></head><body>'
    + summary + status + prompts_sec + sec1 + sec2 + sec3 + pend_sec
    + f'<section><h2>五、全文对照（{BASE} → {APP}，15 个文件；改动段落 {n_chg}，未改段落 {n_same}）</h2>'
    '<p>有改动的段落左右对照、默认展开；同一段落内第一组为应用遍，其后 N 校若改了再列一组，未改只标「Nx 校未改」（t45u）。每组对照下附四视角（t48u）。未改段落默认折叠，点开可见终稿全文（t26u）。</p></section>'
    + ''.join(blocks) + '</body></html>'
)
Path(OUT).write_text(doc, encoding='utf-8')
print('ok', os.path.getsize(OUT), 'changed', n_chg, 'same', n_same)
