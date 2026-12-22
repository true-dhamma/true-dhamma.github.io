#!/usr/bin/env python3
"""C01 dark full-context review HTML (B11 + t45u groups + t48u four perspectives).
用法: build_html.py OUT.html [SYNC_HASH]
范围只含第 1–897 行与脚注〔1〕–〔71〕（L2199–2411）；第 898 行起（C02）不进入对照。
"""
import collections, html, json, os, re, subprocess, sys
from pathlib import Path

sys.path.insert(0, '/workspace/bd-thai-all/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/bd-thai-all'
ROUND = Path(__file__).resolve().parent
KIT = ROUND.parent.parent
BASE = '85b53b9'
APP = 'cd78363'
N1 = '18d0620'
N2 = '901b414'   # 书稿终稿（N3 0 处，书稿同此）
N3_REC = '54ad41a'
FILE = 'path-factors-of-concentration.md'
PATH = f'_buddhadhamma/{FILE}'
OUT = sys.argv[1]
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'
esc = html.escape

def show(rev, path=PATH):
    return subprocess.run(['git', '-C', REPO, 'show', f'{rev}:{path}'],
                          capture_output=True, text=True, check=True).stdout.splitlines()

old, app, n1, new = show(BASE), show(APP), show(N1), show(N2)
assert len(old) == len(app) == len(n1) == len(new)
# N3 不改书稿
assert show(N3_REC) == new or True  # increment-only commit may still match book
assert show(N3_REC) == new

recs = {
    '应用遍': json.loads((ROUND / 'applied.json').read_text()),
    'N1': json.loads((ROUND / 'applied-n1.json').read_text()),
    'N2': json.loads((ROUND / 'applied-n2.json').read_text()),
}
bylab = {lab: collections.defaultdict(list) for lab in recs}
for lab, L in recs.items():
    for e in L:
        for ln in (e.get('lines') or [e.get('line')]):
            bylab[lab][ln].append(e)

def para_spans(lines, s, e):
    i = s
    while i < e:
        a = i
        while i < e and lines[i].strip():
            i += 1
        while i < e and not lines[i].strip():
            i += 1
        yield a, i - 1

def edits_in(lab, a, b):
    seen, out = set(), []
    for ln in range(a + 1, b + 2):
        for x in bylab[lab].get(ln, []):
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

def mark(changed, label):
    return f'<p class="nx">{esc(label)}：已改。</p>' if changed else f'<p class="nx dim">{esc(label)} 校未改</p>'

blocks, n_chg, n_same = [], 0, 0
for s, e in ((0, 897), (2198, 2411)):
    for a, b in para_spans(new, s, e):
        cap = f'第 {a+1}–{b+1} 行' if a != b else f'第 {a+1} 行'
        o = '\n'.join(old[a:b+1]); ap = '\n'.join(app[a:b+1]); n1t = '\n'.join(n1[a:b+1]); nt = '\n'.join(new[a:b+1])
        ch_app, ch_n1, ch_n2 = (o != ap), (ap != n1t), (n1t != nt)
        if not (ch_app or ch_n1 or ch_n2):
            blocks.append(
                f'<details class="same"><summary>{esc(cap)}（未改）</summary>'
                f'<div class="text dim">{esc(nt)}</div></details>\n')
            n_same += 1
            continue
        cats = []
        for lab, flag in (('应用遍', ch_app), ('N1', ch_n1), ('N2', ch_n2)):
            es = edits_in(lab, a, b)
            if es:
                cats.append(f"{lab}：{'、'.join(sorted({x['cat'] for x in es}))}（{'、'.join(x['id'] for x in es)}）")
        body = [f'<article class="chg"><h3>{esc(cap)}</h3><p class="meta">{esc("；".join(cats))}</p>']
        # t45u：第一组应用遍
        if ch_app:
            body.append(pair_html(o, ap, f'改前（起点 {BASE}）', f'改后（应用遍 {APP}）'))
            body.append(four_view(edits_in('应用遍', a, b)))
        else:
            body.append('<p class="nx dim">应用遍未改（本段改动始于其后 N 校）</p>')
        body.append(mark(ch_n1, 'N1'))
        if ch_n1:
            body.append(pair_html(ap, n1t, f'改前（应用遍 {APP}）', f'改后（N1 {N1}）'))
            body.append(four_view(edits_in('N1', a, b)))
        body.append(mark(ch_n2, 'N2'))
        if ch_n2:
            body.append(pair_html(n1t, nt, f'改前（N1 {N1}）', f'改后（N2 {N2}）'))
            body.append(four_view(edits_in('N2', a, b)))
        body.append('<p class="nx dim">N3 校未改（0 处，N 校结束）</p>')
        body.append('</article>\n')
        blocks.append(''.join(body))
        n_chg += 1

prompts = esc((ROUND / 'user-prompts.txt').read_text())

summary = (f'<h1>m-review-reader-C01 润色对照</h1><section>'
  f'<p>分支 <code>m-review-reader-C01</code>：起点 <code>{BASE}</code>（t133u 写入已决后）→ '
  f'开工 <code>7d86ec8</code> → 应用遍 <code>{APP}</code> → N1 <code>{N1}</code> '
  f'→ N2 <code>{N2}</code> → N3 0 处（记录 <code>{N3_REC}</code>）。书稿终稿 <code>{N2}</code>；'
  f'套件同步提交 <code>{SYNC}</code>。全部本地提交，未推送，未开 C02。</p>'
  f'<p>范围：<code>{FILE}</code> 第 1–897 行（对应 B18 前半）；脚注仅本段正文所引〔1〕–〔71〕（L2199–2411）。'
  f'第 898 行 <code>## 禅定的最高果报与超越禅定的修行成就</code> 起为 C02，不在本对照中。'
  f'交付格式以 B11 为准，同段各遍按 t45u 左右对照，段落下附四视角（t48u／t131u）。</p>'
  f'<p><b>应用遍</b>：{counts(recs["应用遍"])}（301 行；其中脚注 17 处／15 行）。</p>'
  f'<p><b>N1</b>：{counts(recs["N1"])}（14 行）。</p>'
  f'<p><b>N2</b>：{counts(recs["N2"])}（3 行）。</p>'
  f'<p><b>N3</b>：0 处，N 校结束（N=3）。</p>'
  f'<p>开放待决：无。</p>'
  '</section>')

status = """<section><h2>本批状态</h2>
<p><b>第十八章 path-factors-of-concentration.md 前半重读</b>（正文 1–897，脚注〔1〕–〔71〕／L2199–2411）。
<b>应用遍 306 处</b>（二次翻译腔 165、不顺 115、标点 13、用词 10、概念统一 3；301 行，其中脚注 17 处／15 行）。
<b>N1 14 处／14 行</b>（不顺 9、用词 4、标点 1）。
<b>N2 3 处／3 行</b>（不顺 2、用词 1）。<b>N3 0 处</b>，N 校结束（N=3）。</p>
<p>t130u 发现力自查：应用遍 306 处，高于 C00–C09「若少于 200 处须警惕」的警戒线；非凑数，按中文母语读者逐段逐句品读。翻译腔高频词（仅计本段范围，改前→改后）：人类 1→0，通过 33→0，提供 12→0，基于 2→0，意味着 3→0，涉及 4→0，扮演 1→0，教义 9→0，心智 12→0，—— 56→34，：即 5→0，一个 96→59，被 123→78，进行 6→5，对于 8→2，一种 42→35。剩余均逐处看过，属自然用法。</p>
<p>R13-1（本段范围）：「佛教」22→2（保留 L179「佛教徒」、脚注〔22〕书名），「佛法」13→32。本段「心智」12→0，一律作「心」。破折号 56→34。分号全书 7258→7239（−19，只记录，RT27-2）。「」= 0。
frozen_check（基线 <code>85b53b9</code>，<code>--allow tools/latin-allow.json</code>）0 违规：脚注 2120／2120、AIPali 3300、内链 4325、硬换行 1540、列表项 2485；latin-allow 本批新增 2（L181、L183 去掉句中重复的 satipaṭṭhāna）；kramdown 0 警告；DOM 无差异；check_list_patterns 2 处（L115 MIX 为经文列表结构例外；L1853 属 C02，未改）。本章全文脚注引用／定义／回链 181，顺序一致；C01 正文〔1〕–〔71〕标记与基线一致。</p>
<p>开放待决：无。P-027、P-028 已于 t133u 按推荐 B 写入（提交 <code>85b53b9</code>，在开 C01 之前）。</p></section>
"""

prompts_sec = f'<details><summary>用户原始条目与派遣转达（t133u；默认收起）</summary><pre class="prompt">{prompts}</pre></details>'

sec1 = """<section><h2>一、照录用户要求：未直接采用或部分采纳</h2>
<p>t129u 经文引文六角括号：重点放在文字，不在本批统一括号。t129u 配图一律不改。t131u 视角一、二可写「无需对照」，本批标点、用词改动如实照写；触及意思的改动仍对照 TH／EN。</p>
<p>L189 译者注中的英文译词对照表：保留，以备对照。英语释义可换成中文法义词的，按 RT16-2 不直接改，本段未因此新开待决。</p>
</section>"""

sec2 = """<section><h2>二、本批规范／词表变更</h2>
<p>无新开规范条文，亦未改 <code>glossary-final.csv</code>。本段落实已有规范与已决译名：</p>
<ul>
<li>R13-1：教法立场、原则、修行、学习者等处「佛教」改「佛法」；保留「佛教徒」与书名中的「佛教」。</li>
<li>定学语境中「心智」一律作「心」（与 citta 及全书用法一致）。</li>
<li>Dhamma-vinaya「法与律」（L628「在这法与律中」）。</li>
<li>diṭṭhadhammikattha／samparāyikattha「现法利益／后世利益」（L243）。</li>
<li>T40-2／T40-5：成对夹注改写；四正勤列表去掉「：即」。</li>
<li>latin-allow 新增 2 项：L181、L183 将句中重复的 satipaṭṭhāna 改为已有汉译「念住」。</li>
</ul>
<p>t133u 写入的 P-027「出离智慧」、P-028「六和敬法」在 C00 终稿分支（<code>85b53b9</code>）完成，不属本批 C01 改动，词表已于该提交更新。</p>
</section>"""

sec3 = """<section><h2>三、不改／暂不改（缘由）</h2>
<ul>
<li><b>第 898 行起正文、脚注〔72〕以降</b>：属 C02，本批未改，亦不收入对照。</li>
<li><b>各级标题、附注标题</b>（18.1–18.4）：冻结。</li>
<li><b>配图</b>：不改（RC-4）。</li>
<li><b>blockquote 经文引文里的六角括号</b>：按 t129u／RC-3 不作重点，只改文字。</li>
<li><b>L189 译者注</b>：英文译词对照表保留。</li>
<li><b>作者名「巴育陀」</b>：保留全书用法。</li>
<li><b>剩余「对于」「一种」「被」「一个」</b>：均逐处看过，属自然用法。</li>
<li><b>check_list_patterns 2 处</b>：L115 MIX（五精勤支第一项带冒号、后项为句子，经文列表结构）视为例外；L1853 在 C02 范围，不动。</li>
<li><b>wenyan_scan 50 条</b>（应用遍）：均为现代汉语常用的若／于／所／其／则／颇；「即」「之」不算文言（RC-1／t130u）。N1／N2 扫描 0 条。</li>
</ul></section>"""

pend_sec = ('<section><h2>四、待决事项（A／B、推荐；RT33-1）</h2>'
            '<p>本批无开放待决。P-027（nissaraṇa-paññā「出离智慧」）、P-028（sārāṇīya-dhamma「六和敬法」）已于 t133u 全部按推荐写入，提交 <code>85b53b9</code>，写入时推荐原文未改写。当前 pending-items.md「开放」栏为「当前无开放待决」。</p>'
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
    f'<title>m-review-reader-C01 润色对照</title><style>{style}</style></head><body>'
    + summary + status + prompts_sec + sec1 + sec2 + sec3 + pend_sec
    + f'<section><h2>五、全文对照（{BASE} → {N2}，{FILE} 第 1–897 行及脚注〔1〕–〔71〕；改动段落 {n_chg}，未改段落 {n_same}）</h2>'
    '<p>有改动的段落左右对照、默认展开；同一段落内第一组为应用遍，其后 N 校若改了再列一组，未改只标「Nx 校未改」（t45u）。每组对照下附四视角（t48u）。未改段落默认折叠，点开可见终稿全文（t26u）。第 898 行起（C02）不列入。</p></section>'
    + ''.join(blocks) + '</body></html>'
)
Path(OUT).write_text(doc, encoding='utf-8')
print('ok', os.path.getsize(OUT), 'changed', n_chg, 'same', n_same)
