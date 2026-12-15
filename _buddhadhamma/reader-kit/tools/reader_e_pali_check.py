#!/usr/bin/env python3
"""Reader-E 巴利呈现检查（T40-18）。只读，报告候选，不改稿；每处仍须人工判断。
用法（在 _buddhadhamma 下）: python3 reader-kit/tools/reader_e_pali_check.py [文件.md ...] [--json out.json]
类别：
  REV   裸巴利后紧跟含中文的括号（「巴利（中文）」倒装或括号放译义；语法、语种、词素标签须人工放行）
  EQ    「（= 巴利）」等号括注（T40-18 第 10 款）
  DANG  正文悬空裸巴利：同段前文无 S1/S2 锚，本句也没有释义（第 3、4 款）
  FN    同上但在脚注里（学术装置豁免，说理句不豁免，人工判断）
锚：S1＝中文、引号或书名号后的括号里的巴利；S2＝裸巴利后同一句给出释义；同段已锚词的复合、派生形式也算有锚（第 4 款、P-067）。
"""
import re, sys, os, json, collections
LAT = r"[A-Za-zāīūṁṃṅñṭḍṇḷśṣṛĀĪŪṀṂṄÑṬḌṆḶŚṢṚ][A-Za-zāīūṁṃṅñṭḍṇḷśṣṛĀĪŪṀṂṄÑṬḌṆḶŚṢṚ’'\-]*"
DIAC = set("āīūṁṃṅñṭḍṇḷśṣṛ")
CJK = re.compile(r'[一-鿿]')
COMMON = set("dukkha sukha sati kamma citta rūpa dhamma taṇhā bhava jāti sīla paññā samādhi saddhā mettā karuṇā vedanā saññā nāma avijjā upādāna phassa jhāna magga phala ariya sutta vinaya anicca kusala akusala lobha dosa moha chanda viriya hiri ottappa kāma vāda attā deva sacca ñāṇa mano khandha ādi iti loka".split())
LABEL = re.compile(r'词根|后缀|前缀|增音|阴性|阳性|中性|单数|复数|[主宾属与夺处具呼]格|分词|形容词|名词|动词|副词|源自|巴利语|梵语|泰语|英语|异读|版本|或作|亦作|又作|写作|复合词|词形|形式|写法|拼写|词素|缩写|简称|省去|去掉|变体|同源')
GLOSS = re.compile(r'^[^。！？；]{0,40}?(可译为|译作|译为|意为|意思是|意思为|指的是|字面意思|意指|表示|即“|即「|，即|也就是|称为“|叫做“)')
PREGLOSS = re.compile(r'(意为|意思是|叫做|称为|即)[“「][^”」]{1,30}[”」]的\s*$')
def norm(t): return t.strip("-’'").replace('ṃ', 'ṁ').lower()
def strip(line):
    line = re.sub(r'\[\\\[\d+\\\]\]\(#[^)]*\)\{:[^}]*\}', '', line)
    line = re.sub(r'\[&nbsp;↩&nbsp;\]\(#[^)]*\)', '', line)
    line = re.sub(r'\]\([^)]*\)(\{[^}]*\})?', ']', line)
    line = re.sub(r'\{:[^}]*\}', '', line); line = re.sub(r'`[^`]*`', '', line)
    return line
def ispali(t):
    t = t.strip("-’'")
    if len(t) < 2 or not t[0].islower(): return False
    return any(c in DIAC for c in t) or ('-' in t and len(t) > 4) or t in COMMON
def related(n, anchored):
    if n in anchored: return True
    parts = set(n.split('-'))
    for a in anchored:
        if len(a) >= 4 and (a in parts or n.startswith(a) or a.startswith(n) and len(n) >= 4): return True
        if a in n and len(a) >= 5: return True
    return False
def kind_of(raw):
    if raw.startswith('#'): return 'head'
    if raw.lstrip().startswith('>'): return 'quote'
    if re.match(r'\\\[\d+\\\]', raw): return 'fn'
    if raw.startswith('|'): return 'table'
    return 'prose'
def check(path):
    out = []
    L = open(path, encoding='utf-8').read().split('\n')
    infront = L[0].strip() == '---'
    for i, raw in enumerate(L, 1):
        if infront:
            if i > 1 and raw.strip() == '---': infront = False
            continue
        k = kind_of(raw)
        s = strip(raw)
        if k == 'head' or not CJK.search(s): continue
        for m in re.finditer(r'（\s*=\s*([^）]*)）', s):
            if re.search(LAT, m.group(1)) and not CJK.search(m.group(1)):
                out.append(dict(c='EQ', l=i, k=k, t=m.group(0), ctx=s[max(0, m.start()-40):m.end()+10]))
        anchored = set(); depth = 0; stack = []
        toks = [(m.start(), m.end(), m.group(0)) for m in re.finditer(LAT, s)]
        ti = 0; pos = 0
        # depth per char and opener context
        dch = []; opener_prev = []
        d = 0; ops = []
        for j, ch in enumerate(s):
            if ch in '（(〔':
                prev = s[j-1] if j else ''
                ops.append(prev); d += 1; dch.append((d, prev)); continue
            if ch in '）)〕':
                dch.append((d, ops[-1] if ops else '')); d = max(0, d-1); ops = ops[:-1] if ops else ops; continue
            dch.append((d, ops[-1] if ops else ''))
        for st, en, t in toks:
            if st > 0 and re.match(r'[A-Za-z]', s[st-1]): continue
            if not ispali(t): continue
            n = norm(t); dep, opv = dch[st]
            if dep > 0:
                if CJK.search(opv or '') or opv in '”」》’』':
                    anchored.add(n)
                continue
            after = s[en:en+80]
            mrev = re.match(r'\s*（([^（）]*)）', after)
            if mrev and CJK.search(mrev.group(1)):
                lab = bool(LABEL.search(mrev.group(1)))
                out.append(dict(c='REV', l=i, k=k, t=t, lab=lab, br=mrev.group(1)[:40], ctx=s[max(0, st-30):en+50]))
                anchored.add(n); continue
            if GLOSS.match(after) or PREGLOSS.search(s[max(0, st-40):st]):
                anchored.add(n); continue
            if related(n, anchored): continue
            out.append(dict(c='FN' if k == 'fn' else 'DANG', l=i, k=k, t=t, ctx=s[max(0, st-35):en+35]))
            anchored.add(n)  # report first only per paragraph
    return out
if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    js = sys.argv[sys.argv.index('--json')+1] if '--json' in sys.argv else None
    if js in args: args.remove(js)
    files = args or sorted(f for f in os.listdir('.') if f.endswith('.md') and f not in ('nav.md',))
    allres = {}; C = collections.Counter()
    for f in files:
        r = check(f); allres[f] = r
        for x in r: C[(x['c'])] += 1
    for f in files:
        cc = collections.Counter(x['c'] for x in allres[f])
        if cc: print(f, dict(cc))
    print('TOTAL', dict(C))
    if js: json.dump(allres, open(js, 'w'), ensure_ascii=False, indent=0)
