# -*- coding: utf-8 -*-
import json
from pathlib import Path
REPO = Path('/workspace/bd-thai-all')
PATH = REPO / '_buddhadhamma/three-characteristics.md'
ROUND = REPO / '_buddhadhamma/reader-kit/rounds/reader-d/stage-2/d04'
text = PATH.read_text(encoding='utf-8')
edits = json.loads((ROUND/'applied-n1.json').read_text())
n = len(edits)
def apply(old, new, cat, reason, norms='', th_pali='无需对照', en='', cn_reader='', count=1):
    global text, n
    if old not in text:
        print('MISS', reason[:70]); return False
    idx = text.find(old); line = text[:idx].count(chr(10))+1
    text = text.replace(old, new, count if count else text.count(old))
    n += 1
    edits.append({'id': f'D04-N1-{n:03d}', 'file': 'three-characteristics.md', 'lines': [line], 'line': line, 'old': old, 'new': new, 'cat': cat, 'reason': reason, 'th_pali': th_pali, 'en': en, 'norms': norms, 'cn_reader': cn_reader})
    print(f'OK N1-{n:03d} L{line}')
    return True

apply('直接义之苦（nippariyāya-dukkha）：即苦受，也称苦苦（dukkha-dukkha）。', '直接义之苦（nippariyāya-dukkha）：苦受，也称苦苦（dukkha-dukkha）。', '体例', 'N1：T40-5 冒号后去即。', norms='T40-5')
apply('断灭论（uccheda-vāda）：即相信“我”或灵魂是无常的', '断灭论（uccheda-vāda）：相信“我”或灵魂是无常的', '体例', 'N1：T40-5。', norms='T40-5')
apply('仍在修行的比丘：即有学（sekha）或贤善凡夫（puthujjana-kalyāṇaka）。', '仍在修行的比丘：有学（sekha）或贤善凡夫（puthujjana-kalyāṇaka）。', '体例', 'N1：T40-5。', norms='T40-5')

# 引号墙 - partial: ordinary nouns list if present
old_wall = '例如“人”“马”“猫”“蚂蚁”“汽车”“商店”“房子”“钟”“笔”“王先生”和“李女士”。'
new_wall = '例如人、马、猫、蚂蚁、汽车、商店、房子、钟、笔，以及“王先生”和“李女士”。'
apply(old_wall, new_wall, '体例', '专家0 Q-D-023：引号墙；普通名词去引号改顿号，专名保留引号。', norms='Q-D-023；并列引号三刀切')

PATH.write_text(text, encoding='utf-8')
(ROUND/'applied-n1.json').write_text(json.dumps(edits, ensure_ascii=False, indent=2), encoding='utf-8')
print('N1 total', len(edits))
