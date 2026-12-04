#!/usr/bin/env python3
"""S5 t43u 暗色完整语境审阅 HTML（t45u：同一段落块内按遍次排列左右 before/after 对照；N1 未改只标明）。"""
from __future__ import annotations
import collections, csv, io, json, re, subprocess, sys
from pathlib import Path
from html import escape as esc
KIT = Path("/workspace/true-dhamma/_buddhadhamma/reader-kit")
sys.path.insert(0, str(KIT / "tools"))
from render_review_diff import CSS, render_pair, strip_generated

REPO = "/workspace/true-dhamma"
ROUND = KIT / "rounds/m-review-reader-S5-t43u"
START, APP, N1 = "3d70efc", "2cdda72", "abf0a34"
REVS = [("起点", START), ("应用遍", APP), ("N1", N1)]
CAT_COLS = ["括注改〔〕", "说话人标签", "插入语加〔〕", "不顺", "二次翻译腔"]
EXPECTED = {
    "应用遍": {"n": 191, "cats": {"括注改〔〕": 96, "说话人标签": 94, "插入语加〔〕": 1, "不顺": 0, "二次翻译腔": 0}},
    "N1": {"n": 0, "cats": {"不顺": 0, "二次翻译腔": 0}},
}

def git_show(rev, path):
    return subprocess.run(["git", "-C", REPO, "show", f"{rev}:{path}"], capture_output=True, text=True, check=True).stdout.split("\n")

def book_order():
    out = subprocess.check_output(["git", "-C", REPO, "ls-tree", "--name-only", f"{N1}:_buddhadhamma"], text=True)
    all_md = sorted(Path(x).name for x in out.splitlines() if x.endswith(".md"))
    nav = "\n".join(git_show(N1, "_buddhadhamma/nav.md"))
    names = [Path(m).name for m in re.findall(r"\]\(([^)]+\.md)\)", nav)]
    order = ["nav.md"] if "nav.md" in all_md else []
    for n in names + all_md:
        if n in all_md and n not in order:
            order.append(n)
    assert len(order) == 43, len(order)
    return order

def para_spans(lines):
    i, e = 0, len(lines)
    while i < e:
        a = i
        while i < e and lines[i].strip():
            i += 1
        while i < e and not lines[i].strip():
            i += 1
        yield a, i - 1

def chapter_title(lines, fn):
    for ln in lines[:40]:
        if ln.startswith("title:"):
            t = ln.split(":", 1)[1].strip().strip('"').strip("'")
            return t.split("|")[0].strip() or fn
        if ln.startswith("# "):
            return ln[2:].strip()
    return fn

def cap_lines(a, b):
    return f"第 {a+1} 行" if a == b else f"第 {a+1}–{b+1} 行"

def load_json(n):
    return json.loads((ROUND / n).read_text(encoding="utf-8"))

def index_recs(L):
    by = collections.defaultdict(list)
    for e in L:
        ls = e.get("lines")
        if isinstance(ls, int):
            ls = [e["line"] + k for k in range(ls)]
        for ln in ls or [e.get("line")]:
            if ln:
                by[e["file"], int(ln)].append(e)
    return by

def recs_in_span(idx, fn, a, b):
    seen, out = set(), []
    for ln in range(a + 1, b + 2):
        for e in idx.get((fn, ln), []):
            if e["id"] not in seen:
                seen.add(e["id"]); out.append(e)
    return out

RECS = {"应用遍": load_json("applied.json"), "N1": load_json("applied-n1.json")}
IDX = {k: index_recs(v) for k, v in RECS.items()}
mismatches = []
rows = {}
for k, L in RECS.items():
    c = collections.Counter(e["cat"] for e in L)
    rows[k] = (len(L), c)
    if len(L) != EXPECTED[k]["n"]:
        mismatches.append(f"{k} 总数 json={len(L)} 父级={EXPECTED[k]['n']}")
    for cat, v in EXPECTED[k]["cats"].items():
        if c[cat] != v:
            mismatches.append(f"{k} {cat} json={c[cat]} 父级={v}")
    assert set(c) <= set(CAT_COLS), (k, set(c) - set(CAT_COLS))

def phrase(k):
    n, c = rows[k]
    return f"{n} 处（" + "、".join(f"{x} {c[x]}" for x in CAT_COLS if c[x] or x in ("不顺", "二次翻译腔")) + "）"

def meta_for(fn, a, b, passname):
    es = recs_in_span(IDX[passname], fn, a, b)
    if not es:
        return ""
    cats = "、".join(dict.fromkeys(e["cat"] for e in es))
    return f"{cats}（{'、'.join(e['id'] for e in es)}）"

def side(label, cls, html_):
    return f'<div><div class="lab">{esc(label)}</div><div class="text">{html_}</div></div>'

def pair(bl, br, before, after, bl_rev, af_rev):
    left, right, info = render_pair(before, after)
    assert info["mode"] == "character-diff", info
    assert strip_generated(left) == before and strip_generated(right) == after
    return f'<div class="pair">{side(bl, "", left)}{side(br, "", right)}</div>'

# ---- fixed sections ----
PROMPT = (ROUND / "user-prompt.md").read_text(encoding="utf-8")
style = (
    "body{background:#0f1115;color:#e6e6e6;font:15px/1.75 \"Noto Sans CJK SC\",\"PingFang SC\",sans-serif;margin:0 auto;max-width:1400px;padding:24px}"
    "h1,h2,h3{color:#9cdcfe}h1{font-size:22px}h2{font-size:18px}h3{font-size:15px;margin:0 0 8px}"
    "article,section{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:12px 16px;background:#161a22}"
    "details{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:8px 16px;background:#161a22}"
    "summary{cursor:pointer;color:#9cdcfe;font-weight:600}"
    "details.same{background:#12151c;border-color:#252a33;margin:8px 0;padding:6px 16px}"
    "details.same summary{color:#8a94a6;font-weight:400}"
    ".pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}"
    ".text{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:10px;overflow-wrap:anywhere}"
    ".dim{color:#b0b4bc}.lab{color:#8aa;font-size:12px;margin-bottom:4px}"
    ".meta{color:#9aa3b2;font-size:13px;margin:0 0 8px}"
    ".grp{margin:10px 0 0}.grp-h{color:#c8d0dc;font-size:13px;font-weight:600;margin:0 0 4px}"
    ".unch{color:#8a94a6;font-size:13px;margin:8px 0 0;padding:3px 10px;border-left:3px solid #2d3340}"
    "ul{padding-left:20px}li{margin:6px 0}code{color:#ce9178}"
    "table{border-collapse:collapse;margin:10px 0}td,th{border:1px solid #2c313a;padding:4px 8px;vertical-align:top}"
    "th{background:#1b2028;color:#c8d0dc}td.num{text-align:right}"
    "pre.prompt,pre.pitem{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:12px;color:#c8c8c8}"
    + CSS
)
warn = ""
if mismatches:
    warn = "<section><h2>计数核对警告</h2><ul>" + "".join(f"<li>{esc(x)}</li>" for x in mismatches) + "</ul></section>"

summary = f"""<h1>m-review-reader-S5-t43u 经文引文〔〕核查（T40-10）：应用遍与 N1 对照</h1>
<section>
<p>分支 <code>m-review-reader-S5-t43u</code>。本步书稿起点 <code>{START}</code>（S4 交付终点）→ 应用遍 <code>{APP}</code> → N1 <code>{N1}</code>（0 处，书稿未动）。N 校结束（N=1），不做 N2。</p>
<p>范围：S5 核查全书（t46u），43 个顶层书稿按 <code>nav.md</code> 目录顺序全文列出。应用遍改动落在 18 个书稿文件；其余的章也列出，段落全部折叠。</p>
<p>版式按 t45u：同一个段落块里，第一组是应用遍的左右对照（左 before＝起点 <code>{START}</code>，右 after＝应用遍 <code>{APP}</code>），两侧都用颜色标出相对于另一侧的改动；N1 校没有改任何段落，所以下方只标「N1 校未改」，不列内容。有改动的段落默认展开，未改动的段落默认折叠，用户 prompt 默认折叠。</p>
<p><b>应用遍</b>：{esc(phrase('应用遍'))}。</p>
<p><b>N1</b>：{esc(phrase('N1'))}。</p>
<p>开放栏：开放待决是 P-022～P-025（见第五节），交付后停下，不开 S6、B12。</p>
</section>"""

def row(label, k):
    n, c = rows[k]
    return f'<tr><td>{esc(label)}</td><td class="num">{n}</td>' + "".join(f'<td class="num">{c[x]}</td>' for x in CAT_COLS) + "</tr>"
sec1 = f"""<section><h2>一、分类计数</h2>
<p>下列数字与 <code>applied.json</code>、<code>applied-n1.json</code> 逐条核对一致（每处一个 json 记录）。</p>
<table><tr><th>遍次</th><th>合计</th>{''.join(f'<th>{x}</th>' for x in CAT_COLS)}</tr>
{row(f'应用遍（{APP}）','应用遍')}{row(f'N1（{N1}）','N1')}
</table>
<p>括注改〔〕：括注内容是译者所加、巴利原文没有（交叉引用「参见附注……」、省略补全、补入的指代或对象、称谓的身份说明、整句说明），其中 3 处在非 blockquote 引文（正文 2 处自恣套语、脚注 1 处 MN 51 引文）。说话人标签：行首独立「人名：」整体加〔〕，冒号在括号内；含 2 处「佛陀回答说：」。插入语加〔〕：用户示例「梵行（brahmacariya）〔也就是佛陀的教法〕」。应用遍没有术语、体例、句式类改动；二次翻译腔 0，不顺 0。N1 全部类别均为 0，二次翻译腔 0，不顺 0。</p>
</section>"""
sec2 = """<section><h2>二、否定或部分否定、未直接采用的用户意见</h2>
<p>没有。本步没有否定、部分否定或未直接采用的用户意见。用户示例「婆罗门〔阿罗汉〕」「梵行（brahmacariya）〔也就是佛陀的教法〕」已按原意落实；t46u 的「核查全书」已按全书执行。</p>
</section>"""
sec3 = """<section><h2>三、本轮新增或修改的规范</h2>
<ul>
<li><b>reader-workflow.md 第二节 5c（S5 操作细则）</b>：T40-10 的实施办法，只补操作细节，没有改写用户已定条文。判断标准是括注、破折号、说话人提示的内容是否出现在 VRI 巴利原文；加〔〕、保留（）、说话人标签、插入语标点、记录要求和后续 Bx 重核各有一条。5c 末尾已改为「S5 应用遍与 N1 已做，S6 未开」。</li>
<li><b>tools/frozen_check.py</b>：<code>speaker</code>（〔X：〕标签）一项原来要求计数不变；S5 起改为「基线已有的标签不得减少或改动，允许新增」，并在输出里列出 <code>speaker_labels_added</code>（本轮新增 82 个 8 字以内的标签，其余较长标签不在该正则内）。</li>
<li><b>pending-items.md</b>：登记 P-022～P-025；开放栏开头改为「开放待决是 P-022～P-025」（四条的选项和推荐没有改）。</li>
<li><b>PROJECT-PLAN.md</b>：S5 状态更新（应用遍、N1 为 0、N 校结束、完整包已交付、停下）。</li>
<li><b>t45u 审阅版式</b>：本 HTML 按 t45u 落实（同段左右对照，N1 未改只标明）。这是交付说明，不是行文规范。</li>
<li><b>VRI 上网例外</b>（t40u 任务 3）：只用于核对经文引用；网址与核对过的经记在 <code>increment.md</code> 第 3 节、<code>increment-n1.md</code> 第 4 节，原始 VRI 文件不在仓库内。</li>
</ul></section>"""
sec4 = ("<details><summary>四、用户本轮原始 prompt 全文（默认收起）：t45u、t46u 原话，用户任务 3 原文，S5 应用遍、N1、交付任务</summary>"
        f'<pre class="prompt">{esc(PROMPT)}</pre></details>')

pend = (KIT / "pending-items.md").read_text(encoding="utf-8")
ps = pend[pend.index("### P-022"):pend.index("## 已决")]
items = re.split(r"(?m)^(?=### P-0\d\d)", ps)
items = [x.strip() for x in items if x.strip().startswith("### P-0")]
assert len(items) == 4, len(items)
sec5 = ("<section><h2>五、待决事项</h2>"
        "<p>开放待决是 <b>P-022～P-025</b>（S5 应用遍新开）。四条都是「分不清是不是经文原文」的个别项，书稿没有改这四处（N1 核对：对应行与起点逐行相同）。以下是 <code>pending-items.md</code> 的现文（当前文本、A／B 全文、推荐和理由）。</p>"
        + "".join(f'<pre class="pitem">{esc(x)}</pre>' for x in items)
        + "<p>已决：P-017～P-021（t43u『全部按推荐』），S4 已落实，本步未动。</p></section>")
sec6 = """<section><h2>六、不改／暂不改的项目及理由</h2>
<ul>
<li><b>纯中文括注 137 处里保留 45 处</b>：同一巴利词的释义对应（「色（可见物）」「须陀洹（入流者）」「集（起因）」「灭（止息）」「行蕴（造作）」「乐味（益处）」等，31）；并列的另一种译法（「（或可见的善）」「（可见的）」「（微妙的）」，Dhp 98 下方的旧译整行，5）；枚举编号「（一）（二）」（2）；经文原有括注的译法（Nd II 14 括号段、AN 9.36 末项「（或依想受灭而得）」，巴利确有 saññāvedayitanirodha，2）；词汇表或作者定义（citta「（所缘）」、arūpa「（色）」，2）；非巴利引文（阿育王敕令「（自己的）」，1）；P- 候选 2（P-024、P-025）。</li>
<li><b>中巴混写括注 39 处里只改 1 处</b>（faith-and-confidence L110「参见附注」）；其余是「（pali；中文）」「（pali = 中文）」类释义对应，保留。巴利原名括注一律不改〔〕。</li>
<li><b>叙述句式的说话人提示保留 5 处</b>：「一位比丘问道：」（AN 7.54 问话处有 etadavoca）、「佛陀说：」（SN 12.17 有 bhagavā avoca）、「世尊回答」（SN 12.12）、「佛陀回答说：」（DN 11 有 bhagavā … etadavoca）、「苏摩长老尼则回答」（SN 5.2 有 paccabhāsi）。巴利有同样的主语加动词，不是独立标签。已有〔X：〕的 20 处标签不动。</li>
<li><b>破折号「——」不成批改〔〕</b>：引文里的破折号多对应巴利的 seyyathidaṃ、yadidaṃ 或并列从句；只有用户示例那种「也就是……」插入语改了。</li>
<li><b>正文引文里的 31 处中文括注只改 3 处</b>：其余 28 处是作者的译名说明或作者自己的例句（「“修习”或“（圆满）修习”」「被（他人）缠缚」等），不是经文引文，保留。</li>
<li><b>边界类（已记录，非待决）</b>：约 25 处「省略补全／并列项合并」括注（如「色〔受、想、行、识〕」「〔耳、鼻、舌、身、意亦同。〕」）按 T40-10 标成了〔〕，N1 看过，保留〔〕。</li>
<li><b>VRI 未核出处（只记录）</b>：awakened L1694（CV 11，律藏小品文件 vin03m 起未取到）；AN 的 s0404m5 及以后分册未取到，锁定范围内没有出处落在其中。</li>
<li><b>其他观察，不属于 T40-10，不改</b>：calm-and-insight 正文「安住于此〔初禅〕」与脚注 53「若他安住（于初禅）」措辞本来就不一致，留给 S6（T40-12）；the-buddhist-teachings-on-desire L179 两个相邻〔〕读来通顺，不合并；「尊者殊胜」与「殊胜尊者」称谓不统一，不在本步范围。</li>
<li><b>没有做</b>：N2、S6、B12；没有改书稿图片、SVG；没有 push。</li>
</ul></section>"""

# ---- chapters ----
order = book_order()
toc = ["<section><h2>七、全书逐段对照（按 nav.md 目录顺序）</h2>",
       "<p>有改动的段落默认展开：第一组为应用遍的左右对照，N1 校没有改任何段落，只标「N1 校未改」。未改动的段落默认折叠，点开可见终稿全文。</p><ul>"]
chapters = []
tot_chg = tot_same = 0
pass_changed = collections.Counter()
for fn in order:
    T = [git_show(rev, f"_buddhadhamma/{fn}") for _, rev in REVS]
    assert len({len(t) for t in T}) == 1, fn
    assert T[1] == T[2], fn  # N1 0 changes
    title = chapter_title(T[2], fn)
    blocks = []; n_chg = n_same = 0
    for a, b in para_spans(T[2]):
        P = ["\n".join(t[a:b+1]) for t in T]
        cap = f"{fn} {cap_lines(a, b)}"
        if len(set(P)) == 1:
            blocks.append(f'<details class="same"><summary>{esc(cap)}（未改）</summary><div class="text dim">{esc(P[2])}</div></details>\n')
            n_same += 1
            continue
        n_chg += 1
        groups = []
        pass_changed["应用遍"] += 1
        m = meta_for(fn, a, b, "应用遍")
        groups.append(f'<div class="grp"><div class="grp-h">应用遍（{START} → {APP}）{("：" + esc(m)) if m else ""}</div>'
                      + pair(f"改前（{START}，本步起点原文）", f"改后（{APP}，应用遍）", P[0], P[1], START, APP) + "</div>")
        groups.append('<div class="unch">N1 校未改</div>')
        blocks.append(f'<article class="chg" id="{esc(fn)}-L{a+1}"><h3>{esc(cap)}</h3>' + "".join(groups) + "</article>\n")
    tot_chg += n_chg; tot_same += n_same
    toc.append(f'<li><a href="#ch-{esc(fn)}">{esc(fn)}</a> · {esc(title)}（改动段落 {n_chg}，未改段落 {n_same}）</li>')
    chapters.append(f'<section id="ch-{esc(fn)}"><h2>{esc(fn)} · {esc(title)}</h2><p class="meta">改动段落 {n_chg}，未改段落 {n_same}</p>' + "".join(blocks) + "</section>\n")
toc.append(f"</ul><p>合计：改动段落 {tot_chg}，未改段落 {tot_same}。应用遍改了 {pass_changed['应用遍']} 段，N1 改了 0 段。</p></section>")

doc = ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
       f"<title>m-review-reader-S5-t43u 经文引文〔〕核查对照</title><style>{style}</style></head><body>"
       + summary + warn + sec1 + sec2 + sec3 + sec4 + sec5 + sec6 + "\n".join(toc) + "".join(chapters) + "</body></html>\n")
out = Path(sys.argv[1]); out.write_text(doc, encoding="utf-8")
print("ok", out, out.stat().st_size, "changed", tot_chg, "same", tot_same, dict(pass_changed), "mismatch", mismatches)
