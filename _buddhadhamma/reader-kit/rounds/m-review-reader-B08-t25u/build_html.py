#!/usr/bin/env python3
"""t25u B08 dark full-context review HTML (t26u: unchanged paragraphs folded).
用法: build_html.py OUT.html SYNC_HASH
N 校各遍从 PASSES 读取；N 校结束、确定终稿后再补全 PASSES 与 SUMMARY_EXTRA。"""
import collections, html, json, os, subprocess, sys
from pathlib import Path
sys.path.insert(0, '/workspace/true-dhamma/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/true-dhamma'
BASE = 'fd980f2'            # 书稿正文等于 d96e804
FILE = 'awakened-beings.md'; PATH = f'_buddhadhamma/{FILE}'
START = 1146                # B08 起始行（含）
ROUND = Path(__file__).resolve().parent
# (标签, 提交, 记录文件)；按顺序。N 校后续各遍在此追加。
PASSES = [
    ('应用遍', '4f7048d', 'applied.json'),
    ('N1', '7a98930', 'applied-n1.json'),
    ('N2', 'c6b6418', 'applied-n2.json'),
    ('t27u 回看', '66cfa4e', 'applied-t27u.json'),
]
NZERO = ['N3']              # 0 处的末遍标签
OUT = sys.argv[1]; SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'
esc = html.escape

def show(rev):
    return subprocess.run(['git','-C',REPO,'show',f'{rev}:{PATH}'],capture_output=True,text=True,check=True).stdout.splitlines()

BOOK = PASSES[-1][1]
old, new = show(BASE), show(BOOK)
assert len(old) == len(new)
# t27u：B07 只允许 t27u 登记的回看行有差异
B07_T27 = sorted({e['line'] for e in __import__('json').loads((Path(__file__).resolve().parent/'applied-t27u.json').read_text()) if e.get('part')=='B07'})
assert [i+1 for i in range(START-1) if old[i]!=new[i]] == B07_T27, 'B07 range changed beyond t27u retro lines'
END = len(new)

recs = {lab: json.loads((ROUND/f).read_text()) for lab,_,f in PASSES}
bylab = {lab: collections.defaultdict(list) for lab in recs}
for lab, L in recs.items():
    for e in L:
        for ln in (e.get('lines') or [e.get('line')]):
            if ln: bylab[lab][ln].append(e)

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
            ids = sorted({x['id'] for x in es}); cats = sorted({x['cat'] for x in es})
            out.append(f"{lab}：{'、'.join(cats)}（{'、'.join(ids)}）")
    return '；'.join(out)

def pair(B, A, cap, sub, lab_l, lab_r):
    x, y, _ = render_pair(B, A)
    assert strip_generated(x) == B and strip_generated(y) == A
    return (f'<article class="chg"><h3>{esc(cap)}</h3><p class="meta">{esc(sub)}</p>'
            f'<div class="pair"><div><div class="lab">{lab_l}</div><div class="text">{x}</div></div>'
            f'<div><div class="lab">{lab_r}</div><div class="text">{y}</div></div></div></article>\n')

blocks = []; n_chg = n_same = 0
b07_arts = [pair(old[ln-1], new[ln-1], f'B07 第 {ln} 行', meta(ln-1, ln-1), f'改前（{BASE}／d96e804）', f'改后（{BOOK}）') for ln in B07_T27]
for a, b in para_spans(new, START-1, END):
    cap = f'第 {a+1}–{b+1} 行' if a != b else f'第 {a+1} 行'
    if old[a:b+1] != new[a:b+1]:
        blocks.append(pair('\n'.join(old[a:b+1]), '\n'.join(new[a:b+1]), cap, meta(a, b), f'改前（{BASE}／d96e804）', f'改后（{BOOK} 终稿）')); n_chg += 1
    else:
        # t26u：未改段落默认折叠，点开可见
        blocks.append(f'<details class="same"><summary>{esc(cap)}（未改）</summary><div class="text dim">{esc(chr(10).join(new[a:b+1]))}</div></details>\n'); n_same += 1

# 各 N 遍单独对照
pass_secs = []
for k in range(len(PASSES)-1, 0, -1):
    lab, rev, _ = PASSES[k]; prev = PASSES[k-1][1]
    o, n = show(prev), show(rev); arts = []
    for a, b in para_spans(n, START-1, END):
        if o[a:b+1] != n[a:b+1]:
            arts.append(pair('\n'.join(o[a:b+1]), '\n'.join(n[a:b+1]), f'第 {a+1}–{b+1} 行', meta(a, b), '改前', '改后'))
    pass_secs.append(f'<section><h2>{lab} 单独对照（{prev} → {rev}，{len(arts)} 段，{len(recs[lab])} 处）</h2></section>' + ''.join(arts))

def counts(L):
    c = collections.Counter(e['cat'] for e in L)
    return f"{len(L)} 处（" + '、'.join(f'{k} {v}' for k, v in c.most_common()) + '）' if L else '0 处'

summary = (f'<h1>m-review-reader-B08-t25u 润色对照</h1><section>'
  f'<p>分支 <code>m-review-reader-B08-t25u</code>：起点 <code>{BASE}</code>（书稿正文等于 <code>d96e804</code>）→ '
  + ' → '.join(f'{lab} <code>{rev}</code>' for lab, rev, _ in PASSES)
  + (f'；{"、".join(NZERO)} 0 处，无新提交，亦即第 N 次' if NZERO else '')
  + f'。书稿终稿 <code>{BOOK}</code>；套件同步提交 <code>{SYNC}</code>。全部本地提交，未推送，未开始 B09／B10，P-004 未写入书稿。</p>'
  f'<p>范围：<code>{FILE}</code> 第 {START} 行至文末（B08）。第 1–{START-1} 行（B07）只有 t27u 按新规回看改动的 {len(B07_T27)} 行（第 {"、".join(map(str,B07_T27))} 行），其余与 <code>d96e804</code> 一致。</p>'
  + ''.join(f'<p><b>{lab}</b>：{counts(recs[lab])}。</p>' for lab in recs)
  + ''.join(f'<p><b>{z}</b>：0 处（不顺 0、二次翻译腔 0）。</p>' for z in NZERO)
  + '</section>')
EXTRA = (ROUND/'html-sections.html').read_text().replace('__USER_PROMPTS__', html.escape((ROUND/'user-prompts.txt').read_text())) if (ROUND/'html-sections.html').exists() else ''

style = ('body{background:#0f1115;color:#e6e6e6;font:15px/1.75 "Noto Sans CJK SC","PingFang SC",sans-serif;margin:0 auto;max-width:1400px;padding:24px}'
 'h1,h2,h3{color:#9cdcfe}h1{font-size:22px}h2{font-size:18px}h3{font-size:15px;margin:0 0 8px}'
 'article,section{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:12px 16px;background:#161a22}'
 'details{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:8px 16px;background:#161a22}summary{cursor:pointer;color:#9cdcfe;font-weight:600}'
 'details.same{background:#12151c;border-color:#252a33;margin:8px 0;padding:6px 16px}details.same summary{color:#8a94a6;font-weight:400}'
 '.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}.text{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:10px}'
 '.dim{color:#b0b4bc}.lab{color:#8aa;font-size:12px;margin-bottom:4px}.meta{color:#9aa3b2;font-size:13px;margin:0 0 8px}'
 'ul{padding-left:20px}li{margin:6px 0}code{color:#ce9178}pre.prompt{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:12px;color:#c8c8c8}' + CSS)

doc = (f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>m-review-reader-B08-t25u 润色对照</title><style>{style}</style></head><body>'
  + summary + EXTRA + ''.join(pass_secs)
  + (f'<section><h2>t27u 回看：B07 已定稿范围的改动（{len(b07_arts)} 行）</h2></section>' + ''.join(b07_arts) if b07_arts else '')
  + f'<section><h2>B08 全文对照（{BASE} → {BOOK}，第 {START} 行至文末；改动段落 {n_chg}，未改段落 {n_same}）</h2>'
  '<p>有改动的段落左右对照、默认展开；未改段落默认折叠，点开可见终稿全文（t26u）。</p></section>'
  + ''.join(blocks) + '</body></html>')
Path(OUT).write_text(doc, encoding='utf-8')
print('ok', os.path.getsize(OUT), 'changed', n_chg, 'same', n_same)
