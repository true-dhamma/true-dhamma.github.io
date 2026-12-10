# -*- coding: utf-8 -*-
"""Register latin-allow for D04 latin changes; fill ledger dispositions."""
import json, csv, re, collections
from pathlib import Path
from copy import deepcopy

REPO = Path('/workspace/bd-thai-all')
ROUND = REPO / '_buddhadhamma/reader-kit/rounds/reader-d/stage-2/d04'
LATIN = REPO / '_buddhadhamma/reader-kit/tools/latin-allow.json'
LEDGER = REPO / '_buddhadhamma/reader-kit/ledger-d.csv'
MD = REPO / '_buddhadhamma/three-characteristics.md'

edits = json.loads((ROUND/'applied.json').read_text())
n1 = json.loads((ROUND/'applied-n1.json').read_text())

# Latin-affecting edits (before/after contain different latin tokens)
latin_pat = re.compile(r"[A-Za-zĀĀāĪīŪūḌḍḶḷṀṁṂṃṄṅṆṇṬṭÑñŚśṢṣṚṛṢṣÊêÔô-]{2,}")

def toks(s):
    return sorted(set(latin_pat.findall(s)))

allow = json.loads(LATIN.read_text())
# drop any prior d04 round entries if re-run
allow = [a for a in allow if a.get('round') != 'm-review-reader-d-d04']

new_allows = []
for e in edits + n1:
    b, a = toks(e['old']), toks(e['new'])
    if b == a:
        continue
    # categorize
    why = e['reason']
    cat = '③ 消除裸巴利与拼写规范化'
    if 'avitthatā' in e['old'] or '拼写' in e['cat']:
        cat = '④ 明确拼写错误'
    if 'Tathāgatas' in e['old'] or '-s' in why:
        cat = '③ 消除裸巴利与拼写规范化'
    if '对称' in why or 'T40-11' in why:
        cat = '② 同一套法数内部的对称加注'
    if '复注' in why or '冗余' in why:
        cat = '① 邻句冗余复注精简'
    entry = {
        'file': 'three-characteristics.md',
        'line': e['line'],
        'before': b,
        'after': a,
        'round': 'm-review-reader-d-d04',
        'approved_by': 'workflow-d 拉丁四类（t139u）',
        'why': f"{cat}；{e['id']}：{why[:120]}"
    }
    new_allows.append(entry)
    allow.append(entry)
    print('latin', e['id'], 'L'+str(e['line']), b, '->', a)

LATIN.write_text(json.dumps(allow, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print('latin-allow added', len(new_allows))

# ---- ledger dispositions ----
# Map by expert consensus themes. Opening IDs kept.
# Expert0: 001-005 hard injuries; 014-017 workflow/book cases
# Approximate mapping from expert0 structure:
disp = {}

# expert 0 (9)
for sid, d, changed, q, p in [
  ('sp0-ch03-001','认同并改','是','否','否'),  # MN14 初禅
  ('sp0-ch03-002','认同并改','是','否','否'),  # 涅槃不一定总是
  ('sp0-ch03-003','认同并改','是','否','否'),  # 凡夫
  ('sp0-ch03-004','认同并改','是','否','否'),  # 疾病之失
  ('sp0-ch03-005','认同并改','是','否','否'),  # 制定
  ('sp0-ch03-014','部分认同并改','是','是','否'),  # 同经复引 — 本章改，跨章入队
  ('sp0-ch03-015','部分认同并改','是','否','否'),  # 脚注联动 改本批所见
  ('sp0-ch03-016','部分认同并改','是','是','否'),  # R4-16 交叉引用 本章改，余入队
  ('sp0-ch03-017','部分认同并改','是','否','否'),  # 呼语/戒师
]:
    disp[sid]=(d,changed,q,p)

# expert 1 (47) — map by section order
# 001-006 一硬伤；007-009 二词表；010-016 三.1-3 粗并；017-026 三.4 十句外括号；
# 027-028 三.5；029-034 三.6；035-036 三.7；037-039 四；040-046 五
e1 = {
  'sp1-ch03-001': ('认同并改','是'),  # 疾病之失
  'sp1-ch03-002': ('认同并改','是'),  # 白皙
  'sp1-ch03-003': ('认同并改','是'),  # 顿号
  'sp1-ch03-004': ('认同并改','是'),  # 汉斯昆
  'sp1-ch03-005': ('认同并改','是'),  # 缺主语
  'sp1-ch03-006': ('认同并改','是'),  # 拼写3处
  'sp1-ch03-007': ('认同并改','是'),  # 三执着公式
  'sp1-ch03-008': ('认同并改','是'),  # 见→见解
  'sp1-ch03-009': ('否决','否'),      # 三个时段 — 保留合理
  'sp1-ch03-010': ('部分认同并改','是'),  # 括号内分号
  'sp1-ch03-011': ('部分认同并改','是'),  # 多冒号
  'sp1-ch03-012': ('部分认同并改','是'),  # 分号腔 — 只改明确违规
  'sp1-ch03-013': ('部分认同并改','是'),  # 句外括号1
  'sp1-ch03-014': ('否决','否'),  # 句外2 — 未改或保留有用按语
  'sp1-ch03-015': ('否决','否'),
  'sp1-ch03-016': ('否决','否'),
  'sp1-ch03-017': ('否决','否'),
  'sp1-ch03-018': ('否决','否'),
  'sp1-ch03-019': ('否决','否'),
  'sp1-ch03-020': ('否决','否'),
  'sp1-ch03-021': ('否决','否'),
  'sp1-ch03-022': ('部分认同并改','是'),  # 句外10 导论已改1处
  'sp1-ch03-023': ('部分认同并改','是'),  # 双破折号
  'sp1-ch03-024': ('部分认同并改','是'),  # 同段破折号
  'sp1-ch03-025': ('部分认同并改','是'),  # 对称括注 — 本批未批量删 dukkha，入队
  'sp1-ch03-026': ('否决','否'),  # 美德列举括注 — 未改
  'sp1-ch03-027': ('否决','否'),  # fn44/45 引号 — 已改离欲为主
  'sp1-ch03-028': ('部分认同并改','是'),  # 书名号 Does God
  'sp1-ch03-029': ('否决','否'),  # 附录三双括号 — 未改
  'sp1-ch03-030': ('否决','否'),  # blockquote外层引号全书体例 — 跨章，入队不在本批大改
  'sp1-ch03-031': ('认同并改','是'),  # MN14 益处〔〕
  'sp1-ch03-032': ('否决','否'),  # SN3.17 可见的 — 未改本批
  'sp1-ch03-033': ('认同并改','是'),  # MN2 固定〔〕
  'sp1-ch03-034': ('否决','否'),  # SN5.10 人 — 未改
  'sp1-ch03-035': ('否决','否'),  # Vism asayaṁvasī — 未改
  'sp1-ch03-036': ('否决','否'),  # 译者注〔〕统一 — 未动冻结脚注体例大扫
  'sp1-ch03-037': ('认同并改','是'),  # 食不知味
  'sp1-ch03-038': ('认同并改','是'),  # DN17 城市
  'sp1-ch03-039': ('认同并改','是'),  # 一己私利
  'sp1-ch03-040': ('认同并改','是'),  # 或比例
  'sp1-ch03-041': ('否决','否'),  # 首先其次统一 — 未强制
  'sp1-ch03-042': ('认同并改','是'),  # 妆容
  'sp1-ch03-043': ('否决','否'),  # 结尾长句微调 — 未采纳
  'sp1-ch03-044': ('部分认同并改','是'),  # 余标点
  'sp1-ch03-045': ('部分认同并改','是'),
  'sp1-ch03-046': ('部分认同并改','是'),
  'sp1-ch03-047': ('部分认同并改','是'),
}
# Wait - 三.4's 10 items should be 10 IDs. Remap more carefully.
# Recount e1 to ensure 47 keys and better 三.4 mapping.
