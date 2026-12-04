#!/usr/bin/env python3
"""S4 t43u 暗色完整语境审阅 HTML（t45u：同一段落块内按遍次排列左右 before/after 对照；N 校未改只标明）。"""
from __future__ import annotations
import collections, csv, io, json, re, subprocess, sys
from pathlib import Path
from html import escape as esc
KIT = Path("/workspace/true-dhamma/_buddhadhamma/reader-kit")
sys.path.insert(0, str(KIT / "tools"))
from render_review_diff import CSS, render_pair, strip_generated

REPO = "/workspace/true-dhamma"
ROUND = KIT / "rounds/m-review-reader-S4-t43u"
START, APP, N1, N2, N3 = "2aaa89f", "5815450", "2db5589", "2735ff6", "f748681"
REVS = [("起点", START), ("应用遍", APP), ("N1", N1), ("N2", N2), ("N3", N3)]
CAT_COLS = ["术语", "体例", "脚注对齐", "句式", "不顺", "二次翻译腔"]
EXPECTED = {
    "应用遍": {"n": 254, "cats": {"术语": 227, "体例": 23, "不顺": 3, "句式": 1, "二次翻译腔": 0}},
    "N1": {"n": 11, "cats": {"体例": 8, "术语": 2, "脚注对齐": 1, "二次翻译腔": 0, "不顺": 0}},
    "N2": {"n": 2, "cats": {"体例": 1, "术语": 1, "二次翻译腔": 0, "不顺": 0}},
    "N3": {"n": 0, "cats": {"二次翻译腔": 0, "不顺": 0}},
}

def git_show(rev, path):
    return subprocess.run(["git", "-C", REPO, "show", f"{rev}:{path}"], capture_output=True, text=True, check=True).stdout.split("\n")

def book_order():
    out = subprocess.check_output(["git", "-C", REPO, "ls-tree", "--name-only", f"{N3}:_buddhadhamma"], text=True)
    all_md = sorted(Path(x).name for x in out.splitlines() if x.endswith(".md"))
    nav = "\n".join(git_show(N3, "_buddhadhamma/nav.md"))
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

RECS = {"应用遍": load_json("applied.json"), "N1": load_json("applied-n1.json"),
        "N2": load_json("applied-n2.json"), "N3": load_json("applied-n3.json")}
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
    "pre.prompt{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:12px;color:#c8c8c8}"
    + CSS
)
warn = ""
if mismatches:
    warn = "<section><h2>计数核对警告</h2><ul>" + "".join(f"<li>{esc(x)}</li>" for x in mismatches) + "</ul></section>"

def gloss_changes():
    d = subprocess.run(["git", "-C", REPO, "diff", START, N3, "--", "_buddhadhamma/reader-kit/glossary-final.csv"], capture_output=True, text=True).stdout
    add, rem = [], []
    for l in d.splitlines():
        if l.startswith("+++") or l.startswith("---"): continue
        if l.startswith("+"): add.append(l[1:])
        elif l.startswith("-"): rem.append(l[1:])
    def fmt(l):
        r = next(csv.reader(io.StringIO(l)))
        return r
    li = []
    for l in add:
        r = fmt(l)
        li.append(f"<li><b>{esc(r[2] or r[1])}</b>：{esc(r[3])}</li>")
    return li, len(add), len(rem)
gl_li, gl_add, gl_rem = gloss_changes()

summary = f"""<h1>m-review-reader-S4-t43u 术语落实：应用遍与 N1～N3 对照</h1>
<section>
<p>分支 <code>m-review-reader-S4-t43u</code>。本步书稿起点 <code>{START}</code>（S3 交付终点）→ 应用遍 <code>{APP}</code> → t45u 审阅版式登记 <code>7414a46</code>（只改 kit）→ t46u 登记 <code>a96c8c9</code>（只改 kit）→ N1 <code>{N1}</code> → N2 <code>{N2}</code> → N3 <code>{N3}</code>（0 处，书稿相对 N2 无差异）。N 校到此结束，不做 N4。只在本地提交，未推送。不开 S5、S6、B12。P-017～P-021 已决，已在 S4 落实。</p>
<p>范围：S4 术语落实涉及多章，43 个顶层书稿按 <code>nav.md</code> 目录顺序全文列出。共 20 个书稿在 S4 有改动；其余的章也列出，段落全部折叠。</p>
<p>版式按 t45u：同一个段落块里，第一组是应用遍的左右对照（左 before＝起点 <code>{START}</code>，右 after＝应用遍 <code>{APP}</code>）；其后每一次 N 校，该次改了本段就在下方再列一组左右对照（左是该次 N 校的 before，即上一遍改完的文本，右是 after），没改本段就只标明「Nx 校未改」。两侧都用颜色标出相对于另一侧的改动（红色删除线＝仅在这一侧有，绿色下划线＝仅在这一侧有）。有改动的段落默认展开；未改动的段落放进默认折叠的 <code>&lt;details&gt;</code>。N3 全书 0 处，所以每个改动段落都标「N3 校未改」。</p>
<p><b>应用遍</b>：{esc(phrase('应用遍'))}。</p>
<p><b>N1</b>：{esc(phrase('N1'))}。</p>
<p><b>N2</b>：{esc(phrase('N2'))}。</p>
<p><b>N3</b>：{esc(phrase('N3'))}。N 校结束（N=3）。</p>
<p>开放栏：无开放待决。</p>
</section>"""

def row(label, k):
    n, c = rows[k]
    return f'<tr><td>{esc(label)}</td><td class="num">{n}</td>' + "".join(f'<td class="num">{c[x]}</td>' for x in CAT_COLS) + "</tr>"
sec1 = f"""<section><h2>一、分类计数</h2>
<p>下列数字与父级核对一致，并已与 <code>applied.json</code>、<code>applied-n1.json</code>、<code>applied-n2.json</code>、<code>applied-n3.json</code> 再核（每条一个 json 记录）。</p>
<table><tr><th>遍次</th><th>合计</th>{''.join(f'<th>{x}</th>' for x in CAT_COLS)}</tr>
{row(f'应用遍（{APP}）','应用遍')}{row(f'N1（{N1}）','N1')}{row(f'N2（{N2}）','N2')}{row(f'N3（{N3}）','N3')}
</table>
<p>应用遍没有梵语类别条目；「梵文」→「梵语」（T40-13）在当前书稿中无需改动。「脚注对齐」是 T40-12 的脚注同步（N1 一条：virtuous 脚注 [60]）。二次翻译腔四遍均为 0，不顺：应用遍 3、N1 0、N2 0、N3 0。</p>
</section>"""
sec2 = """<section><h2>二、否定或部分否定、未直接采用的用户意见</h2>
<p>没有。本步没有否定、部分否定或未直接采用的用户意见。</p>
<p>t43u「全部按推荐」已按当时写出的推荐定案（P-017～P-021），并在 S4 落实。t45u 的审阅版式在本 HTML 中落实；t46u 只是登记，本步不执行 S5、S6。</p>
</section>"""
sec3 = f"""<section><h2>三、本轮新增或修改的规范</h2>
<h3>t45u 审阅版式（交付说明，不是行文规范）</h3>
<p>用户 t45u 原话：『你现在review中一个段落是上下结构，改成左右结构，左边是before 右边是after 方便我对照。另外如果N校未改就不用列出内容来，只是标明Nx校未改即可。如果N校改了，那么在应用遍改的下方，再列一个Nx的before（即应用遍改完的）和after即可。另外，你现在是修改放到一起去了，可以恢复成例如m-review-reader-B10-t25u-review那样的左右。左边before和右边after在展示内容的同时，都用颜色标出了相对于另一侧改了什么地方。后续review按此输出，之前的不用重新再做。』已写入 <code>reader-workflow.md</code> 第五节和 <code>delivery-policy-current.md</code>（提交 <code>7414a46</code>）。本 HTML 按此版式生成；已交付的 S3 审阅 HTML 不重做。</p>
<h3>t46u：S5、S6 核查全书；后续 Bx 改完后核对正文与脚注（只登记）</h3>
<p>用户 t46u 原话：『为了避免歧义，S5需要核查全书，而不是B00至今。S6也是核查全书，并且这个流程写入workflow：后续Bx批次如果有修改润色，那么改完后也需要核查改完后正文和脚注是否匹配。你先记下来，到时候执行的时候按此执行。』已写入 <code>reader-workflow.md</code> 第五节 5b（提交 <code>a96c8c9</code>）。本步不执行 S5、S6，也没有把它们写成已开。</p>
<h3>词表（<code>glossary-final.csv</code>）S4 定译更新</h3>
<p>应用遍已把 t43u 已决与用户已定术语写入词表（本交付步骤没有再改词表）：新增／替换 {gl_add} 行，删除旧行 {gl_rem} 行。</p>
<ul>{''.join(gl_li)}</ul>
<p>S4 期间还登记了 <code>tools/latin-allow.json</code> 中被批准的拉丁词变动（awakened L1034、calm L17／L1014、nibbana L685；N1 删去 virtuous L1135 一条），并在 N1～N3 中写了 <code>increment*.md</code>。没有新增行文规范；T40-1、T40-12、RT19-9 等均为既有条文。</p>
</section>"""
sec4 = ("<details><summary>四、用户本轮原始 prompt 全文（默认收起）：t43u 原话、t45u、t46u 原话、用户任务 1～6 原文、S4 应用遍任务说明</summary>"
        f'<pre class="prompt">{esc(PROMPT)}</pre></details>')
sec5 = """<section><h2>五、待决事项</h2>
<p>开放栏：无开放待决（<code>pending-items.md</code>）。未新开 P-。</p>
<p>已决 P-017（samāpatti／等至与定，建议 A）、P-018（死生智，建议 A）、P-019（施教者／受教者，建议 C）、P-020（一）（寂静境，建议 B）、P-020（二）（思惟智，建议 B）、P-021（自然过程分两类，建议 A）：t43u『全部按推荐』，已在 S4 应用遍落实并写入 <code>glossary-final.csv</code>。</p>
</section>"""
sec6 = """<section><h2>六、不改／暂不改的项目及理由</h2>
<ul>
<li><b>第七章 awakened-beings L1063 删掉的「亦即次第住禅」不恢复</b>：EN 原文是 "all nine 'gradual stages of meditative attainment' (anupubbavihāra-samāpatti)"，没有这个别名；「次第住禅」只是旧中文稿自己加的说法，会模糊已决的区分：九次第住（anupubbavihāra）、九次第定（anupubbavihāra-samāpatti）。图题与 alt 已作「九次第定」。现文：这八种解脱涵盖了所有九次第定（anupubbavihāra-samāpatti），如图“禅修成就的次第”所示。</li>
<li><b>wise-reflection 上一步 L633（及 L569）</b>仍是「名色遍知（nāmarūpa-pariggaha）」，与 L639「名色缘摄受（nāmarūpapaccaya-pariggaha）」的 pariggaha 译法不同（遍知／摄受）。不在 S4 已决范围，也不是 N1 改动；留给 S5／S6 全书核查时参考，不新开待决。十六观智第（2）项「缘摄受智」不动。</li>
<li><b>calm-and-insight 脚注 [26]</b> 原有的同形相连括号「即八定（samāpatti）（参见：…」不是 S4 引入（<code>2aaa89f</code> 已如此，S4 只把「八等至」改成「八定」），未改。</li>
<li><b>path-factors-of-concentration L173</b> 更早就有的同形嵌套括号「（参见附注 18.1“法随观（Dhammānupassanā）的含义”）」不是 S4 引入，未改。S4 引入的唯一一处同形嵌套（nibbana L645）已在 N2 改为〔〕。</li>
<li><b>十六观智列表中的引号分布</b>：（1）（2）（3）（13）（15）名称带引号，（14）道智、（16）省察智与列表项（4）～（12）不带。这是原稿分布，与 EN 一致，统一会改变引号方案，不做。</li>
<li><b>calm L546「每次成就之间」、nibbana L769「这些等至」、happiness L2410、calm L143</b>：N1 看过，读来自然，不改。</li>
<li><b>非 samāpatti 的「成就」</b>（sampadā、动词达成、道果成就、神通成就等）、「见取」及其他「见」、非 vīthi 的「心识过程」、非 sucarita 三项的「善行」、三宝 awakened L1913：核过，不改。</li>
<li><b>七清净顶层编号</b>未动；十六观智列表的 ol→ul 是 t41u 已批准的唯一结构例外，已恢复冻结。</li>
</ul></section>"""

# ---- chapters ----
order = book_order()
toc = ["<section><h2>七、全书逐段对照（按 nav.md 目录顺序）</h2>",
       "<p>有改动的段落默认展开：第一组为应用遍的左右对照，其后依次是 N1、N2、N3，改了就在下方再列一组左右对照，没改只标「Nx 校未改」。未改动的段落默认折叠，点开可见终稿全文。没有改动的章也列出，段落全部折叠。</p><ul>"]
chapters = []
tot_chg = tot_same = 0
pass_changed = collections.Counter()
for fn in order:
    T = [git_show(rev, f"_buddhadhamma/{fn}") for _, rev in REVS]
    assert len({len(t) for t in T}) == 1, fn
    assert T[3] == T[4], fn  # N3 0 changes
    title = chapter_title(T[4], fn)
    blocks = []; n_chg = n_same = 0
    for a, b in para_spans(T[4]):
        P = ["\n".join(t[a:b+1]) for t in T]
        cap = f"{fn} {cap_lines(a, b)}"
        if len(set(P)) == 1:
            blocks.append(f'<details class="same"><summary>{esc(cap)}（未改）</summary><div class="text dim">{esc(P[4])}</div></details>\n')
            n_same += 1
            continue
        n_chg += 1
        groups = []
        # 应用遍
        if P[1] != P[0]:
            pass_changed["应用遍"] += 1
            m = meta_for(fn, a, b, "应用遍")
            groups.append(f'<div class="grp"><div class="grp-h">应用遍（{START} → {APP}）{("：" + esc(m)) if m else ""}</div>'
                          + pair(f"改前（{START}，本步起点原文）", f"改后（{APP}，应用遍）", P[0], P[1], START, APP) + "</div>")
        else:
            groups.append('<div class="unch">应用遍未改</div>')
        for i, name in ((2, "N1"), (3, "N2"), (4, "N3")):
            if P[i] != P[i-1]:
                pass_changed[name] += 1
                m = meta_for(fn, a, b, name)
                prev = {2: f"{APP}，应用遍改完", 3: f"{N1}，N1 改完", 4: f"{N2}，N2 改完"}[i]
                groups.append(f'<div class="grp"><div class="grp-h">{name} 校（{REVS[i-1][1]} → {REVS[i][1]}）{("：" + esc(m)) if m else ""}</div>'
                              + pair(f"改前（{prev}）", f"改后（{REVS[i][1]}，{name}）", P[i-1], P[i], REVS[i-1][1], REVS[i][1]) + "</div>")
            else:
                groups.append(f'<div class="unch">{name} 校未改</div>')
        blocks.append(f'<article class="chg" id="{esc(fn)}-L{a+1}"><h3>{esc(cap)}</h3>' + "".join(groups) + "</article>\n")
    tot_chg += n_chg; tot_same += n_same
    toc.append(f'<li><a href="#ch-{esc(fn)}">{esc(fn)}</a> · {esc(title)}（改动段落 {n_chg}，未改段落 {n_same}）</li>')
    chapters.append(f'<section id="ch-{esc(fn)}"><h2>{esc(fn)} · {esc(title)}</h2><p class="meta">改动段落 {n_chg}，未改段落 {n_same}</p>' + "".join(blocks) + "</section>\n")
toc.append(f"</ul><p>合计：改动段落 {tot_chg}，未改段落 {tot_same}。其中应用遍改了 {pass_changed['应用遍']} 段，N1 改了 {pass_changed['N1']} 段，N2 改了 {pass_changed['N2']} 段，N3 改了 {pass_changed['N3']} 段。</p></section>")

doc = ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
       f"<title>m-review-reader-S4-t43u 术语落实对照</title><style>{style}</style></head><body>"
       + summary + warn + sec1 + sec2 + sec3 + sec4 + sec5 + sec6 + "\n".join(toc) + "".join(chapters) + "</body></html>\n")
out = Path(sys.argv[1]); out.write_text(doc, encoding="utf-8")
print("ok", out, out.stat().st_size, "changed", tot_chg, "same", tot_same, dict(pass_changed), "mismatch", mismatches)
