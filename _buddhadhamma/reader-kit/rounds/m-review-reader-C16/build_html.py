#!/usr/bin/env python3
"""C16 dark full-context review HTML (B11 + t45u groups + t48u four perspectives).
用法: build_html.py OUT.html [SYNC_HASH]
范围：nibbana-supreme-peace.md（第六章）全篇。
"""
import collections, html, os, json, subprocess, sys
from pathlib import Path

sys.path.insert(0, '/workspace/bd-thai-all/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/bd-thai-all'
ROUND = Path('/workspace/bd-thai-all/_buddhadhamma/reader-kit/rounds/m-review-reader-C16')
BASE = '4c288d17ac73cfdd051685bd99084d3d6b85cb02'
APP = 'da2189b'
N1 = '97e1f02'   # 书稿终稿（N2 0 处，书稿同此）
N2_REC = '51dcfb3'
FILE = 'nibbana-supreme-peace.md'
RANGES = [(1, 1604)]
OUT = sys.argv[1]
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'
esc = html.escape

def show(rev):
    return subprocess.run(['git', '-C', REPO, 'show', f'{rev}:_buddhadhamma/{FILE}'],
                          capture_output=True, text=True, check=True).stdout.splitlines()

old, app, n1, new = show(BASE), show(APP), show(N1), show(N1)
assert len(old) == len(app) == len(n1) == len(new)
assert show(N2_REC) == new
texts = {FILE: dict(old=old, app=app, n1=n1, new=new)}

recs = {
    '应用遍': json.loads((ROUND / 'applied-apply.json').read_text()),
    'N1': json.loads((ROUND / 'applied-n1.json').read_text()),
    'N2': json.loads((ROUND / 'applied-n2.json').read_text()),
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

def mark(changed, label):
    return f'<p class="nx">{esc(label)}：已改。</p>' if changed else f'<p class="nx dim">{esc(label)} 校未改</p>'

def in_scope(a, b):
    for lo, hi in RANGES:
        if a+1 >= lo and b+1 <= hi:
            return True
    return False

blocks, n_chg, n_same = [], 0, 0
fn = FILE
old, app, n1, new = texts[fn]['old'], texts[fn]['app'], texts[fn]['n1'], texts[fn]['new']
blocks.append(f'<h2 id="body">nibbana-supreme-peace.md 正文</h2>')
body_done = False
for a, b in para_spans(new):
    if not in_scope(a, b):
        continue
    if a+1 >= 1237 and not body_done:
        blocks.append('<h2 id="notes">脚注〔1〕–〔123〕（L1237–1604）</h2>')
        body_done = True
    cap = (f'{fn} 第 {a+1}–{b+1} 行' if a != b else f'{fn} 第 {a+1} 行')
    o = '\n'.join(old[a:b+1]); ap = '\n'.join(app[a:b+1]); n1t = '\n'.join(n1[a:b+1]); nt = '\n'.join(new[a:b+1])
    ch_app, ch_n1 = (o != ap), (ap != n1t)
    if not (ch_app or ch_n1):
        blocks.append(
            f'<details class="same"><summary>{esc(cap)}（未改）</summary>'
            f'<div class="text dim">{esc(nt)}</div></details>\n')
        n_same += 1
        continue
    cats = []
    for lab, flag in (('应用遍', ch_app), ('N1', ch_n1)):
        es = edits_in(lab, fn, a, b)
        if es:
            cats.append(f"{lab}：{'、'.join(sorted({x['cat'] for x in es}))}（{'、'.join(x['id'] for x in es)}）")
    body = [f'<article class="chg"><h3>{esc(cap)}</h3><p class="meta">{esc("；".join(cats))}</p>']
    if ch_app:
        body.append(pair_html(o, ap, f'改前（起点 {BASE}）', f'改后（应用遍 {APP}）'))
        body.append(four_view(edits_in('应用遍', fn, a, b)))
    else:
        body.append('<p class="nx dim">应用遍未改（本段改动始于其后 N 校）</p>')
    body.append(mark(ch_n1, 'N1'))
    if ch_n1:
        body.append(pair_html(ap, n1t, f'改前（应用遍 {APP}）', f'改后（N1 {N1}）'))
        body.append(four_view(edits_in('N1', fn, a, b)))
    body.append('<p class="nx dim">N2 校未改（0 处，N 校结束）</p>')
    body.append('</article>\n')
    blocks.append(''.join(body))
    n_chg += 1

prompts = esc((ROUND / 'user-prompts.txt').read_text())

summary = (f'<h1>m-review-reader-C16 润色对照</h1><section>'
  f'<p>分支 <code>m-review-reader-C16</code>：起点 <code>{BASE}</code>（C15 交付）→ '
  f'开工 <code>b2c5274</code> → 应用遍 <code>{APP}</code> → N1 <code>{N1}</code> '
  f'→ N2 0 处（记录 <code>{N2_REC}</code>）。书稿终稿 <code>{N1}</code>；'
  f'套件同步提交 <code>{SYNC}</code>。全部本地提交，未推送，未开 C17。</p>'
  f'<p>范围：<code>nibbana-supreme-peace.md</code>（第六章：涅槃）全篇（1604 行）。'
  f'交付格式以 B11 为准，同段各遍按 t45u 左右对照，段落下附四视角（t48u／t131u）。</p>'
  f'<p><b>应用遍</b>：{counts(recs["应用遍"])}（103 行：正文 98 处，脚注 5 处）。</p>'
  f'<p><b>N1</b>：{counts(recs.get("N1") or [])}（书稿终稿）。</p>'
  f'<p><b>N2</b>：0 处，N 校结束（N=2）。</p>'
  f'<p>开放待决：无。</p>'
  '</section>')

status = """<section><h2>本批状态</h2>
<p><b>nibbana-supreme-peace.md 全篇</b>。
<b>应用遍 103 处</b>（翻译腔 73、用词 30；103 行：正文 98 处、脚注 5 处）。
<b>N1 6 处</b>（顺畅 6；书稿终稿）。
<b>N2 0 处</b>，N 校结束（N=2）。</p>
<p>本批对应 B06，属 C10–C21。不再以「应用遍 200 处」为指标，也不为凑数而改两可之句。本章是涅槃专章，法义 dense，已以中文母语读者逐段逐句品读，并对照 B10/B11、C00–C15 的发现标准，特别留心涅槃术语统一与翻译腔。应用遍 103 处，未凑数。范围内正文与脚注已逐句读完；确信应改的均已写入。未改者主要包括自然用法的「提供」，已决译名「无余依涅槃」「无取般涅槃（anupādā-parinibbāna）」「最后心」「至上安乐（parama-sukha）」及「至上者／至上实相／至上我」等按法义保留的用语。未为凑数而改通顺或两可之句。C00–C15 已定章节未改。</p>
<p>已落实 T40-5「被称为」改为「称为」（经文、义注与脚注）。非术语「人类」改为「人／人的」，与「天人」对举者改为「人」；「心智」改为「心的／心中的」，N1 再将两处「心中的概念／形象」收为「心理概念／心理形象」。附录三定义句将 carima(ka)-citta／viññāṇa 的解释语统一为「最后心／最后识」。anupādisesa-nibbāna 本作「无余依涅槃」，与 anupādā-parinibbāna「无取般涅槃」区分；标题「附录五：无取般涅槃」冻结未改。「对于／通过／依赖于／至关重要／意味着／旨在／涉及／发挥作用／视为」等按语境理顺。N1 另收紧四处应用遍改后稍硬的句子。</p>
<p>frozen_check（基线 <code>4c288d1</code>，<code>--allow tools/latin-allow.json</code>）0 违规：脚注 2120／2120、AIPali 3300、内链 4325、硬换行 1540、列表项 2485；latin-allow 本批无新增；kramdown 0 警告；DOM 与基线相同。wenyan_scan 应用遍、N1 均为 0。「」= 0；标点相对基线 delta=0。check_list_patterns 与基线相同（仅既有 L81–84 MIX）。脚注 123／123／123，顺序一致。其他章节与基线无差异。标题未改。配图（L9、L1235）未改。</p>
<p>开放待决：无。新规范：无。</p></section>
"""

prompts_sec = f'<details><summary>用户原始条目与派遣转达（t130u 续做 C16；默认收起）</summary><pre class="prompt">{prompts}</pre></details>'

sec1 = """<section><h2>一、照录用户要求：未直接采用或部分采纳</h2>
<p>标题全部冻结，未改（含「附录五：无取般涅槃」，该标题指 anupādā-parinibbāna，与已决译名 anupādisesa-nibbāna「无余依涅槃」本非一词）。配图不改。C00–C15 已定章节未改。英语释义可换成中文法义词的，按 RT16-2 不直接改，本批未因此新开待决。「应用遍少于 200 处须自查」不再作为本批指标。N2 为 0 处，已单独提交标明 N 校结束。</p>
<p>t131u 视角一、二可写「无需对照」；触及意思的改动仍对照 EN（TH 材料按需要）。「即」「之」不作文言处理。blockquote 经文括号不是重点；EN 用圆括号则中文也用圆括号。列表另做整体审读。应用遍 103 处，未凑数。</p>
</section>"""

sec2 = """<section><h2>二、本批规范／词表变更</h2>
<p>无新开规范条文，亦未改 <code>glossary-final.csv</code>。本批落实已有规范与已决译名：</p>
<ul>
<li>T40-5：解释性「被称为」改为「称为」（经文、义注与脚注）。</li>
<li>二次翻译腔：「对于」「通过」「依赖于」「至关重要」「意味着」「旨在」「涉及」「发挥作用」「视为」等，按语境改为「对」「凭／经／以／由／因／用／透过」「依赖」「极为重要」「是指」「是为了」「关乎／要……」「起作用」「看作」等。</li>
<li>用词：非术语「人类」改为「人／人的」；与「天人」对举的「人类」改为「人」。「心智」改为「心的／心中的」。附录三将 carima(ka)-citta／viññāṇa 的解释语统一为「最后心／最后识」。</li>
<li>顺畅：N1 收紧六处应用遍改后稍硬或叠字的句子。</li>
</ul>
</section>"""

sec3 = """<section><h2>三、不改／暂不改（缘由）</h2>
<ul>
<li><b>配图、各级标题</b>：不改／冻结（含「附录五：无取般涅槃」）。</li>
<li><b>C00–C15 已定章节</b>：未改。</li>
<li><b>已决译名</b>：anupādisesa-nibbāna 作「无余依涅槃」；anupādā-parinibbāna 作「无取般涅槃」，二者不混；carimaka-citta 作「最后心」。本章未见 maraṇāsanna，无需改写。</li>
<li><b>「至上安乐」（parama-sukha）及「至上寂静／至上者／至上实相／至上我」等</b>：按原文法义／巴利保留，不单看英文用词改写。</li>
<li><b>自然用法的「提供」</b>：八处保留。</li>
<li><b>业、涅槃、有余依／无余依、般涅槃、思、苦、安乐等既有统一译名</b>：不改。</li>
<li><b>「即」「之」</b>：不作文言处理。</li>
<li><b>既有 list pattern（L81–84 MIX）</b>：不改结构。</li>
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
    f'<title>m-review-reader-C16 润色对照</title><style>{style}</style></head><body>'
    + summary + status + prompts_sec + sec1 + sec2 + sec3 + pend_sec
    + f'<section><h2>五、全文对照（{BASE} → {N1}，nibbana-supreme-peace.md 全篇；改动段落 {n_chg}，未改段落 {n_same}）</h2>'
    '<p>有改动的段落左右对照、默认展开；同一段落内第一组为应用遍，其后 N 校若改了再列一组，未改只标「Nx 校未改」（t45u）。每组对照下附四视角（t48u）。未改段落默认折叠，点开可见终稿全文（t26u）。</p></section>'
    + ''.join(blocks) + '</body></html>'
)
Path(OUT).write_text(doc, encoding='utf-8')
print('ok', os.path.getsize(OUT), 'changed', n_chg, 'same', n_same)
