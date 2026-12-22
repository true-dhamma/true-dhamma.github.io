#!/usr/bin/env python3
import sys, subprocess, html, json, collections, os, re, importlib.util
from pathlib import Path

sys.path.insert(0, '/workspace/true-dhamma/_buddhadhamma/reader-kit/tools')
from render_review_diff import render_pair, CSS, strip_generated

REPO = '/workspace/true-dhamma'
BASE = '5c5f3c0'
APPLY = '6e97b1e'
N1C = '119cc88'
N2C = '7b628af'
BOOK = N2C
OUT = sys.argv[1]
SYNC = sys.argv[2] if len(sys.argv) > 2 else '__DELIVERY_SYNC_HASH__'
WORK = Path('/workspace/reader-work/m-review-reader-fix-t19u')
esc = html.escape

def git_show(rev, path):
    return subprocess.run(['git', '-C', REPO, 'show', f'{rev}:{path}'],
                          capture_output=True, text=True).stdout

def load_pass1_replacements():
    p = WORK / 'apply_pass1.py'
    src = p.read_text()
    # Execute only the definition + R() calls, not main()
    ns = {}
    # cut off at if __name__
    cut = src.split('if __name__')[0]
    exec(compile(cut, str(p), 'exec'), ns)
    recs = list(ns['REPLACEMENTS'])
    # main() also appended B06-19.. and 23c/d etc. by recs.append after building from REPLACEMENTS
    # Those after "def main" are in the cut-off? No, they're inside main().
    # Re-parse the append/recs in main from applied-pass1 + the source of those recs.
    # Safer: also parse the dict literals in main() that call recs.append
    # We'll add the ones not already in REPLACEMENTS by reading applied + matching
    # from the script's recs.append blocks via a second pass below.
    extra_pat = re.compile(
        r'recs\.append\(\s*\{(.*?)\}\s*\)',
        re.S)
    tail = src.split('def main', 1)[1]
    for m in extra_pat.finditer(tail):
        block = m.group(1)
        def gv(key):
            mm = re.search(rf'"{key}":\s*"((?:\\.|[^"\\])*)"', block)
            return bytes(mm.group(1), 'utf-8').decode('unicode_escape') if mm else ''
        # The above unicode_escape can mangle unicode. Use literal eval instead.
    # Better: run a tiny extract
    return recs, src

def extract_main_appends(src):
    """Extract recs.append({...}) dicts from main() using ast-less string parse of quoted fields."""
    out = []
    tail = src.split('def main', 1)[1]
    for m in re.finditer(r'recs\.append\(\s*\{(.*?)\}\s*\)', tail, re.S):
        block = '{' + m.group(1) + '}'
        # Use a restricted literal eval by wrapping as python dict with only str/bool
        try:
            d = ast_literal_dict(block)
            if 'file' in d and 'old' in d and 'new' in d:
                out.append(d)
        except Exception as e:
            print('WARN parse append', e, block[:80])
    return out

def ast_literal_dict(block):
    import ast
    # allow trailing type/item without quotes issues: already quoted in source
    # Source uses "type": "行文", "item": "B06-19", ...
    # Some lines have typ vs type - already "type"
    node = ast.parse(f'data = {block}', mode='exec')
    assign = node.body[0]
    return ast.literal_eval(assign.value)

recs, src = load_pass1_replacements()
extras = extract_main_appends(src)
# extras may duplicate if any R() also in main; dedupe by (file,item,old)
seen = {(r['file'], r['item'], r['old']) for r in recs}
for e in extras:
    key = (e['file'], e.get('item',''), e['old'])
    key2 = (e['file'], e.get('item',''))
    seen_items = {(r['file'], r['item']) for r in recs}
    if key not in seen and key2 not in seen_items:
        recs.append({
            'file': e['file'], 'old': e['old'], 'new': e['new'],
            'type': e.get('type') or e.get('typ'), 'item': e.get('item',''),
            'note': e.get('note',''), 'allow_multi': e.get('allow_multi', False),
        })
        seen.add(key)

def first_line(text, needle):
    if not needle:
        return None
    lines = text.splitlines()
    for i, l in enumerate(lines, 1):
        if needle in l:
            return i
    return None

def all_lines(text, needle):
    return [i for i, l in enumerate(text.splitlines(), 1) if needle in l]

A0 = []
for r in recs:
    path = f"_buddhadhamma/{r['file']}"
    base = git_show(BASE, path)
    after = git_show(APPLY, path)
    ln = first_line(after, r['new']) or first_line(base, r['old']) or first_line(after, r['old'])
    if ln is None:
        # try a shorter distinctive slice
        for n in (r['new'], r['old']):
            if len(n) > 40:
                ln = first_line(after, n[:40]) or first_line(base, n[:40])
                if ln:
                    break
    if ln is None:
        print('WARN no line', r['item'], r['file'], r['old'][:60])
        ln = 1
    A0.append({
        'id': r['item'], 'file': r['file'], 'line': ln,
        'old': r['old'], 'new': r['new'],
        'cat': r['type'], 'pass': 't19u', 'why': r.get('note') or '',
        'count': 1,
    })

# Retro: changed lines in APPLY vs BASE not already covered by a pass1 old/new on that line
def changed_lines(rev1, rev2, fn):
    path = f'_buddhadhamma/{fn}'
    old = git_show(rev1, path).splitlines()
    new = git_show(rev2, path).splitlines()
    out = []
    for i, (a, b) in enumerate(zip(old, new), 1):
        if a != b:
            out.append((i, a, b))
    return out

cover = collections.defaultdict(set)
for e in A0:
    cover[e['file']].add(e['line'])
    # also mark lines where old appeared in BASE
    path = f"_buddhadhamma/{e['file']}"
    for ln in all_lines(git_show(BASE, path), e['old'][:80] if len(e['old'])>80 else e['old']):
        cover[e['file']].add(ln)

book_changed = set()
diffn = subprocess.check_output(
    ['git','-C',REPO,'diff','--name-only',BASE,APPLY,'--','_buddhadhamma'], text=True)
for p in diffn.splitlines():
    if p.endswith('.md') and p.startswith('_buddhadhamma/') and p.count('/')==1:
        book_changed.add(Path(p).name)

A_retro = []
rid = 0
for fn in sorted(book_changed):
    for ln, a, b in changed_lines(BASE, APPLY, fn):
        if ln in cover[fn]:
            continue
        rid += 1
        # classify
        if '「' in a or '」' in a:
            cat, why = '格式', '回溯：方引号改为“”。'
            item = f'T19-R{rid:02d}'
        elif '精神训练' in a or '精神修行' in a:
            cat, why = '用词', '回溯：精神训练／精神修行 → 修学或修行。'
            item = f'T19-R{rid:02d}'
        elif '佛法' in a and '教义' in a:
            cat, why = '用词', '回溯：教义与佛教／宗教搭配，不与佛法搭配。'
            item = f'T19-R{rid:02d}'
        elif '心刹那' in a or ('mind moment' in a.lower()) or ('心识刹那' in b and '心识刹那' not in a):
            cat, why = '用词', '回溯：心刹那 → 心识刹那。'
            item = f'T19-R{rid:02d}'
        elif '终点' in a or ('目标' in a and '终极目标' in b and '终极目标' not in a):
            cat, why = '用词', '回溯：修行目标义改为终极目标。'
            item = f'T19-R{rid:02d}'
        elif '佛' in b and '佛' not in a:
            cat, why = '用词', '回溯：过去佛名加「佛」。'
            item = f'T19-R{rid:02d}'
        else:
            cat, why = '用词', '回溯：按本批新增规范改写。'
            item = f'T19-R{rid:02d}'
        A_retro.append({
            'id': item, 'file': fn, 'line': ln,
            'old': a, 'new': b, 'cat': cat, 'pass': 't19u-retro',
            'why': why, 'count': 1,
        })

A_apply = A0 + A_retro

A1_raw = json.loads((WORK/'applied-n1.json').read_text())['applied']
A1 = []
for i, e in enumerate(A1_raw, 1):
    path = f"_buddhadhamma/{e['file']}"
    after = git_show(N1C, path)
    before = git_show(APPLY, path)
    ln = first_line(after, e['new']) or first_line(before, e['old'])
    if ln is None:
        ln = first_line(after, e['new'][:40]) or first_line(before, e['old'][:40]) or 1
        print('WARN N1 line', e['file'], e['old'][:60])
    A1.append({
        'id': f'N1-{i:02d}', 'file': e['file'], 'line': ln,
        'old': e['old'], 'new': e['new'], 'cat': e['type'],
        'pass': 't19u-N1', 'why': e.get('note') or '', 'count': 1,
    })

A2_raw = json.loads((WORK/'applied-n2.json').read_text())['applied']
A2 = []
for i, e in enumerate(A2_raw, 1):
    A2.append({
        'id': f'N2-{i:02d}', 'file': e['file'], 'line': 243,
        'old': e['old'], 'new': e['new'], 'cat': e['type'],
        'pass': 't19u-N2', 'why': e.get('note') or '', 'count': 1,
    })

# persist normalized
norm = {'apply': A_apply, 'n1': A1, 'n2': A2, 'n3': []}
(WORK/'applied-normalized.json').write_text(
    json.dumps(norm, ensure_ascii=False, indent=2)+'\n')
print('items apply', len(A0), 'retro', len(A_retro), 'n1', len(A1), 'n2', len(A2))

PASS_LABEL = {
    't19u': '应用轮', 't19u-retro': '回溯',
    't19u-N1': 'N校第一遍', 't19u-N2': 'N校第二遍',
}
CAT_ZH = {
    '行文': '行文', '用词': '用词', '格式': '格式', '标点': '标点',
    '不顺': '不顺', '二次翻译腔': '二次翻译腔',
}

def para(lines, k):
    a = k
    while a > 0 and lines[a-1].strip():
        a -= 1
    b = k
    while b < len(lines)-1 and lines[b+1].strip():
        b += 1
    return a, b

def cats(c):
    return '、'.join(f'{CAT_ZH.get(k,k)} {v}' for k, v in c.most_common())

def occ(L):
    d = collections.Counter()
    for e in L:
        d[e['cat']] += e.get('count', 1) or 1
    return d, sum(d.values())

def arts(L, base, newrev):
    out = []
    for fn in sorted({e['file'] for e in L}):
        path = f'_buddhadhamma/{fn}'
        old = git_show(base, path).split('\n')
        new = git_show(newrev, path).split('\n')
        # git_show keeps no extra trailing issues: split('\n') may have final empty
        if old and old[-1] == '':
            old = old[:-1]
        if new and new[-1] == '':
            new = new[:-1]
        if len(old) != len(new):
            raise SystemExit(f'line count mismatch {fn}: {len(old)} vs {len(new)}')
        groups = collections.OrderedDict()
        for e in sorted((x for x in L if x['file']==fn), key=lambda e: e['line']):
            groups.setdefault(para(new, e['line']-1), []).append(e)
        for (a, b), es in groups.items():
            B = '\n'.join(old[a:b+1])
            Af = '\n'.join(new[a:b+1])
            x, y, meta = render_pair(B, Af)
            if strip_generated(x) != B or strip_generated(y) != Af:
                raise SystemExit(f'render mismatch {fn} {a+1}-{b+1}')
            items = ''.join(
                f'<li><b>{esc(e["id"])} · {esc(PASS_LABEL.get(e["pass"], e["pass"]))} · {esc(CAT_ZH.get(e["cat"], e["cat"]))}</b>：'
                f'<span class="o">{esc(e["old"])}</span> → <span class="n">{esc(e["new"])}</span>'
                f'<br><i>理由：</i>{esc(e["why"] or "（见条目）")}</li>'
                for e in es
            )
            out.append(
                f'<article><h3>{esc(fn)}　第 {a+1}–{b+1} 行 · {len(es)} 条</h3>'
                f'<ul>{items}</ul>'
                f'<div class="pair"><div><b>改前（{base}）</b><div class="text">{x}</div></div>'
                f'<div><b>改后（{newrev}）</b><div class="text">{y}</div></div></div></article>'
            )
    return out

def rej(quote, body):
    return f'<div class="rej"><div class="q">{esc(quote)}</div><p>{body}</p></div>'

o0, n0 = occ(A_apply); c0 = collections.Counter(e['cat'] for e in A_apply)
o1, n1 = occ(A1); c1 = collections.Counter(e['cat'] for e in A1)
o2, n2 = occ(A2); c2 = collections.Counter(e['cat'] for e in A2)
c0_src = collections.Counter(e['cat'] for e in A0)
c_ret = collections.Counter(e['cat'] for e in A_retro)

PROMPT = (WORK/'pt19u.txt').read_text(encoding='utf-8')

P003_NOW = (
    '“我”和“我所”（即“我的”）通常不足以清楚区分图中渴爱、我慢、见解这三类执着。'
    '因此，须将笼统的“我”进一步明晰：“我是”或“我就是这个”，是我慢的表达。'
    '“这是我的自我”（即对固定身份的执着）是见解的表达。至于“我所”，则是渴爱的表达。'
    '其中，“我慢”一词在中文语境中往往只让人想到傲慢和攀比，其实它的内涵更广。'
    '它不仅包含各种形式的比较，例如“我比他高”“我比他低”或“我与他相等”，'
    '甚至连生起“我是”或“我不是”的自我感，也包含在内。'
)
REC_A = '「勤行」（精勤的造作）'
REC_B = '「勤行」（精进之行）'

summary = f'''<h1>《佛法》读者润色 · t19u 应用轮、N 校与交付</h1>
<section>
<p>分支 <code>m-review-reader-fix-t19u</code>：基线 <code>{BASE}</code> → 应用轮 <code>{APPLY}</code> → N 校第一遍 <code>{N1C}</code> → N 校第二遍 <code>{N2C}</code>。N 校第三遍 0 条，无新提交；第三遍已用完整 reader 规范，因此亦即第 N 次，书稿仍为 <code>{BOOK}</code>。本交付套件同步提交：<code>{SYNC}</code>。全部本地提交，未推送。没有开始 B10。P-003 已关闭并写入正文；P-004 仍开放，未写入正文。</p>
<p><b>应用轮（含本批新增规范之回溯）{len(A_apply)} 条、{n0} 处</b>（{cats(c0)}）。其中点名落实 {len(A0)} 条（{cats(c0_src)}），已完成章节按增量规范回溯 {len(A_retro)} 条（{cats(c_ret)}）。涉及 14 个书稿文件。分号由基线 7363 降至应用轮后 7343，N 校后再降至 7337。</p>
<p><b>N 校第一遍 {len(A1)} 条、{n1} 处</b>（{cats(c1)}；二次翻译腔 {c1.get('二次翻译腔',0)}）。范围锁定应用轮已改句。</p>
<p><b>N 校第二遍 {len(A2)} 条、{n2} 处</b>（{cats(c2)}；二次翻译腔 0）。范围锁定第一遍改句。补回 six-sense-spheres.md 第 243 行「即使」后的主语「见解」。</p>
<p><b>N 校第三遍 0 条、0 处</b>（不顺 0、二次翻译腔 0）。按完整 reader 规范只复核第二遍那一句，保持不动，故结束 N 校（第 3 次即第 N 次，N=3＜5）。</p>
<p>校验（书稿 <code>{BOOK}</code>，相对基线 <code>{BASE}</code>）：Kramdown 0 警告；脚注 2120/2120；AIPali 3300；内链 4325；硬换行 1540；列表项 2485，均未变。<code>check_punctuation.py</code>：总分号 7337（全角 7324，半角 13，半角仅在巴利偈颂），相对 N2 基线 delta 0；方引号 0。latin-allow 本轮新增或调整种姓名小写等词项（已登记）。改动书稿文件 DOM 骨架与基线／前一遍相同。wenyan_scan：N2／N3 无新增文言标记。<code>check_list_patterns.py</code> 仍为 HEAD=36 MIX=7，与本轮改动无关。</p>
</section>
<details><summary>用户原始条目（t19u 点名文句与要求；默认收起）</summary>
<pre class="prompt">{esc(PROMPT)}</pre>
</details>'''

quotes = '<section><h2>一、照录用户要求：未直接采用、部分采纳，以及已照做的要点</h2>'
quotes += '<p>下列「用户原文」均照录 t19u 条目中的点名文句与要求，不改写。先列未直接写入或部分采纳者，再列已按决定落实的要点。</p>'

quotes += '<h3>未直接写入正文，或部分采纳</h3>'
quotes += rej(
'''请将用户提供的 me／mine 一段写入 P-003 位置。并说明「作为之缺陷」是什么；在意思清楚之前，不要把该括注写进 P-003 段。''',
'<b>P-003 已按用户提供正文写入并关闭</b>。写入时按新规范将原稿中的破折号改为括注，并将两项并列定义之间的分号改为句号。现文：'
f'<span class="n">{esc(P003_NOW)}</span>'
'<br><b>「作为之缺陷」不属于 P-003 段</b>，而在 <code>law-of-kamma.md</code> 投生之缺陷（gati-vipatti）末例（约第 832 行）。'
'泰文作「กรณีหลังนี้ อาจมีปโยควิบัติซ้ำด้วย」，英文作 “this final example may also be accompanied by a defect as regards undertaking”。'
'作为之缺陷＝payoga-vipatti（ปโยควิบัติ），与作为之成就（payoga-sampatti）成对。末例说一位贤德有技能的人处在与其技能不符的职位、成为他人负担且自身不乐，这既可归入投生处境之缺陷，也可能同时属于作为之缺陷。'
'原处仅将「伴随着」润为「兼有」，<b>未把该括注写入 P-003</b>。'
)
quotes += rej(
'''「一个人并非因出生而成为婆罗门…因其行动（kamma）——工作、职业、行为——而成为农夫；」
把 kamma 的括注前移，不要用破折号列举。请核对泰文／英文，看这一展开是否原有。''',
'<b>已前移 kamma 括注，并去掉破折号</b>。核过泰文／英文：工作、职业、行为／lifestyle 这一展开原有，故以括注保留，不删。农夫后的分号改为逗号。同句「业使得这一代人流转」之 pajā／หมู่ประชา 改为「众生」（见已落实的 B05-4）。'
)
quotes += rej(
'''B05-7 涉及速行心、认知系列、心刹那、思、ahosi-kamma、意志活动、习惯性重复的段落，要用准确的阿毗达摩译名。增加阿毗达摩词表。''',
'<b>已采用阿毗达摩译名并新增 <code>glossary-abhidhamma.csv</code></b>：速行心、速行心路过程（不用「认知系列」）、心识刹那、思／速行思、无效业、思造作、重复习行。'
'标题「停止结果的业」改用阿毗达摩译名；正文仍说明「不再结果」及「先前已造作」两义，<b>后一义不强制混译为「无效业」</b>。'
)
quotes += rej(
'''修订「目标」规范：用「终极目标」或「道果涅槃」；先前改成「终点」的，能改则改。''',
'<b>规范已修订为 RT15-2／RT19-2，点名处与可行的回溯处已改为「终极目标」</b>。'
'仍保留的「终点」不是此义，例如：缘起循环「并不是终点」、译序「这段旅程现在到了终点」、经文「触证它们的终点、它们的顶点」、偈颂「识已达其终点」。未强行改这些用法。'
)
quotes += rej(
'''新规则：破折号——不得已才用。''',
'<b>点名处已去掉不当破折号，并写入 RT19-12</b>。书中其余大量既有破折号未在本遍强行清空，以免过改；增量清单已注明。'
)
quotes += rej(
'''「无法见法」改为「不能见法」；避免笨拙的「法…法」重复。''',
'<b>已改为「不能见法」</b>。N 校第一遍曾为减轻「见解／见法」叠用而删去「即使」后的主语「见解」，易被读成「执着已经非常接近真理」。N 校第二遍补回「见解」：「那么即使见解已经非常接近真理，最终仍会成为障碍，使人不能见法。」「见解」与「不能见法」是对照，不是赘余重复。'
)

quotes += '<h3>已按用户决定落实的要点（不是否定）</h3>'
quotes += rej('「亦称物理法则；能量法则；物理现象法则；物理无机秩序；物理定律。」按列举规则处理分号。',
'短别称并列，内层无顿号，已改为顿号。该句不分号。')
quotes += rej('「是由尼乾陀派（Nigaṇṭhā）所持，该派即耆那教徒」希望不用破折号的写法。',
'已并入括注，不用破折号；正文转写按小写规范作 nigaṇṭhā，并已登记 latin-allow。')
quotes += rej('「根据果报的地点（pākaṭṭhāna），亦即存在领域（bhava），分类」建议改为「或者说」。',
'已按用户建议改为「或者说存在领域（bhava）分类」。')
quotes += rej('「业使得这一代人流转。」把「一代、这一代、这一代人、这一代众生、人类」写入词表，并全书检查翻译腔。',
'已写入规范 RT19-5。点名的 pajā／หมู่ประชา 处改为「众生」；「这一代的众生」去掉「这一代的」。有实际世代对比义的「一代人」保留，不机械替换。')
quotes += rej('把「监督和管理行为…」改回「对行为加以监督和管理…」。',
'已按用户要求回退，避免「监督和管理行为」的歧义。')
quotes += rej('过去佛名（拘留孙、拘那含牟尼、迦叶）后面要加「佛」；句法上要能把舍利弗和这些佛区分开。',
'已加「佛」，并写作「舍利弗（Sāriputta），过去的拘留孙佛……」，以免呼格被读成与佛并列。同段后文及 three-characteristics.md 相应句亦已补「佛」。')
quotes += rej('B06-9 至 B06-13 润色不顺的句子（清净、不被贪恋、不受时间限制、指代涅槃、认知之门）；改正英文分号滥用。',
'已整句润色：去掉叠床同义、英文分号改为句号或逗号，并把相关「目标」改为「终极目标」。N 校第一遍又对残留不顺、破折号与分号做了锁定范围内的复读。')
quotes += rej('正文里的印度语／巴利／梵文转写应小写（śūdra、kṣatriya、vaiśya）；登记 latin-allow。',
'已改为小写词目形式（含 kṣatriya，不作 Kṣatriyaḥ；Vaishya 作 vaiśya），并登记 latin-allow。种姓列举因内层已有顿号，顶层分号保留。')
quotes += rej('「而佛法教义中的 dakkhiṇā 指的是」——去掉多余的「教义」。',
'已去掉赘余的「教义」。')
quotes += rej('嵌套括号用方括号〔〕。',
'点名处内层已改用〔〕。并写入 RT19-9：禁止句号后再另起括注尾巴。')
quotes += rej('「精神训练」不是通顺中文；确认为「修学」或「修行」。改写该段叠用的破折号。',
'点名的三学一段已改为「修学」，并去掉两处双破折号。已完成章节按增量回溯「精神训练／精神修行」。对 tisikkhā／三学优先用「修学」。')
quotes += rej('把「（bhāvita-kāya）。（这里的“身”……）」改写成通顺中文。',
'已合并为一句：「……称为“身的修习圆满”（bhāvita-kāya），这里的“身”（kāya）指“五门之集”（pañcadvārika-kāya）。」')
quotes += rej('「教义中（例如“不退法”……」一处，修正嵌套括号并理顺。',
'已拆开嵌套括注与「例如」，并去掉「佛法教义」搭配。')
quotes += rej('「佛法是悲观主义教义」改回「佛教」（R13-1 补充）。',
'已改为「佛教是悲观主义教义」，并按同一补充回溯已完成章节中的「佛法……教义」。')
quotes += rej('「社会或群体关系相关的方面」——核对 B07 L435 的改动；若原文已清楚则改回。',
'已回退。B07 把已清楚的「社会或群体关系」改成「社群」属于过度统一。')
quotes += rej('bhāvitindriya 那句不要用破折号。',
'已不用破折号，改以「即」点明「已修习诸根者」与「身的修习圆满」的关系。')
quotes += rej('禁止方引号「」；在交付流程中加入检查，有则失败。',
'书稿中原有方引号已改为“”。已增加 <code>check_punctuation.py</code>（及 check_corner_quotes.py 包装），有则失败。本交付方引号为 0。')
quotes += rej('「并决心不再重复，并将此决心告知他人」——避免叠用「并…并」。',
'已改写，去掉叠床的「并…并」，并写入 RT19-13。')
quotes += rej('「加强社群的努力并非为了提升某种集体认同」——改写成自然的中文。',
'已改为：「巩固社群的努力，并非为了提升某种集体认同，而是为每个个体的成熟与兴盛创造支持的环境。」并去掉原句「为了为」之病。')
quotes += '</section>'

rules = '''<section><h2>二、规范变更（本次交付）</h2>
<h3>reader-style-guide</h3>
<ul>
<li><b>RT19-1</b>：必须一段一句、从中文母语佛法读者的视角读；整章扫过、只改格式或词表，不算读过。润色为先，然后校对。不要抠字眼抠到中文不顺。</li>
<li><b>RT15-2 修订／RT19-2</b>：修行所向用「终极目标」或「道果涅槃」；此义不再使用「终点」。此前误改「终点」者，可行则改回。</li>
<li><b>RT19-3／R13-1 补充</b>：教义与佛教／宗教搭配，不与佛法搭配。</li>
<li><b>RT19-4</b>：过去佛名加「佛」；勿使弟子与过去佛并列相混，呼格须写清楚。</li>
<li><b>RT19-5</b>：「一代／这一代人／人类」等常是翻译腔，按语境酌改（pajā 可作「众生」），不可机械替换。</li>
<li><b>RT19-6</b>：上下文允许时用阿毗达摩译名；见 glossary-final.csv（reader-t19u）与 glossary-abhidhamma.csv。</li>
<li><b>RT19-7</b>：「精神训练／精神修行」改为「修学」或「修行」；对三学优先「修学」。</li>
<li><b>RT19-8</b>：正文转写小写（śūdra、kṣatriya、vaiśya、nigaṇṭhā）；专名、书名、URL、ID 除外；改动登记 latin-allow。</li>
<li><b>RT19-9</b>：嵌套括号内层用〔〕；禁止句号后再另起括注尾巴。</li>
<li><b>RT19-10</b>：禁止方引号「」，改用“”。交付前 check_punctuation.py 有则失败。</li>
<li><b>RT19-11</b>：禁止英文分号滥用；短并列用顿号或「或」；仅内层已有顿号时顶层用分号。每遍与基线比较，不得无故增加。</li>
<li><b>RT19-12</b>：「——」不得已才用；避免一段两处双破折号。</li>
<li><b>RT19-13</b>：避免「并……并」「而……而」等连词叠床；明显违规才改。</li>
<li>社群／群体：已清楚的「社会或群体关系」不因「社群」规范而改掉。</li>
</ul>
<h3>reader-workflow 与工具</h3>
<ul>
<li>交付／提交前跑 <code>tools/check_punctuation.py</code>（方引号门禁 + 分号计数对比基线）。另有 <code>check_corner_quotes.py</code>、<code>check_semicolons.py</code> 包装。</li>
<li>本批增量清单：<code>rounds/m-review-reader-fix-t19u/increment.md</code>；回溯只勾增量。</li>
</ul>
<h3>词表与 latin-allow</h3>
<ul>
<li>新增 <code>glossary-abhidhamma.csv</code>；glossary-final.csv 中 mind-moment（cittakkhaṇa）作「心识刹那」。</li>
<li>latin-allow 登记：śūdra、kṣatriya、vaiśya、nigaṇṭhā 等；并调整本轮相关词项。</li>
</ul>
<p>另已同步 pending-items.md、PROJECT-PLAN.md、revision-guide.md，以及本批 increment.md、过程报告。</p>
</section>'''

keep = '''<section><h2>三、不改／暂不改（缘由）</h2>
<ul>
<li><b>P-004</b> 脚注「勤行」的英文解释语（calm-and-insight.md 约第 1375 行，脚注 [105]）：按 RT16-2 只登记、不自行替换，请用户手改。见第四节。</li>
<li><b>「作为之缺陷」括注</b>：不写入 P-003；保留在业章投生之缺陷末例，仅润「伴随着」为「兼有」。</li>
<li><b>既有破折号</b>：未在本遍全书清空。只处理点名处与明显叠床、以及回溯时顺手碰到的个别处。</li>
<li><b>仍保留的「终点」</b>：非修行目标义（循环「并不是终点」、译序旅程、经文「触证它们的终点」、偈颂「识已达其终点」等）。</li>
<li><b>law-of-kamma.md 约第 397 行</b>「似乎没有在佛法（Dhamma）教义中使用」：回溯时未改。N 校不扩大范围，留待后批按 R13-1 处理。</li>
<li><b>four-noble-truths.md 脚注 [1]</b> 解释 sāmukkaṁsikā-dhammadesanā 时用「殊胜的佛法教义」「佛陀亲自揭示和解释的佛法教义」：是对该巴利术语的对译说明，本轮未改，以免把术语定义改窄或改偏。</li>
<li><b>path-factors-of-virtuous-conduct.md 第 195 行</b>「在佛法中，道德教义必须……」：不是「佛法教义」搭配，保留。</li>
<li><b>半角分号</b>：仅存于巴利偈颂，不动。</li>
<li><b>check_list_patterns.py 既有 HEAD=36 MIX=7</b>：非本轮引入，不在本批强行统一。</li>
<li>P-004 之外，本轮未把其他英文解释词自行换成中文法义（RT16-2 仍有效）。</li>
</ul>
</section>'''

pend = f'''<section><h2>四、待决事项与已决登记</h2>
<h3>仍开放</h3>
<table>
<tr><th>编号</th><th>事项</th><th>建议</th></tr>
<tr><td>P-004</td><td>脚注「勤行」的英文解释语（<code>calm-and-insight.md</code> 约第 1375 行，脚注 [105]）。现文以英语 volitional formations of striving 解释「勤行」，对应神足公式中的 padhāna-saṅkhāra（欲定勤行等）。按 RT16-2 勿自行替换，请用户手改。</td><td>
<b>建议 A（推荐）</b>：{esc(REC_A)}<br><br>
<b>建议 B</b>：{esc(REC_B)}
</td></tr>
</table>
<h3>已决（本轮及此前）</h3>
<p><b>P-003</b> 缘起章 me／mine 一段：用户 t19u 已提供正文，已整段写入并关闭。破折号改为括注，两项定义之间的分号改为句号。「作为之缺陷」不属本段，见第一节。</p>
<p><b>P-001</b> 法数后缀规则、<b>P-002</b>「思考者」与「被思考的概念」、以及 t15u／t16u 已决事项（含 D-B01-4 废止）仍有效。详见 <code>_buddhadhamma/reader-kit/pending-items.md</code>。</p>
<p>本轮无新增 P- 号。</p>
</section>'''

n3sec = f'''<section><h2>五、N 校第二遍与第三遍</h2>
<h3>N 校第二遍（{N1C} → {N2C}）</h3>
<p>范围锁定第一遍 29 处改句。按完整 reader 规范复读后，<b>1 条、1 处</b>（不顺 1、二次翻译腔 0）：six-sense-spheres.md 第 243 行，补回「即使见解已经非常接近真理」的主语，避免被读成「执着已经非常接近真理」。对照见第六节。</p>
<h3>N 校第三遍（亦即第 N 次）</h3>
<p>范围只锁定第二遍这一句：「那么即使见解已经非常接近真理，最终仍会成为障碍，使人不能见法。」主语已清楚，「见解」与「不能见法」是对照，文句通顺，无残留破折号、英文分号、方引号或连词叠床。</p>
<p><b>0 条、0 处</b>（不顺 0、二次翻译腔 0）。未改书稿，无新提交，无 N3 对照段。因此结束 N 校（N=3＜5）。</p>
</section>'''

style = (
    'body{background:#0f1115;color:#e6e6e6;font:15px/1.75 "Noto Sans CJK SC","PingFang SC",sans-serif;margin:0 auto;max-width:1400px;padding:24px}'
    'h1,h2,h3{color:#9cdcfe}h2{font-size:18px}h3{font-size:16px}'
    'article,section{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:12px 16px;background:#161a22}'
    '.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}'
    '.text{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:10px}'
    'ul{padding-left:20px}li{margin:6px 0}.o{color:#ff9aa8}.n{color:#8fe3b5}'
    'table{border-collapse:collapse;width:100%}td,th{border:1px solid #2d3340;padding:6px;vertical-align:top}th{background:#1d2330}'
    'code{color:#ce9178}details{border:1px solid #2d3340;border-radius:8px;padding:8px 16px;margin:18px 0;background:#161a22}'
    'summary{cursor:pointer;color:#9cdcfe;font-weight:600}'
    'pre.prompt{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:12px;color:#c8c8c8}'
    '.rej{border-top:1px solid #2d3340;padding-top:8px;margin-top:12px}.q{background:#0b0d12;border-left:3px solid #ce9178;padding:8px 12px;white-space:pre-wrap}'
    + CSS
)

print('building arts...', flush=True)
n1a = arts(A1, APPLY, N1C)
n2a = arts(A2, N1C, N2C)
allA = A_apply + A1 + A2
ab = arts(allA, BASE, BOOK)
print('arts', 'N1', len(n1a), 'N2', len(n2a), 'all', len(ab), flush=True)

doc = (
    f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
    f'<title>m-review-reader-fix-t19u 润色对照</title><style>{style}</style></head><body>'
    + summary + quotes + rules + keep + pend + n3sec
    + f'<section><h2>六、N 校第二遍单独对照（{N1C} → {N2C}，{len(n2a)} 段，{len(A2)} 条）</h2></section>' + ''.join(n2a)
    + f'<section><h2>七、N 校第一遍单独对照（{APPLY} → {N1C}，{len(n1a)} 段，{len(A1)} 条）</h2></section>' + ''.join(n1a)
    + f'<section><h2>八、全部逐段对照（{BASE} → {BOOK}，{len(ab)} 段；应用轮、回溯与 N 校合并，改后为终稿）</h2></section>' + ''.join(ab)
    + '</body></html>'
)
Path(OUT).write_text(doc, encoding='utf-8')
print('ok', os.path.getsize(OUT))
