#!/usr/bin/env python3
"""t25u B09 dark full-context review HTML (t26u: unchanged paragraphs folded).
用法: build_html.py OUT.html SYNC_HASH
N 校各遍从 PASSES 读取；N 校结束、确定终稿后再补全 PASSES 与 SUMMARY_EXTRA。"""
import collections, html, json, os, subprocess, sys
from pathlib import Path
sys.path.insert(0, '/workspace/true-dhamma/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/true-dhamma'
BASE = '700cd55'            # B08 交付终点
FILE = 'calm-and-insight.md'; PATH = f'_buddhadhamma/{FILE}'
START = 1                   # B09 全章
RETRO_PATH = '_buddhadhamma/awakened-beings.md'
ROUND = Path(__file__).resolve().parent
# (标签, 提交, 记录文件)；按顺序。N 校后续各遍在此追加。
PASSES = [
    ('应用遍', '84dd66a', 'applied.json'),
    ('N1', '4ea1195', 'applied-n1.json'),
]
NZERO = ['N2']              # 0 处的末遍标签
OUT = sys.argv[1]; SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'
esc = html.escape

def show(rev, path=PATH):
    return subprocess.run(['git','-C',REPO,'show',f'{rev}:{path}'],capture_output=True,text=True,check=True).stdout.splitlines()

BOOK = PASSES[-1][1]
old, new = show(BASE), show(BOOK)
assert len(old) == len(new)
# t30u：awakened-beings 只允许 t30u 登记的 8 行有差异
T30 = json.loads((Path(__file__).resolve().parent/'applied-t30u.json').read_text())
r_old, r_new = show(BASE, RETRO_PATH), show(BOOK, RETRO_PATH)
assert len(r_old) == len(r_new)
RET = sorted({e['line'] for e in T30})
assert [i+1 for i in range(len(r_old)) if r_old[i]!=r_new[i]] == RET, 'awakened-beings changed beyond t30u retro lines'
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
t30_by = {e['line']: e for e in T30}
b07_arts = [pair(r_old[ln-1], r_new[ln-1], f"{t30_by[ln]['part']} 第 {ln} 行（{t30_by[ln]['id']}）", t30_by[ln]['reason'], f'改前（{BASE}，即 B07／B08 定稿）', f'改后（{BOOK}）') for ln in RET]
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

summary = (f'<h1>m-review-reader-B09-t25u 润色对照</h1><section>'
  f'<p>分支 <code>m-review-reader-B09-t25u</code>：起点 <code>{BASE}</code>（B08 交付终点）→ '
  + ' → '.join(f'{lab} <code>{rev}</code>' for lab, rev, _ in PASSES)
  + (f'；{"、".join(NZERO)} 0 处，N 校结束（N=2）；N2 记录与套件提交 <code>9f3f02f</code>' if NZERO else '')
  + f'。书稿终稿 <code>{BOOK}</code>；套件同步提交 <code>{SYNC}</code>。全部本地提交，未推送，未开始 B10。</p>'
  f'<p>范围：<code>{FILE}</code> 全章（正文第 1–1062 行，脚注第 1063–1649 行）。另含 t30u 单破折号回看：<code>awakened-beings.md</code>（B07／B08 已定稿）恢复 {len(RET)} 行（第 {"、".join(map(str,RET))} 行），单列于下文；该文件其余各行与 <code>{BASE}</code> 一致。</p>'
  + ''.join(f'<p><b>{lab}</b>：{counts(recs[lab])}。</p>' for lab in recs)
  + ''.join(f'<p><b>{z}</b>：0 处（不顺 0、二次翻译腔 0）。</p>' for z in NZERO)
  + f'<p><b>t30u 回看（awakened-beings）</b>：{len(T30)} 处（单破折号恢复 {len(T30)}）。</p>'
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

doc = (f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>m-review-reader-B09-t25u 润色对照</title><style>{style}</style></head><body>'
  + summary + EXTRA + ''.join(pass_secs)
  + (f'<section><h2>t28u／t29u／t30u 单破折号回看：B07／B08 恢复的 {len(b07_arts)} 处</h2><p>依 RT28-1（以 t30u 为准）：合规单破折号在 B07／B08 被改成「，也就是……」、括号夹中文或拆碎的，恢复原单破折号。未恢复任何成对夹注。</p></section>' + ''.join(b07_arts) if b07_arts else '')
  + f'<section><h2>B09 全文对照（{BASE} → {BOOK}，calm-and-insight.md 全章；改动段落 {n_chg}，未改段落 {n_same}）</h2>'
  '<p>有改动的段落左右对照、默认展开；未改段落默认折叠，点开可见终稿全文（t26u）。</p></section>'
  + ''.join(blocks) + '</body></html>')
Path(OUT).write_text(doc, encoding='utf-8')
print('ok', os.path.getsize(OUT), 'changed', n_chg, 'same', n_same)
