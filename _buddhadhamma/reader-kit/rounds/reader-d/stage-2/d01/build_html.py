#!/usr/bin/env python3
"""D01 dark review HTML (C-batch style, multi-file)."""
import collections, html, json, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'tools'))
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/bd-thai-all'
ROUND = Path(__file__).resolve().parent
BASE = 'b91d525'
OUT = sys.argv[1] if len(sys.argv) > 1 else str(ROUND / 'm-review-reader-D01-review.html')
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'
esc = html.escape

def show(rev, path):
    return subprocess.run(['git', '-C', REPO, 'show', f'{rev}:{path}'],
                          capture_output=True, text=True, check=True).stdout.splitlines()

recs = {
    '应用遍': json.loads((ROUND / 'applied.json').read_text(encoding='utf-8')),
    'N1': json.loads((ROUND / 'applied-n1.json').read_text(encoding='utf-8')),
    'N2': json.loads((ROUND / 'applied-n2.json').read_text(encoding='utf-8')),
}

# group by file
by_file = collections.defaultdict(lambda: {'应用遍': [], 'N1': [], 'N2': []})
for lab, L in recs.items():
    for e in L:
        by_file[e['file']][lab].append(e)

# ledger stats
import csv
ledger = list(csv.DictReader(open(REPO + '/_buddhadhamma/reader-kit/ledger-d.csv', encoding='utf-8')))
by_e = collections.defaultdict(collections.Counter)
for r in ledger:
    by_e[r['专家']]['点名'] += 1
    by_e[r['专家']][r['处置']] += 1
    if r['是否改了书'] == '是':
        by_e[r['专家']]['改书意见'] += 1

def counts(L):
    if not L: return '0 处'
    c = collections.Counter(e.get('cat','') for e in L)
    return f"{len(L)} 处（" + '、'.join(f'{k} {v}' for k,v in c.most_common()) + '）'

parts = []
parts.append(f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<title>Reader-D D01 审阅</title>
<style>
{CSS}
body{{background:#0f1419;color:#e7ecf1;font-family:system-ui,sans-serif;margin:0;padding:1rem 1.5rem 3rem;line-height:1.55}}
h1,h2,h3{{color:#f3f6fa}} a{{color:#8cb4ff}}
.meta,.stats{{background:#1a2332;border:1px solid #2a3a4f;border-radius:8px;padding:1rem 1.2rem;margin:1rem 0}}
table{{border-collapse:collapse;width:100%;margin:.6rem 0}}
th,td{{border:1px solid #2a3a4f;padding:.35rem .55rem;text-align:left}}
th{{background:#243247}}
.file{{margin:2rem 0;padding-top:1rem;border-top:1px solid #2a3a4f}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin:.8rem 0}}
.lab{{font-size:.85rem;color:#9db0c7;margin-bottom:.35rem}}
.text{{background:#121a24;border:1px solid #2a3a4f;border-radius:6px;padding:.7rem;white-space:pre-wrap;font-family:ui-monospace,monospace;font-size:.86rem}}
.ed{{background:#1b2838;border-left:3px solid #5b8def;margin:.5rem 0;padding:.5rem .7rem}}
.fv{{background:#182230;border:1px solid #2a3a4f;border-radius:6px;padding:.6rem;margin:.4rem 0;font-size:.9rem}}
</style></head><body>
<h1>Reader-D 阶段二 · D01 审阅（前置与部篇扉页）</h1>
<div class="meta">
<p>基线：<code>{BASE}</code>　同步哈希：<code>{SYNC}</code>　作者提交：bd &lt;bd@local&gt;　不 push</p>
<p>范围：titlepage、index、nav、copyright、anumodana、abbreviations、三篇前言、introduction、middle-teaching、middle-way、七篇扉页（共 19 文件）。nav／h1／yml／alt 未解冻。</p>
</div>
<div class="stats">
<h2>统计</h2>
<table><tr><th>专家</th><th>点名</th><th>认同并改</th><th>部分认同并改</th><th>否决</th><th>改书意见行</th></tr>''')

for e in ['专家0','专家1','专家2','专家3','专家4','专家5','专家6']:
    c = by_e[e]
    parts.append(f"<tr><td>{e}</td><td>{c['点名']}</td><td>{c['认同并改']}</td><td>{c['部分认同并改']}</td><td>{c['否决']}</td><td>{c['改书意见']}</td></tr>")

parts.append(f'''</table>
<p>应用遍改动 <strong>{len(recs['应用遍'])}</strong> 处；N1 <strong>{len(recs['N1'])}</strong> 处；N2 <strong>{len(recs['N2'])}</strong> 处。基于专家建议的修改数以应用遍＋N1 条数为准（{len(recs['应用遍'])+len(recs['N1'])}）。</p>
<p>规范／词表：revision-guide 仅更新阶段二状态句；glossary 未改。latin-allow 登记本批实改。</p>
<p>新增待决：P-029 当代人名中译口径；P-030 版次日期；P-031 nav「巴育陀」；P-032 基金会成立年。</p>
<p>新增／更新 queue：Q-D-015／019／020／041／008／013 的 D01 状态；勘误-alt（封面 alt 敬称）。</p>
<p>本批直接解冻的冻结标题：无。</p>
</div>
''')

# per-file sections
for fn in sorted(by_file):
    groups = by_file[fn]
    if not any(groups.values()):
        continue
    path = f'_buddhadhamma/{fn}'
    try:
        old = show(BASE, path)
        new = Path(REPO, path).read_text(encoding='utf-8').splitlines()
    except Exception as ex:
        parts.append(f'<div class="file"><h2>{esc(fn)}</h2><p>无法读取对照：{esc(str(ex))}</p></div>')
        continue
    parts.append(f'<div class="file"><h2>{esc(fn)}</h2>')
    parts.append(f'<p>应用遍 {counts(groups["应用遍"])}；N1 {counts(groups["N1"])}；N2 {counts(groups["N2"])}</p>')
    # show full-file pair if changed
    if old != new:
        # pad to equal length for render_pair safety
        m = max(len(old), len(new))
        old_p = old + [''] * (m - len(old))
        new_p = new + [''] * (m - len(new))
        try:
            x, y, _ = render_pair('\n'.join(old_p), '\n'.join(new_p))
            parts.append(f'<div class="pair"><div><div class="lab">基线 {BASE}</div><div class="text">{x}</div></div>'
                         f'<div><div class="lab">本批结果</div><div class="text">{y}</div></div></div>')
        except Exception as ex:
            parts.append(f'<p>diff 渲染失败：{esc(str(ex))}</p>')
    for lab in ('应用遍', 'N1', 'N2'):
        for e in groups[lab]:
            parts.append('<div class="ed">')
            parts.append(f'<div class="lab">{esc(lab)} · {esc(e["id"])} · {esc(e.get("cat",""))}</div>')
            parts.append(f'<p><strong>原：</strong>{esc(e.get("old",""))}</p>')
            parts.append(f'<p><strong>现：</strong>{esc(e.get("new",""))}</p>')
            parts.append(f'<div class="fv"><div class="lab">四视角</div>'
                         f'<p>理由：{esc(e.get("reason",""))}</p>'
                         f'<p>规范：{esc(e.get("norms",""))}</p>'
                         f'<p>TH/Pali：{esc(e.get("th_pali",""))}</p>'
                         f'<p>EN：{esc(e.get("en",""))}</p>'
                         f'<p>中文读者：{esc(e.get("cn_reader",""))}</p></div>')
            parts.append('</div>')
    parts.append('</div>')

parts.append('</body></html>')
Path(OUT).write_text(''.join(parts), encoding='utf-8')
print('wrote', OUT, 'bytes', Path(OUT).stat().st_size)
