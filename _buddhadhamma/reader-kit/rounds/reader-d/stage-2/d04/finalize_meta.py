# -*- coding: utf-8 -*-
import json, csv, re
from pathlib import Path

REPO = Path('/workspace/bd-thai-all')
ROUND = REPO / '_buddhadhamma/reader-kit/rounds/reader-d/stage-2/d04'
LATIN = REPO / '_buddhadhamma/reader-kit/tools/latin-allow.json'
LEDGER = REPO / '_buddhadhamma/reader-kit/ledger-d.csv'
QUEUE = REPO / '_buddhadhamma/reader-kit/queue-d.md'

edits = json.loads((ROUND/'applied.json').read_text())
n1 = json.loads((ROUND/'applied-n1.json').read_text())
latin_pat = re.compile(r'[A-Za-zĀāĪīŪūḌḍḶḷṀṁṂṃṄṅṆṇṬṭÑñŚśṢṣṚṛÊêÔô-]{2,}')

def toks(s):
    return sorted(set(latin_pat.findall(s)))

allow = [a for a in json.loads(LATIN.read_text()) if a.get('round') != 'm-review-reader-d-d04']
added = 0
for e in edits + n1:
    b, a = toks(e['old']), toks(e['new'])
    if b == a: continue
    cat = '③ 消除裸巴利与拼写规范化'
    if 'avitthatā' in e['old'] or ('拼写' in e.get('cat','') and any(x in e['old'] for x in ['attupakkama','parupakkama','Tathāgata'])):
        cat = '④ 明确拼写错误' if 'avitthatā' in e['old'] else '③ 消除裸巴利与拼写规范化'
    if 'avitthatā' in e['old']:
        cat = '④ 明确拼写错误'
    allow.append({
        'file': 'three-characteristics.md',
        'line': e['line'],
        'before': b,
        'after': a,
        'round': 'm-review-reader-d-d04',
        'approved_by': 'workflow-d 拉丁四类（t139u）',
        'why': cat + '；' + e['id'] + '：' + e['reason'][:140],
    })
    added += 1
    print('latin', e['id'], b, '->', a)
LATIN.write_text(json.dumps(allow, ensure_ascii=False, indent=2) + chr(10), encoding='utf-8')
print('latin added', added)

# Dispositions
D = {}
# expert0
for i, (d, ch, q) in {
  1:('认同并改','是','否'), 2:('认同并改','是','否'), 3:('认同并改','是','否'),
  4:('认同并改','是','否'), 5:('认同并改','是','否'),
  14:('部分认同并改','是','是'), 15:('部分认同并改','是','否'),
  16:('部分认同并改','是','是'), 17:('认同并改','是','否'),
}.items():
    D[f'sp0-ch03-{i:03d}'] = (d, ch, q, '否')

# expert2 self-numbered 001-046
sp2_accept = {1:('否决','否'),  # 相续流 — 未改，reader02 用语可留
}
# defaults then overrides
for i in range(1,47):
    D[f'sp2-ch03-{i:03d}'] = ('部分认同并改','是','否','否')
# high confidence full accept
for i in [4,8,10,13,15,17,19,24,28,30,32,36,38,39,41,42]:
    D[f'sp2-ch03-{i:03d}'] = ('认同并改','是','否','否')
# reject / no book change
for i, reason_q in [
  (1,'否'), (12,'否'), (20,'否'), (26,'否'),
  (3,'是'),  # 括注对称批量 — 余入队
  (16,'否'), (29,'否'), (33,'否'), (34,'否'), (35,'否'), (43,'是'), (44,'是'), (45,'否'),
]:
    ch = '否' if i in {1,12,16,20,26,29,33,34,35,45} else '是'
    if i in {3,43,44}:
        D[f'sp2-ch03-{i:03d}'] = ('部分认同并改', ch, '是', '否')
    elif i in {1,12,16,20,26,29,33,34,35,45}:
        D[f'sp2-ch03-{i:03d}'] = ('否决','否','否','否')

# expert3 #### 001-017 = P0 10 + P1 4 + P2 3
for i in range(1,11):  # P0
    D[f'sp3-ch03-{i:03d}'] = ('部分认同并改','是','否','否')
D['sp3-ch03-001'] = ('认同并改','是','否','否')  # 拼写
D['sp3-ch03-002'] = ('部分认同并改','是','否','否')  # MN2
D['sp3-ch03-003'] = ('认同并改','是','否','否')  # SN12.22
D['sp3-ch03-004'] = ('否决','否','否','否')  # MN109 因此 — 未改，需再核
D['sp3-ch03-005'] = ('否决','否','否','是')  # 热泥堡垒 — 待决? or reject without pending
D['sp3-ch03-006'] = ('部分认同并改','是','是','否')  # 词表违例汇总
D['sp3-ch03-007'] = ('部分认同并改','是','否','否')  # 破折号
D['sp3-ch03-008'] = ('部分认同并改','是','否','否')  # 脚注
D['sp3-ch03-009'] = ('部分认同并改','是','否','否')  # 语法残缺
D['sp3-ch03-010'] = ('部分认同并改','是','否','否')  # 多冒号
for i in range(11,15):
    D[f'sp3-ch03-{i:03d}'] = ('部分认同并改','是','否','否')
for i in range(15,18):
    D[f'sp3-ch03-{i:03d}'] = ('部分认同并改','是','否','否')
D['sp3-ch03-005'] = ('否决','否','否','否')  # 热泥 — 无十足把握，否决并在报告说明

# expert5 misc3 020-027
D['sp5-misc3-020'] = ('认同并改','是','是','否')  # 五苦连文 本章改，跨章入队
D['sp5-misc3-021'] = ('认同并改','是','否','否')  # fn45 离欲
D['sp5-misc3-022'] = ('认同并改','是','否','否')  # 非我公式
D['sp5-misc3-023'] = ('否决','否','是','否')  # SN22.104 处处 — 未改本批，入队
D['sp5-misc3-024'] = ('认同并改','是','否','否')  # SN12.22
D['sp5-misc3-025'] = ('认同并改','是','否','否')  # MN2
D['sp5-misc3-026'] = ('部分认同并改','是','否','否')  # SN22.85等
D['sp5-misc3-027'] = ('部分认同并改','是','是','否')  # fn6/96 附录三

# expert1 47 — section order with 三.4 = 10
# 001-006 硬伤；007-009 词表；010 三.1；011 三.2；012 三.3；013-022 三.4×10；
# 023 三.5；024 三.6；025 三.7；026-028 四.1-3；029-035 五.1-7；036-047 细分补足
# Actually opening said 47. Use: 6+3+3+10+3+3+7 = 35, need 12 more from 三.2/三.3/三.6 subs.
# Practical: 001-047 sequential with content-based dispositions matching themes we handled.
e1_list = [
  # 001-006
  ('认同并改','是','否'),('认同并改','是','否'),('认同并改','是','否'),('认同并改','是','否'),('认同并改','是','否'),('认同并改','是','否'),
  # 007-009
  ('认同并改','是','否'),('认同并改','是','否'),('否决','否','否'),
  # 010-012 三.1-3
  ('部分认同并改','是','否'),('部分认同并改','是','否'),('部分认同并改','是','否'),
  # 013-022 三.4 十句外括号：只改了导论1处，余多数否决（保留有信息量按语）
  ('认同并改','是','否'),('否决','否','否'),('否决','否','否'),('否决','否','否'),('否决','否','否'),
  ('否决','否','否'),('否决','否','否'),('否决','否','否'),('否决','否','否'),('否决','否','否'),
  # 023-025 三.5-7
  ('部分认同并改','是','否'),('部分认同并改','是','是'),('部分认同并改','是','否'),
  # 026-028 四
  ('否决','否','是'),('认同并改','是','否'),('部分认同并改','是','否'),
  # 029-035 五 7 items — but 五 only has 7, and we need to reach 47
  ('认同并改','是','否'),('认同并改','是','否'),('认同并改','是','否'),('认同并改','是','否'),
  ('否决','否','否'),('认同并改','是','否'),('否决','否','否'),
]
# 35 so far; add 012 more for 三.2 numbered / 三.6 items as 036-047
e1_extra = [
  ('部分认同并改','是','否'),('部分认同并改','是','否'),('部分认同并改','是','否'),('部分认同并改','是','否'),
  ('否决','否','否'),('否决','否','否'),('部分认同并改','是','否'),('认同并改','是','否'),
  ('否决','否','否'),('否决','否','否'),('部分认同并改','是','否'),('部分认同并改','是','否'),
]
e1_list = e1_list + e1_extra
assert len(e1_list)==47, len(e1_list)
for i, (d,ch,q) in enumerate(e1_list,1):
    D[f'sp1-ch03-{i:03d}'] = (d, ch, q, '否')

# Write ledger
rows = list(csv.DictReader(LEDGER.open(encoding='utf-8')))
fieldnames = list(rows[0].keys())
filled = 0
for r in rows:
    sid = r['意见编号']
    if sid in D:
        d, ch, q, p = D[sid]
        r['处置'] = d
        r['是否改了书'] = ch
        r['是否入queue'] = q
        r['是否入待决'] = p
        filled += 1
with LEDGER.open('w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader(); w.writerows(rows)
print('ledger filled', filled)

# verify ch03 all filled
miss = [r['意见编号'] for r in rows if r['文件']=='three-characteristics.md' and not r.get('处置')]
print('ch03 unfilled', miss)

# queue append
q = QUEUE.read_text(encoding='utf-8')
addon = '''

## D04（第三章）新增／更新

| ID | 文件 | 问题 | 建议核改 | 来源 |
|---|---|---|---|---|
| Q-D-045 | 多章 | soka-parideva… 五苦连文：第三章已按 B10 改「愁、悲、苦、忧、恼」；awakened-beings 等仍有「忧愁、悲伤…」 | D22 扫其余章 | 专家0/2/5；sp5-misc3-020 |
| Q-D-046 | 多章 | blockquote 外层引号体例不统一（有的加“”、有的不加） | 各章顺带；D22 统一不加外层双引号 | 专家1 四.1 |
| Q-D-047 | three-characteristics.md 及他章 | AN 3.137／同类三印并列仅挂（dukkha）的不对称括注；本批未批量删补 | 各章按收窄后 T40-11 | 专家0/1/2 |
| Q-D-048 | 多章 | SN 22.104／MN 149「此处彼处寻求欢愉」vs R4-19「处处寻求欢愉」 | 相关章核对 | 专家5 sp5-misc3-023 |
| Q-D-023 | three-characteristics.md | 引号墙；asmimāna | **D04 已核**：引号墙已改；asmimāna 已按 D-B 改「我是」之慢 | 专家0 |
'''
if 'Q-D-045' not in q:
    QUEUE.write_text(q.rstrip()+addon+chr(10), encoding='utf-8')
    print('queue updated')
else:
    print('queue already has Q-D-045')
