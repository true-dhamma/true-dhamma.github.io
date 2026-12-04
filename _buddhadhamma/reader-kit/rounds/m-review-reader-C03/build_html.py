#!/usr/bin/env python3
"""C03 dark full-context review HTML (B11 + t45u groups + t48u four perspectives).
用法: build_html.py OUT.html [SYNC_HASH]
范围：four-noble-truths.md 全文 ＋ appendix-citta-vinnana-mano.md 全文。
"""
import collections, html, os, json, subprocess, sys
from pathlib import Path

sys.path.insert(0, '/workspace/bd-thai-all/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/bd-thai-all'
ROUND = Path(__file__).resolve().parent
BASE = 'c1b7feb'
APP = '53e1ca4'
N1 = 'a20b398'
N2 = 'cf5015b'   # 书稿终稿（N3 0 处，书稿同此）
N3_REC = 'e478ea8'
FILES = ['four-noble-truths.md', 'appendix-citta-vinnana-mano.md']
OUT = sys.argv[1]
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'
esc = html.escape

def show(rev, fn):
    return subprocess.run(['git', '-C', REPO, 'show', f'{rev}:_buddhadhamma/{fn}'],
                          capture_output=True, text=True, check=True).stdout.splitlines()

texts = {}
for fn in FILES:
    old, app, n1, new = show(BASE, fn), show(APP, fn), show(N1, fn), show(N2, fn)
    assert len(old) == len(app) == len(n1) == len(new), (fn, len(old), len(app), len(n1), len(new))
    assert show(N3_REC, fn) == new
    texts[fn] = dict(old=old, app=app, n1=n1, new=new)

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

blocks, n_chg, n_same = [], 0, 0
for fn in FILES:
    old, app, n1, new = texts[fn]['old'], texts[fn]['app'], texts[fn]['n1'], texts[fn]['new']
    blocks.append(f'<h2 id="{esc(fn)}">{esc(fn)}</h2>')
    for a, b in para_spans(new):
        cap = (f'{fn} 第 {a+1}–{b+1} 行' if a != b else f'{fn} 第 {a+1} 行')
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
        body.append(mark(ch_n2, 'N2'))
        if ch_n2:
            body.append(pair_html(n1t, nt, f'改前（N1 {N1}）', f'改后（N2 {N2}）'))
            body.append(four_view(edits_in('N2', fn, a, b)))
        body.append('<p class="nx dim">N3 校未改（0 处，N 校结束）</p>')
        body.append('</article>\n')
        blocks.append(''.join(body))
        n_chg += 1

prompts = esc((ROUND / 'user-prompts.txt').read_text())

summary = (f'<h1>m-review-reader-C03 润色对照</h1><section>'
  f'<p>分支 <code>m-review-reader-C03</code>：起点 <code>{BASE}</code>（C02 交付）→ '
  f'开工 <code>2ce4220</code> → 应用遍 <code>{APP}</code> → N1 <code>{N1}</code> '
  f'→ N2 <code>{N2}</code> → N3 0 处（记录 <code>{N3_REC}</code>）。书稿终稿 <code>{N2}</code>；'
  f'套件同步提交 <code>{SYNC}</code>。全部本地提交，未推送，未开 C04。</p>'
  f'<p>范围：<code>four-noble-truths.md</code> 全文（第十九章）＋ <code>appendix-citta-vinnana-mano.md</code> 全文。'
  f'交付格式以 B11 为准，同段各遍按 t45u 左右对照，段落下附四视角（t48u／t131u）。</p>'
  f'<p><b>应用遍</b>：{counts(recs["应用遍"])}（184 行；章 173 处，附录 16 处）。</p>'
  f'<p><b>N1</b>：{counts(recs["N1"])}。</p>'
  f'<p><b>N2</b>：{counts(recs["N2"])}。</p>'
  f'<p><b>N3</b>：0 处，N 校结束（N=3）。</p>'
  f'<p>开放待决：无。</p>'
  '</section>')

status = """<section><h2>本批状态</h2>
<p><b>第十九章 four-noble-truths.md 全文 + 附录 appendix-citta-vinnana-mano.md 全文重读</b>。
<b>应用遍 189 处</b>（不顺 102、用词 47、二次翻译腔 40；184 行，其中章 173 处、附录 16 处）。
<b>N1 5 处</b>（不顺 2、二次翻译腔 3）。
<b>N2 3 处</b>（不顺 2、二次翻译腔 1）。<b>N3 0 处</b>，N 校结束（N=3）。</p>
<p>t130u 发现力自查：应用遍 189 处，低于 C00–C09「若少于 200 处须警惕」的警戒线。逐段逐句读完并做遗漏复查后确认：<b>文章本身已有较大平滑面，不是发现力不够</b>，未凑数。未改或少改的主要是经文引文、职责与三转术语表、四种类比表、附录二章节目录，以及已较顺的长段。本批约 24.4k 汉字，小于 C00–C02 单批体量。</p>
<p>翻译腔高频词（第十九章，改前→改后）：通过 28→13，提供 14→4，意味着 4→0，涉及 5→2，被称为 25→0，对于 5→0，一个 38→29，人类 26→10，心智 2→0，社区 1→0（改为「社群」，与 L841 统一），社群 2→3，：即 0→0。一种 21→21（逐处看过，属自然用法）。附录：佛教 1→0，被称为 2→0，对于 2→0。</p>
<p>R13-1：章内「佛教」53→9，「佛法」22→65。余 9 处为应保留：信仰身份与称谓（「信仰佛教的算命师」「佛教徒」）、学科称谓（「佛教学者」）、书名（《佛教戒律与比丘尼》）、冻结标题「## 佛教解决问题的方式」，以及 L835 作者对举——「佛法」（Buddha-Dhamma）含义较窄，「并未涵盖整个佛教」，完整总称是「法与律」。附录「佛教学习者」改为「学习佛法的人」。分号相对基线 delta=0（只记录）。「」= 0。
frozen_check（基线 <code>c1b7feb</code>，<code>--allow tools/latin-allow.json</code>）0 违规：脚注 2120／2120、AIPali 3300、内链 4325、硬换行 1540、列表项 2485；latin-allow 本批无新增；kramdown 0 警告；两篇 DOM 无差异；check_list_patterns 本批两篇 0。章脚注引用／定义／回链 28／28／28，附录 4／4／4，顺序一致。</p>
<p>PLAN-C 提示已逐处判断：L110 括注保留「（巴利；中文）」体例，叠用「即」改为「也就是」，「被称为中道」改为「称为中道」；L649「社区」改为「社群」，「智力需求」改为「智识需求」。开放待决：无。新规范：无。</p></section>
"""

prompts_sec = f'<details><summary>用户原始条目与派遣转达（t130u 续做 C03；默认收起）</summary><pre class="prompt">{prompts}</pre></details>'

sec1 = """<section><h2>一、照录用户要求：未直接采用或部分采纳</h2>
<p>t129u 经文引文六角括号：重点放在文字，不在本批统一括号。配图一律不改。t131u 视角一、二可写「无需对照」，本批标点、用词改动如实照写；触及意思的改动仍对照 TH／EN。</p>
<p>英语释义可换成中文法义词的，按 RT16-2 不直接改，本批未因此新开待决。</p>
<p>标题「## 佛教解决问题的方式」曾拟改为「佛法……」，因 frozen_check 冻结标题文本而保持原题；正文相关表述已统一为「佛法解决问题的方式」。</p>
</section>"""

sec2 = """<section><h2>二、本批规范／词表变更</h2>
<p>无新开规范条文，亦未改 <code>glossary-final.csv</code>。本批落实已有规范与已决译名：</p>
<ul>
<li>R13-1：教法立场、原则、修行、学习者处「佛教」改「佛法」；保留信仰身份、学科称谓、书名、冻结标题，以及 L835 与「整个佛教／法与律」的对举。</li>
<li>Dhamma-vinaya「法与律」（L835 作者原已如此，保留）。</li>
<li>T40-2／T40-5：解释性「即」改为「也就是」；「被称为」改为「称为」。</li>
<li>括注体例与全书一致，作「（巴利；中文）」；L110 判断见上。</li>
<li>心智→心（L383、L799）。「社区」与同章已有「社群」统一（L649）。</li>
<li>EN <i>rulership and enterprise</i> 不作工商业「企业」，作「统治与施政」（L609）。</li>
</ul>
</section>"""

sec3 = """<section><h2>三、不改／暂不改（缘由）</h2>
<ul>
<li><b>配图</b>：不改（RC-4），含三转十二行相表与「修行与发展」示意图。</li>
<li><b>blockquote 经文引文里的六角括号</b>：按 t129u／RC-3 不作重点，只改文字。</li>
<li><b>「信仰佛教的算命师」「佛教徒」「佛教学者」、书名中的「佛教」、L835「整个佛教」、冻结标题</b>：身份、学科、书名、作者对举或结构性冻结，保留。</li>
<li><b>剩余「通过」「提供」「涉及」「一种」「一个」「进行」</b>：均逐处看过，属自然用法（如「通过镇压而止息」「通过正当手段」「无法提供持久的满足」）。</li>
<li><b>「即」「之」</b>：不作文言处理（RC-1／t130u）。</li>
<li><b>附录二章节目录、职责与三转术语表、四种类比表</b>：已较顺，不硬改。</li>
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

# n_chg/n_same filled above
doc = (
    f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
    f'<title>m-review-reader-C03 润色对照</title><style>{style}</style></head><body>'
    + summary + status + prompts_sec + sec1 + sec2 + sec3 + pend_sec
    + f'<section><h2>五、全文对照（{BASE} → {N2}，第十九章全文及心、识、意附录；改动段落 {n_chg}，未改段落 {n_same}）</h2>'
    '<p>有改动的段落左右对照、默认展开；同一段落内第一组为应用遍，其后 N 校若改了再列一组，未改只标「Nx 校未改」（t45u）。每组对照下附四视角（t48u）。未改段落默认折叠，点开可见终稿全文（t26u）。</p></section>'
    + ''.join(blocks) + '</body></html>'
)
Path(OUT).write_text(doc, encoding='utf-8')
print('ok', os.path.getsize(OUT), 'changed', n_chg, 'same', n_same)
