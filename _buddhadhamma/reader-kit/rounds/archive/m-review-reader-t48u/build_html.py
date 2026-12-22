#!/usr/bin/env python3
"""t48u 暗色完整语境审阅 HTML（t45u 左右对照；N1 未改只标明；t48u 四视角附在改动段下方）。
用法: build_html.py <输出 html>
"""
from __future__ import annotations
import collections, json, re, subprocess, sys
from pathlib import Path
from html import escape as esc
KIT = Path("/workspace/true-dhamma/_buddhadhamma/reader-kit")
sys.path.insert(0, str(KIT / "tools"))
from render_review_diff import CSS, render_pair, strip_generated

REPO = "/workspace/true-dhamma"
ROUND = KIT / "rounds/m-review-reader-t48u"
START, APP, N1 = "ab71bfa", "67b9d6d", "3aa0604"
REVS = [("起点", START), ("应用遍", APP), ("N1", N1)]
CAT_COLS = ["二次翻译腔", "不顺", "翻译腔", "标点", "其他"]
EXPECTED = {"应用遍": {"n": 4, "cats": {"二次翻译腔": 2, "不顺": 2}}, "N1": {"n": 0, "cats": {"二次翻译腔": 0, "不顺": 0}}}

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

APPLIED, N1REC = load_json("applied.json"), load_json("applied-n1.json")

def norm_cat(c):
    return c.split("（")[0]

cnt_app = collections.Counter(norm_cat(e["cat"]) for e in APPLIED)
mismatches = []
if len(APPLIED) != EXPECTED["应用遍"]["n"]:
    mismatches.append(f"应用遍总数 {len(APPLIED)}")
for k, v in EXPECTED["应用遍"]["cats"].items():
    if cnt_app[k] != v:
        mismatches.append(f"应用遍 {k} {cnt_app[k]}≠{v}")
assert set(cnt_app) <= set(CAT_COLS), cnt_app
assert all(not e["changed"] for e in N1REC) and len(N1REC) == 4

def recs_in_span(L, fn, a, b):
    return [e for e in L if e["file"] == fn and a + 1 <= e["line"] <= b + 1]

def side(label, html_):
    return f'<div><div class="lab">{esc(label)}</div><div class="text">{html_}</div></div>'

def pair(bl, br, before, after):
    left, right, info = render_pair(before, after)
    assert info["mode"] == "character-diff", info
    assert strip_generated(left) == before and strip_generated(right) == after
    return f'<div class="pair">{side(bl, left)}{side(br, right)}</div>'

def four_view(e, title):
    rows = [("TH／Pali", e["th_pali"]), ("EN", e["en"]), ("reader 规范与全书规范", e["norms"]), ("CN 母语读者视角（最高原则）", e["cn_reader"])]
    return (f'<div class="fv"><div class="fv-h">{esc(title)}</div><table class="fvt">'
            + "".join(f'<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>' for k, v in rows) + "</table></div>")

PROMPT = (ROUND / "user-prompt.md").read_text(encoding="utf-8")
style = (
    "body{background:#0f1115;color:#e6e6e6;font:15px/1.75 \"Noto Sans CJK SC\",\"PingFang SC\",sans-serif;margin:0 auto;max-width:1400px;padding:24px}"
    "h1,h2,h3{color:#9cdcfe}h1{font-size:22px}h2{font-size:18px}h3{font-size:15px;margin:0 0 8px}"
    "article,section{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:12px 16px;background:#161a22}"
    "details{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:8px 16px;background:#161a22}"
    "summary{cursor:pointer;color:#9cdcfe;font-weight:600}"
    "details.same{background:#12151c;border-color:#252a33;margin:8px 0;padding:6px 16px}"
    "details.same summary{color:#8a94a6;font-weight:400}"
    "details.n1fv{margin:6px 0 0;padding:4px 12px;background:#12151c}"
    ".pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}"
    ".text{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:10px;overflow-wrap:anywhere}"
    ".dim{color:#b0b4bc}.lab{color:#8aa;font-size:12px;margin-bottom:4px}"
    ".meta{color:#9aa3b2;font-size:13px;margin:0 0 8px}"
    ".grp{margin:10px 0 0}.grp-h{color:#c8d0dc;font-size:13px;font-weight:600;margin:0 0 4px}"
    ".unch{color:#8a94a6;font-size:13px;margin:8px 0 0;padding:3px 10px;border-left:3px solid #2d3340}"
    ".fv{margin:10px 0 0}.fv-h{color:#d7ba7d;font-size:13px;font-weight:600;margin:0 0 4px}"
    "table.fvt th{width:11em;text-align:left;white-space:nowrap}table.fvt td{text-align:left}"
    "ul{padding-left:20px}li{margin:6px 0}code{color:#ce9178}"
    "table{border-collapse:collapse;margin:10px 0}td,th{border:1px solid #2c313a;padding:4px 8px;vertical-align:top}"
    "th{background:#1b2028;color:#c8d0dc}td.num{text-align:right}"
    "pre.prompt,pre.pitem{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:12px;color:#c8c8c8}"
    + CSS
)
warn = ""
if mismatches:
    warn = "<section><h2>计数核对警告</h2><ul>" + "".join(f"<li>{esc(x)}</li>" for x in mismatches) + "</ul></section>"

def ph_app():
    return f"{len(APPLIED)} 处（" + "、".join(f"{x} {cnt_app[x]}" for x in CAT_COLS) + "）"

summary = f"""<h1>m-review-reader-t48u：P-022～P-025 已决落实、四视角与 T40-6 全局澄清（应用遍与 N1 对照）</h1>
<section>
<p>分支 <code>m-review-reader-t48u</code>。本步书稿起点 <code>{START}</code>（S5 交付终点）→ 应用遍 <code>{APP}</code> → N1 <code>{N1}</code>（0 处，书稿未动）。N 校结束（N=1），不做 N2。S6 未开，B12 未开。</p>
<p><b>本步只改了三个书稿文件：<code>introduction.md</code>、<code>three-characteristics.md</code>、<code>nibbana-supreme-peace.md</code>。</b>其他章节按用户 t48u「其他的不回溯」没有动。按 S5 的做法，43 个顶层书稿按 <code>nav.md</code> 目录顺序全文列出，没有改动的章和段落全部折叠。</p>
<p>版式按 t45u：同一个段落块里，第一组是应用遍的左右对照（左 before＝起点 <code>{START}</code>，右 after＝应用遍 <code>{APP}</code>），两侧都用颜色标出相对于另一侧的改动；N1 校没有改这些段落，下方只标「N1 校未改」，不列内容。t48u 起每个改动段落的左右对照下方附该段四视角说明（TH／Pali、EN、reader 与全书规范、CN 母语读者），取自 <code>applied.json</code> 与 <code>applied-n1.json</code>。有改动的段落默认展开，未改动的段落默认折叠，用户 prompt 默认折叠。</p>
<p><b>应用遍</b>：书稿 {esc(ph_app())}。</p>
<p><b>N1</b>：0 处（二次翻译腔 0，不顺 0）。</p>
<p>开放待决：<b>无</b>（P-022～P-025 已决，见第五节）。</p>
</section>"""

sec1 = f"""<section><h2>一、分类计数</h2>
<table><tr><th>遍次</th><th>合计</th>{''.join(f'<th>{x}</th>' for x in CAT_COLS)}</tr>
<tr><td>应用遍（{APP}）</td><td class="num">{len(APPLIED)}</td>{''.join(f'<td class="num">{cnt_app[x]}</td>' for x in CAT_COLS)}</tr>
<tr><td>N1（{N1}）</td><td class="num">0</td>{''.join('<td class="num">0</td>' for _ in CAT_COLS)}</tr>
</table>
<p>应用遍：二次翻译腔 2 处是导论脚注 6、三相章脚注 12（一句两个冒号、英文式分号、梵语标注单独成句的标点腔）；不顺 2 处是 P-022（括注解释对中文读者多余）和涅槃章 L797（句中「，也就是说，」叠句末「即」，主干被打断）。N1 对这四处和前后脚注按四视角逐处校对，全部类别均为 0；N1 不改的各处的四视角结论见各段「N1 校未改」下方的折叠说明。</p>
</section>"""

sec2 = """<section><h2>二、本轮新增或修改的规范</h2>
<ul>
<li><b>T40-6 全书全局澄清</b>（<code>revision-guide.md</code> 1.7 标题、引言与 T40-6；<code>reader-style-guide.md</code> RT35-1 标题与补充说明、S1 指针；<code>reader-workflow.md</code> 第〇节第 4 条、第八节检查清单、第十三节）：句中「，也就是说／也就是／包括／特别是／这属于／即 xxx，」这类插入，不论来源、是否为替换括号或双破折号而改出，都要从中文母语读者视角看顺不顺、是否翻译腔、是否标点腔；先改句式，找不到才用括号或破折号。RT35-1 只表示「即」字本身不禁，不收窄 T40-6。用户 t35u 原话保留，用 t47u／t48u 补充说明澄清。</li>
<li><b>应用遍和每一次 N 校用完整 reader 规范加完整全书规范</b>（<code>reader-workflow.md</code> 第二节应用遍第 3 步与 N 校一条；第八节检查清单；<code>revision-guide.md</code> 1.7 引言）：含第〇节与四视角、style-guide 全部有效规则、revision-guide 现行条文及 1.7 T40-1～T40-14，不是简化清单；取代原「只有第 2 次和最后一次用完整规范」。</li>
<li><b>第〇节「四视角（t48u）」</b>（<code>reader-workflow.md</code>）：每次改书稿、每一次校对、每一次审核，对所判断的句子至少同时具备 TH／Pali、EN、reader 与全书规范、CN 母语读者视角四个视角，缺一不可；第 4 条是 reader 批次最重要的，是 reader 规范的最高原则。落实：第三节 <code>applied.json</code>／<code>increment.md</code> 必填 <code>th_pali</code>、<code>en</code>、<code>norms</code>、<code>cn_reader</code>；N 校不改的各处也留结论；第五节审阅 HTML 在改动段落的左右对照下方附四视角说明（本 HTML 即按此）；第八节检查清单新增对应项。</li>
<li><b>pending-items.md</b>：P-022～P-025 移入「已决（t48u）」，开放栏为空。<b>PROJECT-PLAN.md</b>：状态行与第二十节末尾更新（t48u 应用遍、N1 为 0、N 校结束、本次交付完整包；S6、B12 未开）。</li>
<li>改的文件：<code>reader-kit/revision-guide.md</code>、<code>reader-style-guide.md</code>、<code>reader-workflow.md</code>、<code>pending-items.md</code>、<code>PROJECT-PLAN.md</code>；本轮档案在 <code>reader-kit/rounds/m-review-reader-t48u/</code>。</li>
</ul></section>"""

sec3 = ("<details><summary>三、用户原始 prompt（默认收起）：t47u、t48u 原话，逐字照录</summary>"
        f'<pre class="prompt">{esc(PROMPT)}</pre></details>')

pend = (KIT / "pending-items.md").read_text(encoding="utf-8")
ps = pend[pend.index("## 已决（t48u"):pend.index("**原条（历史")]
sec4 = ("<section><h2>四、待决事项</h2><p><b>开放待决为空。</b>P-022～P-025（S5 新开）已由用户 t47u／t48u 定案。以下是 <code>pending-items.md</code> 的现文：</p>"
        f'<pre class="pitem">{esc(ps.strip())}</pre></section>')

sec5 = """<section><h2>五、不改／暂不改的项目及理由</h2>
<ul>
<li><b>其他章节不回溯</b>：用户 t48u「其他的不回溯」。例如 wise-reflection L1128 原有的「，也就是说，」、<code>check_list_patterns</code> 报出的既有 HEAD／MIX，本步都不动。</li>
<li><b>P-023、P-024、P-025 不改书稿</b>：按推荐 A 维持原来的圆括号（P-023 泰文义注已把依次列出的后续禅那放在括号内；P-024、P-025 括注是同一巴利词的释义对应）。</li>
<li><b>涅槃章 L797 同段前面的分号与双破折号</b>：「是不够的；还必须关注」与「——此处也含精神层面的深远利益——」按指示不动；本句不加破折号（T40-2，一段合计最多一处），也不用「最终归宿」。</li>
<li><b>脚注 66、67、83、84</b>（P-022、涅槃章段的相邻脚注）与正文对齐，N1 看过，没有改（T40-12）。</li>
<li><b>没有做</b>：N2、S6、B12；没有改图片、SVG；没有 push。</li>
</ul></section>"""

order = book_order()
toc = ["<section><h2>六、全书逐段对照（按 nav.md 目录顺序）</h2>",
       "<p>有改动的段落默认展开：第一组为应用遍的左右对照，其下是该段四视角说明；N1 校没有改这些段落，只标「N1 校未改」（其下折叠 N1 复核的四视角结论）。未改动的段落默认折叠，点开可见终稿全文。</p><ul>"]
chapters = []
tot_chg = tot_same = 0
found = set()
for fn in order:
    T = [git_show(rev, f"_buddhadhamma/{fn}") for _, rev in REVS]
    assert len({len(t) for t in T}) == 1, fn
    assert T[1] == T[2], fn  # N1 0 changes in book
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
        es = recs_in_span(APPLIED, fn, a, b)
        ns = recs_in_span(N1REC, fn, a, b)
        assert es and ns and len(es) == len(ns), (fn, a)
        for e in es: found.add(e["id"])
        meta = "；".join(f"{e['cat']}（{e['id']}）" for e in es)
        g = (f'<div class="grp"><div class="grp-h">应用遍（{START} → {APP}）：{esc(meta)}</div>'
             + pair(f"改前（{START}，本步起点原文）", f"改后（{APP}，应用遍）", P[0], P[1]) + "</div>")
        fv = "".join(four_view(e, f"四视角说明（应用遍 {e['id']}）") for e in es)
        n1fv = "".join(four_view(e, f"N1 复核四视角结论（{e['id']}，是否改：否）") + f'<div class="meta">脚注对齐（T40-12）：{esc(e["footnote_alignment"])}　范围：{esc(e["scope"])}</div>' for e in ns)
        n1 = f'<div class="unch">N1 校未改</div><details class="n1fv"><summary>N1 校四视角结论（未改，点开）</summary>{n1fv}</details>'
        blocks.append(f'<article class="chg" id="{esc(fn)}-L{a+1}"><h3>{esc(cap)}</h3>{g}{fv}{n1}</article>\n')
    tot_chg += n_chg; tot_same += n_same
    toc.append(f'<li><a href="#ch-{esc(fn)}">{esc(fn)}</a> · {esc(title)}（改动段落 {n_chg}，未改段落 {n_same}）</li>')
    chapters.append(f'<section id="ch-{esc(fn)}"><h2>{esc(fn)} · {esc(title)}</h2><p class="meta">改动段落 {n_chg}，未改段落 {n_same}</p>' + "".join(blocks) + "</section>\n")
assert found == {e["id"] for e in APPLIED}, found
toc.append(f"</ul><p>合计：改动段落 {tot_chg}，未改段落 {tot_same}。应用遍改了 {tot_chg} 段，N1 改了 0 段。</p></section>")

doc = ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
       f"<title>m-review-reader-t48u 应用遍与 N1 对照</title><style>{style}</style></head><body>"
       + summary + warn + sec1 + sec2 + sec3 + sec4 + sec5 + "\n".join(toc) + "".join(chapters) + "</body></html>\n")
out = Path(sys.argv[1]); out.write_text(doc, encoding="utf-8")
print("ok", out, out.stat().st_size, "changed", tot_chg, "same", tot_same, "mismatch", mismatches)
