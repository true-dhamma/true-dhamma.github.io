#!/usr/bin/env python3
"""D03 dark review HTML with character-level 原/现 diffs."""
import collections, csv, html, json, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'tools'))
from render_review_diff import render_pair, CSS

REPO = '/workspace/bd-thai-all'
ROUND = Path(__file__).resolve().parent
BASE = '31afd99'
OUT = sys.argv[1] if len(sys.argv) > 1 else str(ROUND / 'm-review-reader-D03-review.html')
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'
esc = html.escape

recs = {
    '应用遍': json.loads((ROUND / 'applied.json').read_text(encoding='utf-8')),
    'N1': json.loads((ROUND / 'applied-n1.json').read_text(encoding='utf-8')),
    'N2': json.loads((ROUND / 'applied-n2.json').read_text(encoding='utf-8')),
    '交付前复核': json.loads((ROUND / 'applied-recheck.json').read_text(encoding='utf-8')),
}

ledger = list(csv.DictReader(open(REPO + '/_buddhadhamma/reader-kit/ledger-d.csv', encoding='utf-8')))
d03 = [r for r in ledger if r['文件'] == 'six-sense-spheres.md']
by_e = collections.defaultdict(collections.Counter)
for r in d03:
    by_e[r['专家']]['点名'] += 1
    by_e[r['专家']][r['处置'] or ''] += 1

def counts(L):
    if not L: return '0 处'
    c = collections.Counter(e.get('cat','') for e in L)
    return f"{len(L)} 处（" + '、'.join(f'{k} {v}' for k,v in c.most_common()) + '）'

parts = []
parts.append(f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<title>Reader-D D03 审阅</title>
<style>
{CSS}
body{{background:#0f1419;color:#e7ecf1;font-family:system-ui,sans-serif;margin:0;padding:1rem 1.5rem 3rem;line-height:1.55}}
h1,h2,h3{{color:#f3f6fa}} a{{color:#8cb4ff}}
.meta,.stats{{background:#1a2332;border:1px solid #2a3a4f;border-radius:8px;padding:1rem 1.2rem;margin:1rem 0}}
table{{border-collapse:collapse;width:100%;margin:.6rem 0}}
th,td{{border:1px solid #2a3a4f;padding:.35rem .55rem;text-align:left}}
th{{background:#243247}}
.file{{margin:2rem 0;padding-top:1rem;border-top:1px solid #2a3a4f}}
.lab{{font-size:.85rem;color:#9db0c7;margin-bottom:.35rem}}
.ed{{background:#1b2838;border-left:3px solid #5b8def;margin:.5rem 0;padding:.5rem .7rem}}
.fv{{background:#182230;border:1px solid #2a3a4f;border-radius:6px;padding:.6rem;margin:.4rem 0;font-size:.9rem}}
.diff-pair{{display:grid;grid-template-columns:1fr 1fr;gap:.6rem;margin:.4rem 0}}
.diff-box{{background:#121a24;border:1px solid #2a3a4f;border-radius:6px;padding:.55rem;white-space:pre-wrap;font-family:ui-monospace,monospace;font-size:.86rem}}
</style></head><body>
<h1>Reader-D 阶段二 · D03 审阅（第二章：六处）</h1>
<div class="meta">
<p>开批基线：<code>{BASE}</code>　同步哈希：<code>{SYNC}</code>　作者：bd &lt;bd@local&gt;　不 push</p>
<p>范围：仅 <code>six-sense-spheres.md</code>。D01／D02 书稿与审阅 HTML 未回改。逐条「原：」「现：」已做字符级 diff（<code>.diff-del</code>／<code>.diff-ins</code>）。</p>
<p>专家2 微观清单 <code>sp2-ch02-001</code>–<code>090</code> 齐全，无截断。专家4／6 无意见。</p>
</div>
<div class="stats">
<h2>统计</h2>
<table><tr><th>专家</th><th>点名</th><th>认同并改</th><th>部分认同并改</th><th>否决</th></tr>
''')
for e in ['专家0','专家1','专家2','专家3','专家4','专家5','专家6']:
    c = by_e[e]
    parts.append(f"<tr><td>{e}</td><td>{c['点名']}</td><td>{c['认同并改']}</td><td>{c['部分认同并改']}</td><td>{c['否决']}</td></tr>")
n_app, n_n1, n_n2 = len(recs['应用遍']), len(recs['N1']), len(recs['N2'])
parts.append(f'''</table>
<p>应用遍改动 <strong>{n_app}</strong> 处；N1 <strong>{n_n1}</strong> 处；N2 <strong>{n_n2}</strong> 处。基于专家建议的修改数（应用遍＋N1）＝ <strong>{n_app+n_n1}</strong>。</p>
<p>解冻标题：无（本批未解冻 h2–h4）。</p>
<p>queue：Q-D-022 本批已核；图 2.1／2.3 SVG 本体、SN 35.107 nirodha（归 Q-D-009）、专家5 跨章线索入队。“接触触尘”措辞入队。交付前复核已改 7 处。无新开 P- 待决。</p>
<p>latin-allow：已登记本批实改行。frozen_check 相对开批基线除获准 alt 文本变更外，拉丁词行均已登记；交付提交后以该提交为新冻结基线。</p>
</div>
''')

parts.append('<div class="file"><h2>six-sense-spheres.md</h2>')
parts.append(f'<p>应用遍 {counts(recs["应用遍"])}；N1 {counts(recs["N1"])}；N2 {counts(recs["N2"])}</p>')
for lab in ('应用遍', 'N1', 'N2', '交付前复核'):
    for e in recs[lab]:
        left, right, meta = render_pair(e.get('old',''), e.get('new',''))
        parts.append('<div class="ed">')
        parts.append(f'<div class="lab">{esc(lab)} · {esc(e["id"])} · {esc(e.get("cat",""))} · diff:{esc(meta.get("mode",""))}</div>')
        parts.append('<div class="diff-pair">')
        parts.append(f'<div><div class="lab">原：</div><div class="diff-box">{left}</div></div>')
        parts.append(f'<div><div class="lab">现：</div><div class="diff-box">{right}</div></div>')
        parts.append('</div>')
        parts.append(f'<div class="fv"><div class="lab">四视角</div>'
                     f'<p>理由：{esc(e.get("reason",""))}</p>'
                     f'<p>规范：{esc(e.get("norms",""))}</p>'
                     f'<p>TH/Pali：{esc(e.get("th_pali",""))}</p>'
                     f'<p>EN：{esc(e.get("en",""))}</p>'
                     f'<p>中文读者：{esc(e.get("cn_reader",""))}</p></div>')
        parts.append('</div>')
parts.append('</div></body></html>')
Path(OUT).write_text(''.join(parts), encoding='utf-8')
html_t = Path(OUT).read_text(encoding='utf-8')
print('wrote', OUT, 'bytes', Path(OUT).stat().st_size)
print('diff-del', html_t.count('diff-del'), 'diff-ins', html_t.count('diff-ins'))
