#!/usr/bin/env python3
"""t25u B11 dark full-context review HTML (t26u: unchanged paragraphs folded).
用法: build_html.py OUT.html SYNC_HASH"""
import collections, html, json, os, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, '/workspace/true-dhamma/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/true-dhamma'
ROUND = Path(__file__).resolve().parent
KIT = ROUND.parent.parent
BASE = 'fca01b1'                     # B10 交付终点
FILE = 'the-buddhist-teachings-on-desire.md'; PATH = f'_buddhadhamma/{FILE}'
PASSES = [('应用遍', '3a1c1e6', 'applied.json'), ('N1', 'cc6b611', 'applied-n1.json')]
N2 = None                            # N2 0 处，无提交
RT35 = ('ebe8724', 'bf3f825')        # RT35-1 回看
T38 = '659a1bc'                      # t38u P-015 写入
BOOK = 'eea8c08'                     # 撤回 RJ-05 后的书稿终稿
OUT = sys.argv[1]; SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'
esc = html.escape

def show(rev, path=PATH):
    return subprocess.run(['git','-C',REPO,'show',f'{rev}:{path}'],capture_output=True,text=True,check=True).stdout.splitlines()

def diff_lines(a, b):
    assert len(a) == len(b); return [i+1 for i in range(len(a)) if a[i] != b[i]]


# 范围断言
old, new = show(BASE), show(BOOK)
assert len(old) == len(new)
assert show(PASSES[-1][1]) == show(N2) if N2 else True
RJ_ALL = json.loads((ROUND/'applied-rt35.json').read_text())
RJ = [e for e in RJ_ALL if e.get('status') != 'withdrawn']
RJ_WITHDRAWN = [e for e in RJ_ALL if e.get('status') == 'withdrawn']
W38 = json.loads((ROUND/'applied-t38u.json').read_text())
for f in ('calm-and-insight.md', 'dependent-origination.md'):
    assert diff_lines(show(BASE, f'_buddhadhamma/{f}'), show(BOOK, f'_buddhadhamma/{f}')) == sorted(e['line'] for e in RJ if e['file'] == f)
END = len(new)

recs = {lab: json.loads((ROUND/f).read_text()) for lab,_,f in PASSES}
recs['RT35-1 回看'] = [e for e in RJ if e['file'] == FILE]
recs['t38u'] = W38
bylab = {lab: collections.defaultdict(list) for lab in recs}
for lab, L in recs.items():
    for e in L:
        for ln in (e.get('lines') or [e.get('line')]):
            bylab[lab][ln].append(e)

def para_spans(lines, s, e):
    i = s
    while i < e:
        a = i
        while i < e and lines[i].strip(): i += 1
        while i < e and not lines[i].strip(): i += 1
        yield a, i-1

def meta(a, b):
    out = []
    for lab in recs:
        es = [x for ln in range(a+1, b+2) for x in bylab[lab].get(ln, [])]
        if es:
            out.append(f"{lab}：{'、'.join(sorted({x['cat'] for x in es}))}（{'、'.join(sorted({x['id'] for x in es}))}）")
    return '；'.join(out)

def pair(B, A, cap, sub, lab_l, lab_r):
    x, y, _ = render_pair(B, A)
    assert strip_generated(x) == B and strip_generated(y) == A
    return (f'<article class="chg"><h3>{esc(cap)}</h3><p class="meta">{esc(sub)}</p>'
            f'<div class="pair"><div><div class="lab">{lab_l}</div><div class="text">{x}</div></div>'
            f'<div><div class="lab">{lab_r}</div><div class="text">{y}</div></div></div></article>\n')

blocks = []; n_chg = n_same = 0
for a, b in para_spans(new, 0, END):
    cap = f'第 {a+1}–{b+1} 行' if a != b else f'第 {a+1} 行'
    if old[a:b+1] != new[a:b+1]:
        blocks.append(pair('\n'.join(old[a:b+1]), '\n'.join(new[a:b+1]), cap, meta(a, b), f'改前（{BASE}，B10 交付）', f'改后（{BOOK} 终稿）')); n_chg += 1
    else:
        blocks.append(f'<details class="same"><summary>{esc(cap)}（未改）</summary><div class="text dim">{esc(chr(10).join(new[a:b+1]))}</div></details>\n'); n_same += 1

def counts(L):
    c = collections.Counter(e['cat'] for e in L)
    return (f"{len(L)} 处（" + '、'.join(f'{k} {v}' for k, v in c.most_common()) + '）') if L else '0 处'

# N1 单独对照
o, n = show(PASSES[0][1]), show(PASSES[1][1]); arts = []
for a, b in para_spans(n, 0, END):
    if o[a:b+1] != n[a:b+1]:
        arts.append(pair('\n'.join(o[a:b+1]), '\n'.join(n[a:b+1]), f'第 {a+1}–{b+1} 行' if a != b else f'第 {a+1} 行', meta(a, b), f'改前（应用遍 {PASSES[0][1]}）', f'改后（N1 {PASSES[1][1]}）'))
n1_sec = (f'<section><h2>六、N 校逐次对照</h2><p><b>N1</b>（{PASSES[0][1]} → {PASSES[1][1]}，完整 reader 规范，范围为应用遍改动的 421 行及必要上下文）：{len(arts)} 段，{counts(recs["N1"])}。</p>'
          f'<p><b>N2</b>（完整 reader 规范，范围为 N1 改动的 13 行及前后句）：0 处新措辞，N 校结束（N=2），无提交。</p></section>' + ''.join(arts))

# RT35-1 回看（单列）
rj = []
for e in RJ:
    rj.append(pair(e['old_line'], e['new_line'], f'{e["file"]} 第 {e["line"]} 行（{e["id"]}，源 {e["source"]}）', e['reason'], '改前', '改后（恢复）'))
withdrawn_html = []
for e in RJ_WITHDRAWN:
    withdrawn_html.append(
        f'<article class="chg"><h3>{esc(e["file"])} 第 {e["line"]} 行（{esc(e["id"])}，已撤回）</h3>'
        f'<p class="meta">{esc(e.get("withdrawn_reason",""))}</p>'
        f'<div class="pair"><div><div class="lab">RT35-1 回看曾改成</div><div class="text">{esc(e["new_line"])}</div></div>'
        f'<div><div class="lab">交付终稿（退回 t15u）</div><div class="text">{esc(e["old_line"])}</div></div></div></article>\n')
rt35_sec = ((ROUND/'html-rt35.html').read_text() + ''.join(rj) + ''.join(withdrawn_html))


# t38u 写入（单列）
t38 = []
for e in W38:
    f = e['file']; ln = e['line']
    t38.append(pair(show(RT35[1], f'_buddhadhamma/{f}')[ln-1], show(T38, f'_buddhadhamma/{f}')[ln-1], f'{f} 第 {ln} 行（{e["id"]}）', f'{e["cat"]}：{e["reason"]}', f'改前（{RT35[1]}）', f'改后（{T38}）'))
t38_sec = (f'<section><h2>四补、t38u 写入 P-015（建议 B）（{T38}，{len(W38)} 处）</h2>'
  '<p>用户 t38u 原话：『选择B（也包括追求真理等），另外看看之前是否统一过为 善法欲，以及 善法欲 是否为dhamma-chanda的备选翻译之一』。采用建议 B，将 L446 本段作为 dhamma-chanda 译法列出的「专注于真理」（3 处）、「专注于善」（1 处）改为「向往真理」「向往善」。他处「专注于」与 L424 译法列表未动。括号里的「也包括追求真理等」未据以改书稿（全书正文无「追求真理」）。锁定范围校对 0 处。拉丁词 0 变动。</p></section>' + ''.join(t38))

# 待决：从 pending-items.md 渲染已决节
pi = (KIT/'pending-items.md').read_text()
def md_sec(title_prefix):
    i = pi.index('## ' + title_prefix); j = pi.find('\n## ', i+3)
    body = pi[i:j if j > 0 else None].splitlines()[1:]
    out = []; inlist = False
    for l in body:
        if l.startswith('### '):
            if inlist: out.append('</ul>'); inlist = False
            out.append(f'<h3>{esc(l[4:])}</h3>')
        elif l.startswith('- '):
            if not inlist: out.append('<ul>'); inlist = True
            out.append(f'<li>{esc(l[2:]).replace("**","")}</li>')
        elif l.strip():
            if inlist: out.append('</ul>'); inlist = False
            out.append(f'<p>{esc(l).replace("**","")}</p>')
    if inlist: out.append('</ul>')
    return ''.join(out)
pend_sec = ('<section><h2>四、待决事项（A／B、推荐与用户决定；RT31-1／RT33-1）</h2><p>当前无开放待决。P-015 为 B11 新开，t38u 决定并按建议 B 写入（对照见「四补」）。每条列出位置与现文（决定前）、各选项原文、推荐与理由、用户决定。</p>'
  '<h3 style="color:#ce9178">t38u 决定（P-015）</h3>' + md_sec('已决并写入（t38u') + '</section>')

summary = (f'<h1>m-review-reader-B11-t25u 润色对照</h1><section>'
  f'<p>分支 <code>m-review-reader-B11-t25u</code>：起点 <code>{BASE}</code>（B10 交付终点）→ '
  + ' → '.join(f'{lab} <code>{rev}</code>' for lab, rev, _ in PASSES)
  + f' → N2 0 处 → RT35-1 回看 <code>{RT35[0]}</code>、<code>{RT35[1]}</code> → t38u 写入 <code>{T38}</code>。书稿终稿 <code>{BOOK}</code>；套件同步提交 <code>{SYNC}</code>。全部本地提交，未推送，未开始 B12。</p>'
  f'<p>范围：<code>{FILE}</code> 全章（正文第 1–1183 行，脚注第 1185–1435 行）。另含 RT35-1 回看恢复 calm-and-insight.md 2 处，单列于第五节；该文件其余各行与 <code>{BASE}</code> 一致。dependent-origination.md L475 曾被恢复成逗号，交付前已退回用户 t15u 的双破折号，现与 <code>{BASE}</code> 一致。</p>'
  + ''.join(f'<p><b>{lab}</b>：{counts(recs[lab])}。</p>' for lab,_,_ in PASSES)
  + '<p><b>N2</b>：0 处，N 校结束（N=2）。</p>'
  + f'<p><b>RT35-1 回看</b>：恢复 {len(RJ)} 处（本章 {len(recs["RT35-1 回看"])} 处，另两章 {len(RJ)-len(recs["RT35-1 回看"])} 处）；限定校对 0 处。</p>'
  + f'<p><b>t38u</b>：P-015 按建议 B 写入 1 行；锁定范围校对 0 处。当前无开放待决。</p>'
  + '</section>')
EXTRA = (ROUND/'html-sections.html').read_text().replace('__USER_PROMPTS__', esc((ROUND/'user-prompts.txt').read_text()))

style = ('body{background:#0f1115;color:#e6e6e6;font:15px/1.75 "Noto Sans CJK SC","PingFang SC",sans-serif;margin:0 auto;max-width:1400px;padding:24px}'
 'h1,h2,h3{color:#9cdcfe}h1{font-size:22px}h2{font-size:18px}h3{font-size:15px;margin:0 0 8px}'
 'article,section{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:12px 16px;background:#161a22}'
 'details{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:8px 16px;background:#161a22}summary{cursor:pointer;color:#9cdcfe;font-weight:600}'
 'details.same{background:#12151c;border-color:#252a33;margin:8px 0;padding:6px 16px}details.same summary{color:#8a94a6;font-weight:400}'
 '.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}.text{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:10px}'
 '.dim{color:#b0b4bc}.lab{color:#8aa;font-size:12px;margin-bottom:4px}.meta{color:#9aa3b2;font-size:13px;margin:0 0 8px}'
 'ul{padding-left:20px}li{margin:6px 0}code{color:#ce9178}pre.prompt{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:12px;color:#c8c8c8}' + CSS)

doc = (f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>m-review-reader-B11-t25u 润色对照</title><style>{style}</style></head><body>'
  + summary + EXTRA + pend_sec + t38_sec + rt35_sec + n1_sec
  + f'<section><h2>七、B11 全文对照（{BASE} → {BOOK}，{FILE} 全章；改动段落 {n_chg}，未改段落 {n_same}）</h2>'
  '<p>有改动的段落左右对照、默认展开；未改段落默认折叠，点开可见终稿全文（t26u）。</p></section>'
  + ''.join(blocks) + '</body></html>')
Path(OUT).write_text(doc, encoding='utf-8')
print('ok', os.path.getsize(OUT), 'changed', n_chg, 'same', n_same)
