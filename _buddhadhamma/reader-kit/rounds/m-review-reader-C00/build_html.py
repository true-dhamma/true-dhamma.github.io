#!/usr/bin/env python3
"""C00 dark full-context review HTML (B11 + t45u groups + t48u four perspectives).
用法: build_html.py OUT.html [SYNC_HASH]
"""
import collections, html, json, os, re, subprocess, sys
from pathlib import Path

sys.path.insert(0, '/workspace/bd-thai-all/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/bd-thai-all'
ROUND = Path(__file__).resolve().parent
KIT = ROUND.parent.parent
BASE = '002b4e5'
APP = '9d444fc'
N1 = 'e06b430'
N2 = '2389036'   # 书稿终稿（N3 0 处，书稿同此）
N3_REC = '197265b'
FILE = 'path-factors-of-virtuous-conduct.md'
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

END = len(new)
blocks, n_chg, n_same = [], 0, 0
for a, b in para_spans(new, 0, END):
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

# pending
pi = (KIT / 'pending-items.md').read_text()
i = pi.index('### P-027'); j = pi.index('## 已决', i)
pend_md = pi[i:j].strip()

def md_block(s):
    out, inlist = [], False
    for l in s.splitlines():
        if l.startswith('### '):
            if inlist: out.append('</ul>'); inlist = False
            out.append(f'<h3>{esc(l[4:])}</h3>')
        elif l.startswith('- '):
            if not inlist: out.append('<ul>'); inlist = True
            out.append(f'<li>{esc(l[2:]).replace("**", "")}</li>')
        elif l.strip():
            if inlist: out.append('</ul>'); inlist = False
            out.append(f'<p>{esc(l).replace("**", "")}</p>')
    if inlist: out.append('</ul>')
    return ''.join(out)

prompts = esc((ROUND / 'user-prompts.txt').read_text())

summary = (f'<h1>m-review-reader-C00 润色对照</h1><section>'
  f'<p>分支 <code>m-review-reader-C00</code>：起点 <code>{BASE}</code>（reader-main）→ '
  f'开工 <code>06a0baa</code>、<code>3af87f1</code> → 应用遍 <code>{APP}</code> → N1 <code>{N1}</code> '
  f'→ N2 <code>{N2}</code> → N3 0 处（记录 <code>{N3_REC}</code>）。书稿终稿 <code>{N2}</code>；'
  f'套件同步提交 <code>{SYNC}</code>。全部本地提交，未推送，未开 C01。</p>'
  f'<p>范围：<code>{FILE}</code> 全章（正文第 1–1880 行，脚注第 1882–2384 行；对应 B17）。'
  f'交付格式以 B11 为准，同段各遍按 t45u 左右对照，段落下附四视角（t48u／t131u）。</p>'
  f'<p><b>应用遍</b>：{counts(recs["应用遍"])}（751 行；其中脚注 100 处／81 行）。</p>'
  f'<p><b>N1</b>：{counts(recs["N1"])}（32 行）。</p>'
  f'<p><b>N2</b>：{counts(recs["N2"])}（3 行）。</p>'
  f'<p><b>N3</b>：0 处，N 校结束（N=3）。</p>'
  f'<p>开放待决 2 条：P-027、P-028（见第四节）。因有开放待决，交付后停下，不开 C01。</p>'
  '</section>')

status = '''<section><h2>本批状态</h2>
<p><b>第十七章 path-factors-of-virtuous-conduct.md 全章重读</b>（正文 1–1880，脚注 1882–2384）。
<b>应用遍 881 处</b>（二次翻译腔 563、不顺 155、概念统一 57、标点 45、用词 35、体例 21、过于文言 5；751 行，其中脚注 100 处／81 行）。
<b>N1 34 处／32 行</b>（用词 13、标点 10、概念统一 8、二次翻译腔 2、不顺 1）。
<b>N2 3 处／3 行</b>（不顺 2、用词 1）。<b>N3 0 处</b>，N 校结束（N=3）。</p>
<p>t130u 发现力自查：应用遍 881 处，高于 200 的警戒线。翻译腔高频词（改前→改后）：人类 45→8，通过 93→2，提供 34→1，基于 15→0，意味着 10→0，涉及 3→0，扮演 2→0，—— 119→3，教义 47→1，心智 7→0，社区 1→0，一个 179→53，被 169→47，进行 6→2，对于 19→1，一种 63→31。剩余均逐处看过，属自然用法。</p>
<p>R13-1：本章「佛教」156→99，「佛法」78→106。破折号 119→3。分号全书 7287→7258（−29，只记录，RT27-2）。「」= 0。
frozen_check（<code>002b4e5</code>，<code>--allow tools/latin-allow.json</code>）0 违规：脚注 2120／2120、AIPali 3300、内链 4325、硬换行 1540、列表项 2485；latin-allow 13（应用遍 12＋N1 L1217）；kramdown 0 警告；DOM 无差异；check_list_patterns 4 处（L92、98、305、1247，均为例外）。本章脚注引用／定义／回链 168，顺序一致。</p>
<p>开放待决 P-027、P-028，推荐在用户确认前不写入（全文见第四节）。</p></section>
'''

prompts_sec = f'<details><summary>用户原始条目与派遣转达（t129u／t130u／t131u；默认收起）</summary><pre class="prompt">{prompts}</pre></details>'

sec1 = '''<section><h2>一、照录用户要求：未直接采用或部分采纳</h2>
<p>t129u 经文引文六角括号：重点放在文字，不在本批统一括号。t129u 配图一律不改；本章未发现须记录的图文不一致。t131u 视角一、二可写「无需对照」，本批标点、用词、体例改动如实照写；触及意思的改动仍对照 TH／EN。</p>
<p>L1763「一般人的理解」与 EN “not accepted by Buddhist scholars” 不一致，泰文原文（第十一章）手头没有，未改，列为疑点。</p>
</section>'''

sec2 = '''<section><h2>二、本批规范／词表变更</h2>
<p>无新开规范条文。本章决定并写入 <code>glossary-final.csv</code>（标〔m-review-reader-C00〕）的译名：</p>
<ul>
<li>gihi-vinaya「在家戒律」（与本章附注 17.5 冻结标题一致；注明他章或作居士戒律／居士律）</li>
<li>āgāriya-vinaya「居士戒律」（新条）</li>
<li>dhamma-cariyā「法行」；kamma-kilesa「行为垢染」；apāya-mukha「衰败之门」</li>
<li>agati「偏袒」；pamādaṭṭhāna「放逸之因」</li>
<li>pañca-sikkhāpada「五学处」（与 pañca-sīla「五戒」分开）</li>
<li>dhammavinaya「法与律」；dhamma-sāmaggī「诸法和合」；maṅgala「吉祥」</li>
<li>brahma-daṇḍa「梵罚」；pāpima「波旬」；uttarimanussa-dhamma「上人法」（新条）</li>
</ul>
<p>另在本章统一、未一律新开词表条的：samparāyikattha「后世利益」、diṭṭhadhammikattha「现法利益」；sikkhāpada「学处」；「技艺和学问」；「作护法」；「诤事」；「羯磨／白羯磨」；长老三类「生长老／法长老／假名长老」；sāvaka-saṅgha「声闻僧团」、ariya-saṅgha「圣僧团」（N1 与他章、词表对齐）。latin-allow 增 13 项（R12-6 重复括注删去 12 处，N1 正文 Vinaya 改「律」1 处）。</p>
</section>'''

sec3 = '''<section><h2>三、不改／暂不改（缘由）</h2>
<ul>
<li><b>各级标题、附注标题</b>（如 17.5「在家戒律」）：冻结。L1456 标题「弘扬佛法与增进社群福祉的方法」不改。</li>
<li><b>配图</b>：不改（RC-4）；本章未发现须记录的图文不一致。</li>
<li><b>blockquote 经文引文里的六角括号</b>：按 t129u／RC-3 不作重点，只改文字。</li>
<li><b>中文对得上巴利或泰文、与 EN 不同的</b>：L1814 adiṭṭhaṃ diṭṭhaṃ；脚注〔62〕「村边的池塘」；L1751 vinaya-desanā 只见于极晚期典籍（按泰文）。</li>
<li><b>L1763</b>「一般人的理解」与 EN 不一致；泰文（第十一章）未对照，列为疑点，不改。</li>
<li><b>L1845「正行」</b>：译 supaṭipanno，不是 dhamma-cariyā。</li>
<li><b>剩余「人类」</b>：均为「人类社会」「人类文明」「全人类」等实指。</li>
<li><b>L1591 经文「提供如法的守护」</b>：经文引文，用语自然。</li>
<li><b>check_list_patterns 4 处</b>：L92、L98 是经文句子作列表项（L98 起点已标记）；L305 是脚注属性 <code>{:id=</code> 冒号误报；L1247 起点已有。均为例外。</li>
<li><b>wenyan_scan 97 条</b>：均为现代汉语常用的所／则／于／其／者／若／此／乃；「即」「之」不算文言（RC-1／t130u）。</li>
<li><b>P-027、P-028</b>：按 RT16-2／待决规则不写入，见第四节。</li>
<li><b>锁定范围外只记录、未改</b>：附注 17.5 列表 L1350「六种毁灭之途」（应按已决作「衰败之门」）、L1354 末项「以及“四摄事”」（T40-3）；L1384「在家社群」。</li>
</ul></section>'''

pend_sec = ('<section><h2>四、待决事项（A／B、推荐；RT33-1）</h2>'
            '<p>开放 2 条，推荐在用户确认之前不写入书稿。每条列出位置、现文、各选项改后原文、推荐与理由。</p>'
            + md_block(pend_md) + '</section>')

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
    f'<title>m-review-reader-C00 润色对照</title><style>{style}</style></head><body>'
    + summary + status + prompts_sec + sec1 + sec2 + sec3 + pend_sec
    + f'<section><h2>五、全文对照（{BASE} → {N2}，{FILE} 全章；改动段落 {n_chg}，未改段落 {n_same}）</h2>'
    '<p>有改动的段落左右对照、默认展开；同一段落内第一组为应用遍，其后 N 校若改了再列一组，未改只标「Nx 校未改」（t45u）。每组对照下附四视角（t48u）。未改段落默认折叠，点开可见终稿全文（t26u）。</p></section>'
    + ''.join(blocks) + '</body></html>'
)
Path(OUT).write_text(doc, encoding='utf-8')
print('ok', os.path.getsize(OUT), 'changed', n_chg, 'same', n_same)
