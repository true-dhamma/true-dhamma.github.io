#!/usr/bin/env python3
"""t135u outstanding-unlock dark review HTML (B11 left/right + four perspectives).
用法: build_html.py OUT.html [SYNC_HASH]
"""
import collections, html, os, json, subprocess, sys, re
from pathlib import Path

sys.path.insert(0, '/workspace/bd-thai-all/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/bd-thai-all'
ROUND = Path('/workspace/bd-thai-all/_buddhadhamma/reader-kit/rounds/m-review-outstanding-unlock')
BASE = '3d1231bf882c3a53e39c6079b2a2e20ccb994d53'
CONTENT = 'f338a799aeb41dc6e443ecb4ee7d417cfe4f12be'
OUT = sys.argv[1]
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'
esc = html.escape

BOOK_FILES = [
    'authors-postscript.md','awakened-beings.md','calm-and-insight.md',
    'faith-and-confidence.md','four-noble-truths.md','happiness.md',
    'introduction.md','law-of-kamma.md','nav.md','nibbana-supreme-peace.md',
    'path-factors-of-concentration.md','path-factors-of-virtuous-conduct.md',
    'path-factors-of-wisdom.md','six-sense-spheres.md',
    'the-buddhist-teachings-on-desire.md','the-supernatural-and-the-divine.md',
    'three-characteristics.md','virtuous-friendship.md','wise-reflection.md',
]

def show(rev, fn):
    return subprocess.run(['git','-C',REPO,'show',f'{rev}:_buddhadhamma/{fn}'],
                          capture_output=True,text=True,check=True).stdout.splitlines()

def para_spans(lines):
    i,e=0,len(lines)
    while i<e:
        a=i
        while i<e and lines[i].strip():
            i+=1
        while i<e and not lines[i].strip():
            i+=1
        yield a,i-1

def pair_html(B,A,lab_l,lab_r):
    x,y,_=render_pair(B,A)
    assert strip_generated(x)==B and strip_generated(y)==A
    return (f'<div class="pair"><div><div class="lab">{esc(lab_l)}</div><div class="text">{x}</div></div>'
            f'<div><div class="lab">{esc(lab_r)}</div><div class="text">{y}</div></div></div>')

# load applied records
book=json.loads(Path('/workspace/unlock-work/applied-book.json').read_text())
dhm=json.loads(Path('/workspace/unlock-work/applied-dhamma.json').read_text())

def classify(tag):
    if tag.startswith('heading') or tag in ('cittakkhana-body','nav-appendix','yml-appendix'):
        return '标题／目录'
    if tag.startswith(('ab-','ci-','fc-','kamma-','vc-','wis-','vf-','wr-')):
        return 'sappurisa＝善士'
    return '原则 B（大小写）'

def perspectives(tag, old, new):
    cat=classify(tag)
    if cat=='标题／目录':
        return ('无需对照','无需对照','t135u 解锁标题／目录；改完后更新冻结基线','目录或标题与已决表述一致，不增不减原义。')
    if cat.startswith('sappurisa'):
        return ('已核 Pali sappurisa／asappurisa 等才改','EN righteous / virtuous person 等视语境','sappurisa＝善士；非对应词不改','术语与脚注、回指对齐，引文套语通顺。')
    return ('无需对照（仅拉丁大小写）','原则 B：括注／词头小写，专名与书名保留大写','原则 B；latin-allow 已登记','不改译义，只调头字母。')

# map file+substring to records for four-view
records=[]
for e in book+dhm:
    rec={'tag':e['tag'],'file':e['rel'] if not e['rel'].startswith('..') else '_data/docs/buddhadhamma.yml',
         'old':e['old'],'new':e['new'],'n':e['n'],'cat':classify(e['tag'])}
    rec['th'],rec['en'],rec['norms'],rec['cn']=perspectives(e['tag'],e['old'],e['new'])
    records.append(rec)

def recs_in(fn, text_old, text_new):
    out=[]
    for r in records:
        if r['file']!=fn: continue
        if r['old'] in text_old or r['new'] in text_new:
            out.append(r)
    return out

def four_view(es):
    if not es: return ''
    parts=['<div class="fv"><div class="lab">四视角</div>']
    for e in es:
        parts.append(
            f'<p class="fv-id"><code>{esc(e["tag"])}</code>　{esc(e["cat"])}</p>'
            f'<ul class="fv-list">'
            f'<li><b>TH／Pali</b>：{esc(e["th"])}</li>'
            f'<li><b>EN</b>：{esc(e["en"])}</li>'
            f'<li><b>规范</b>：{esc(e["norms"])}</li>'
            f'<li><b>CN 读者</b>：{esc(e["cn"])}</li>'
            f'</ul>'
        )
    parts.append('</div>')
    return ''.join(parts)

blocks=[]; n_chg=0; n_same=0; file_stats=[]
for fn in BOOK_FILES:
    old, new = show(BASE, fn), show(CONTENT, fn)
    # pad if needed
    if len(old)!=len(new):
        # still walk by new paras but map carefully; line counts should match
        pass
    chg_here=0; same_here=0
    blocks.append(f'<h2 id="f-{esc(fn)}">{esc(fn)}</h2>')
    # use new paras; if line counts differ, fall back to whole-file pair
    if len(old)!=len(new):
        o='\n'.join(old); nt='\n'.join(new)
        body=[f'<article class="chg"><h3>{esc(fn)}（行数变化 {len(old)}→{len(new)}）</h3>']
        body.append(pair_html(o,nt,f'改前（{BASE[:7]}）',f'改后（{CONTENT[:7]}）'))
        body.append(four_view(recs_in(fn,o,nt)))
        body.append('</article>')
        blocks.append(''.join(body)); n_chg+=1; chg_here=1
        file_stats.append((fn,chg_here,same_here)); continue
    for a,b in para_spans(new):
        cap=(f'{fn} 第 {a+1}–{b+1} 行' if a!=b else f'{fn} 第 {a+1} 行')
        o='\n'.join(old[a:b+1]); nt='\n'.join(new[a:b+1])
        if o==nt:
            # 本批跨多章，未改段落只计数、不写入折叠全文，以免审阅页过大。
            n_same+=1; same_here+=1
            continue
        es=recs_in(fn,o,nt)
        cats='；'.join(sorted({x['cat']+'（'+x['tag']+'）' for x in es})) if es else '行文改动'
        body=[f'<article class="chg"><h3>{esc(cap)}</h3><p class="meta">{esc(cats)}</p>']
        body.append(pair_html(o,nt,f'改前（起点 {BASE[:7]}）',f'改后（{CONTENT[:7]}）'))
        body.append(four_view(es))
        body.append('</article>\n')
        blocks.append(''.join(body)); n_chg+=1; chg_here+=1
    file_stats.append((fn,chg_here,same_here))

summary = (f'<h1>m-review-outstanding-unlock 对照</h1><section>'
  f'<p>分支 <code>m-review-outstanding-unlock</code>：起点 <code>{BASE}</code>（C21 交付）→ '
  f'书稿与指南 <code>{CONTENT}</code> → 套件同步提交 <code>{SYNC}</code>。全部本地提交，未推送。</p>'
  f'<p>用户 t135u：『全部按推荐，可以解锁修改。』暂时解开本批已授权的标题／目录锁定，改完后更新冻结基线并重新锁上。</p>'
  f'<p>对照范围：本书 43 MD 中有改动的章节（见下）及 <code>nav.md</code>。另改仓库根目录 <code>_data/docs/buddhadhamma.yml</code> 目录名（方案 C），不改附录页内标题。</p>'
  f'<p>开放待决：说话人标记、图与文不匹配、括注体例调研仍待后续短核。其余本批事项已决。</p>'
  '</section>')

status = f'''<section><h2>本批状态与计数</h2>
<p><b>应用操作</b>：书稿／目录 {sum(e["n"] for e in book)} 处（含标题、心识刹那、sappurisa、nav／yml）；原则 B 有把握处 {sum(e["n"] for e in dhm)} 处（Dhamma／Nibbāna 等头字母）。未为凑数而改两可之句。</p>
<p><b>校验</b>：kramdown 2120／2120，0 警告。frozen_check 对照 C21 基线 <code>3d1231b</code> 时，仅有两处已授权标题文本差异（附录四心识刹那、佛法解决问题的方式）；拉丁改动均已登记 latin-allow。更新冻结基线至 <code>{CONTENT[:7]}</code> 后 frozen_check 0 违规。脚注全书 2120／2120，AIPali 3300，内链 4325，硬换行 1540，列表项 2485。标点相对 C21 punct-baseline delta=0，「」=0。wenyan 本批改动 0。配图未改。未改 URL／ID／脚注数量／经号。</p>
<p>词表与指南已同步（sappurisa＝善士、心识刹那标题、原则 B、方案 C、nibbuta／P432 结案）。说话人标记仍开放。</p>
</section>'''

sec1 = '''<section><h2>一、已落实要项</h2>
<ul>
<li>附录四标题与同章正文「心刹那」→「心识刹那」（不误伤已是「心识刹那」者）。</li>
<li>「佛教解决问题的方式」→「佛法解决问题的方式」，正文原已统一，回指无另需改处。</li>
<li>sappurisa 统一为善士／非善士／善士之法（仅确认对应 Pali 时）。附注 13.1「善士与智者」、附注 17.6「非善士」及正文回指已同步。</li>
<li>原则 B：有把握的普通术语／中文括注／词头改小写；专名、书名、经名、三宝语境等保留。两可见报告。</li>
<li>nav.md 与 yml 目录作「附录：心、识、意」；页内 h1 与 title 仍保留巴利（方案 C）。index.md 未另列该附录目录名。</li>
</ul></section>'''

sec2 = '''<section><h2>二、明确不改（已决结案）</h2>
<ul>
<li>「培养对真相的热爱」「人类活动的机制」「人类的活动与成就」「解脱地受用欲乐」「附录五：无取般涅槃」。</li>
<li>第十一章已是「乐」，yml／nav 已同步。</li>
<li>nibbuta 正文「寂灭（nibbuta）」；不动经名 URL。P432 不改书。</li>
<li>说话人标记、图与文不匹配、括注体例调研：本批不做，仍开放。</li>
</ul></section>'''

style = (
    'body{background:#0f1115;color:#e6e6e6;font:15px/1.75 "Noto Sans CJK SC","PingFang SC",sans-serif;margin:0 auto;max-width:1400px;padding:24px}'
    'h1,h2,h3{color:#9cdcfe}h1{font-size:22px}h2{font-size:18px}h3{font-size:15px;margin:0 0 8px}'
    'article,section{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:12px 16px;background:#161a22}'
    'details{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:8px 16px;background:#161a22}summary{cursor:pointer;color:#9cdcfe;font-weight:600}'
    'details.same{background:#12151c;border-color:#252a33;margin:8px 0;padding:6px 16px}details.same summary{color:#8a94a6;font-weight:400}'
    '.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}.text{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:10px}'
    '.dim{color:#b0b4bc}.lab{color:#8aa;font-size:12px;margin-bottom:4px}.meta{color:#9aa3b2;font-size:13px;margin:0 0 8px}'
    '.fv{margin:8px 0 16px;padding:8px 12px;background:#12151c;border:1px solid #252a33;border-radius:6px}'
    '.fv-id{color:#c8c8c8;font-size:13px;margin:8px 0 4px}.fv-list{margin:0 0 8px;padding-left:20px;color:#c8c8c8;font-size:13px}'
    'ul{padding-left:20px}li{margin:6px 0}code{color:#ce9178}'
    + CSS
)

toc='<section><h2>章节改动一览</h2><ul>'+''.join(
    f'<li><a href="#f-{esc(fn)}">{esc(fn)}</a>：改动段落 {c}，未改段落 {s}</li>'
    for fn,c,s in file_stats
)+'</ul></section>'

doc=(f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
     f'<title>m-review-outstanding-unlock 对照</title><style>{style}</style></head><body>'
     + summary + status + sec1 + sec2 + toc
     + f'<section><h2>三、左右对照（{BASE[:7]} → {CONTENT[:7]}；改动段落 {n_chg}，未改段落 {n_same}）</h2>'
     '<p>有改动的段落左右对照、默认展开，段落下附四视角。未改段落仅在各章一览中计数，不逐段折叠收录（本批跨多章）。</p></section>'
     + ''.join(blocks) + '</body></html>')
Path(OUT).write_text(doc, encoding='utf-8')
print('ok', os.path.getsize(OUT), 'changed', n_chg, 'same', n_same)
for fn,c,s in file_stats:
    if c: print(f'  {fn}: {c} chg / {s} same')
