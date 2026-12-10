# -*- coding: utf-8 -*-
import json
from pathlib import Path
REPO = Path('/workspace/bd-thai-all')
PATH = REPO / '_buddhadhamma/three-characteristics.md'
ROUND = REPO / '_buddhadhamma/reader-kit/rounds/reader-d/stage-2/d04'
text = PATH.read_text(encoding='utf-8')
edits = []
n = 0
def apply(old, new, cat, reason, norms='', th_pali='无需对照', en='', cn_reader='', count=1):
    global text, n
    c = text.count(old)
    if c == 0:
        print('MISS', reason[:80]); print(repr(old[:80])); return False
    idx = text.find(old); line = text[:idx].count(chr(10))+1
    text = text.replace(old, new, count if count else c)
    n += 1
    edits.append({'id': f'D04-N1-{n:03d}', 'file': 'three-characteristics.md', 'lines': [line], 'line': line, 'old': old, 'new': new, 'cat': cat, 'reason': reason, 'th_pali': th_pali, 'en': en, 'norms': norms, 'cn_reader': cn_reader})
    print(f'OK N1-{n:03d} L{line} {reason[:70]}')
    return True

# Fix ellipsis after B10
apply('因舍弃忧愁……绝望，他便无躁动。', '因舍弃愁、悲、苦、忧、恼，他便无躁动。', '词表', 'N1：B10 改写后省略号残留“忧愁……绝望”，改为完整五支。', norms='B10；N校')

# Unify 我是这个 → 我就是这个 in formula
apply('这是我的，我是这个，这是我的自我', '这是我的，我就是这个，这是我的自我', '词表', 'N1：公式统一为“我就是这个”。', norms='同经复引', count=0)

# leftover 这就是我 if any standalone formula
# find context first - apply carefully

# ：即 remaining T40-5 style
apply('无常（aniccatā）：即', '无常（aniccatā）：', '体例', 'N1：冒号后去“即”（T40-5）。', norms='T40-5', count=0)
apply('苦（dukkhatā）：即', '苦（dukkhatā）：', '体例', 'N1：冒号后去“即”。', norms='T40-5', count=0)
apply('无我（anattatā）：即', '无我（anattatā）：', '体例', 'N1：冒号后去“即”。', norms='T40-5', count=0)

# Check 离欲 - only virāga leftover, keep 远离欲

PATH.write_text(text, encoding='utf-8')
(ROUND / 'applied-n1.json').write_text(json.dumps(edits, ensure_ascii=False, indent=2), encoding='utf-8')
(ROUND / 'applied-n2.json').write_text('[]\n', encoding='utf-8')
print('N1 total', len(edits))
print('离欲 contexts:')
for i,l in enumerate(text.splitlines(),1):
  if '离欲' in l: print(i, l[:120])
print('：即 left', text.count('：即'))
print('这就是我 left', text.count('这就是我'))
