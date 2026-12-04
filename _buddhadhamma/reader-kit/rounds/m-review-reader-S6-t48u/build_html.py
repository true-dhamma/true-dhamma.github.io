#!/usr/bin/env python3
"""S6 暗色完整语境审阅 HTML（t45u 左右对照；t48u 四视角；N 校未改只标明）。
第一组：起点 5e787c3 → 应用遍终点 0bebde8（含 c661765、be905b1、6ed0799、P-026）。
其后 N1、N2：未改只标「Nx 校未改」；N1 改了脚注 167 则另列一组对照。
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
ROUND = KIT / "rounds/m-review-reader-S6-t48u"
START, APP, N1, N2 = "5e787c3", "0bebde8", "09ec6c1", "d174941"
REVS = [("起点", START), ("应用遍", APP), ("N1", N1), ("N2", N2)]
CAT_COLS = ["二次翻译腔", "不顺", "翻译腔", "标点", "其他"]

# 一条改动可能落在多行（同一段或多点）
EXTRA_LINES = {
    "S6-58": [273, 288, 329, 1237],
    "S6-40": [1545, 2856],
    "S6-46": [802, 805],
}
# 改回后对基线无净差异，不要求出现在对照段里
SKIP_REQUIRED = {"S6-29"}
# 已被 S6-58／P-026 取代，同段只展示 S6-58 的四视角
SUPERSEDED = {"S6-20"}

def git_show(rev, path):
    return subprocess.run(["git", "-C", REPO, "show", f"{rev}:{path}"], capture_output=True, text=True, check=True).stdout.split("\n")

def book_order():
    out = subprocess.check_output(["git", "-C", REPO, "ls-tree", "--name-only", f"{N2}:_buddhadhamma"], text=True)
    all_md = sorted(Path(x).name for x in out.splitlines() if x.endswith(".md"))
    nav = "\n".join(git_show(N2, "_buddhadhamma/nav.md"))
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

APPLIED = load_json("applied.json")
N1REC = load_json("applied-n1.json")
N2REC = load_json("applied-n2.json")

def rec_lines(e):
    fn_id = e.get("id") or e.get("ref")
    ln = int(str(e["line"]).lstrip("L"))
    extra = list(EXTRA_LINES.get(e.get("id") or e.get("ref") or "", []))
    # also try ref for N records
    if e.get("ref") in EXTRA_LINES:
        extra = list(EXTRA_LINES[e["ref"]])
    if ln not in extra:
        extra.insert(0, ln)
    return extra

def recs_in_span(L, fn, a, b, skip=()):
    out = []
    for e in L:
        if e.get("file") != fn:
            continue
        if (e.get("id") in skip) or (e.get("ref") in skip and e.get("id") in SUPERSEDED):
            continue
        if e.get("id") in skip:
            continue
        if any(a + 1 <= ln <= b + 1 for ln in rec_lines(e)):
            out.append(e)
    # drop superseded if the successor is present
    ids = {e.get("id") for e in out}
    if "S6-58" in ids or any(e.get("ref") == "S6-58" for e in out):
        out = [e for e in out if e.get("id") != "S6-20" and not (e.get("ref") == "S6-20" and e.get("id", "").startswith("S6-N"))]
    return out

def side(label, html_):
    return f'<div><div class="lab">{esc(label)}</div><div class="text">{html_}</div></div>'

def pair(bl, br, before, after):
    left, right, info = render_pair(before, after)
    assert strip_generated(left) == before and strip_generated(right) == after
    if before != after and info["mode"] not in ("character-diff", "plain-full-block-large"):
        raise SystemExit(f"unexpected diff mode {info} for {bl}")
    return f'<div class="pair">{side(bl, left)}{side(br, right)}</div>', info["mode"]

def four_view(e, title):
    rows = [("TH／Pali", e["th_pali"]), ("EN", e["en"]), ("reader 规范与全书规范", e["norms"]), ("CN 母语读者视角（最高原则）", e["cn_reader"])]
    extra = ""
    if e.get("footnote_alignment"):
        extra = f'<div class="meta">脚注对齐（T40-12）：{esc(e["footnote_alignment"])}</div>'
    if e.get("scope"):
        extra += f'<div class="meta">范围：{esc(e["scope"])}</div>'
    return (f'<div class="fv"><div class="fv-h">{esc(title)}</div><table class="fvt">'
            + "".join(f'<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>' for k, v in rows) + "</table></div>" + extra)

PROMPT = (ROUND / "user-prompt.md").read_text(encoding="utf-8")
style = (
    "body{background:#0f1115;color:#e6e6e6;font:15px/1.75 \"Noto Sans CJK SC\",\"PingFang SC\",sans-serif;margin:0 auto;max-width:1400px;padding:24px}"
    "h1,h2,h3{color:#9cdcfe}h1{font-size:22px}h2{font-size:18px}h3{font-size:15px;margin:0 0 8px}"
    "article,section{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:12px 16px;background:#161a22}"
    "details{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:8px 16px;background:#161a22}"
    "summary{cursor:pointer;color:#9cdcfe;font-weight:600}"
    "details.same{background:#12151c;border-color:#252a33;margin:8px 0;padding:6px 16px}"
    "details.same summary{color:#8a94a6;font-weight:400}"
    "details.nxfv{margin:6px 0 0;padding:4px 12px;background:#12151c}"
    ".pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}"
    ".text{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:10px;overflow-wrap:anywhere}"
    ".dim{color:#b0b4bc}.lab{color:#8aa;font-size:12px;margin-bottom:4px}"
    ".meta{color:#9aa3b2;font-size:13px;margin:0 0 8px}"
    ".grp{margin:10px 0 0}.grp-h{color:#c8d0dc;font-size:13px;font-weight:600;margin:0 0 4px}"
    ".unch{color:#8a94a6;font-size:13px;margin:8px 0 0;padding:3px 10px;border-left:3px solid #2d3340}"
    ".fv{margin:10px 0 0}.fv-h{color:#d7ba7d;font-size:13px;font-weight:600;margin:0 0 4px}"
    "table.fvt th{width:11em;text-align:left;white-space:nowrap;vertical-align:top}table.fvt td{text-align:left}"
    "ul{padding-left:20px}li{margin:6px 0}code{color:#ce9178}"
    "table{border-collapse:collapse;margin:10px 0}td,th{border:1px solid #2c313a;padding:4px 8px;vertical-align:top}"
    "th{background:#1b2028;color:#c8d0dc}td.num{text-align:right}"
    "pre.prompt,pre.pitem{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:12px;color:#c8c8c8}"
    + CSS
)

# 分类计数（与 increment 叙述一致；applied.json 的 cat 多为 T40-11／T40-12）
APP_CATS = {"二次翻译腔": 0, "不顺": 1, "翻译腔": 0, "标点": 0, "其他": 56}  # 不顺=S6-23r；其他=T40-11/T40-12 净条目（58−改回S6-29−被取代S6-20 后再加 S6-58，见下文说明）
# 更清楚：表格用「对基线的对照段」计数在正文里写；分类按 increment：
# 应用遍二次翻译腔 0，不顺 1，其余为 T40-11／T40-12。这里「其他」用 对照段数在生成后填。
N1_CATS = {"二次翻译腔": 0, "不顺": 0, "翻译腔": 0, "标点": 0, "其他": 1}  # 措辞 1
N2_CATS = {k: 0 for k in CAT_COLS}

def cat_row(label, n, cats):
    return f'<tr><td>{esc(label)}</td><td class="num">{n}</td>' + "".join(f'<td class="num">{cats[x]}</td>' for x in CAT_COLS) + "</tr>"

summary_head = f"""<h1>m-review-reader-S6-t48u：并列名相巴利加注对称（T40-11）与脚注／正文对齐（T40-12）</h1>
<section>
<p>分支 <code>m-review-reader-S6-t48u</code>。本步书稿起点 <code>{START}</code>（t48u 交付终点）→ 应用遍终点 <code>{APP}</code>（含首遍 <code>c661765</code>、补充遍 <code>be905b1</code>、随后修正 <code>6ed0799</code>、P-026 建议 D <code>0bebde8</code>）→ N1 <code>{N1}</code>（1 处）→ N2 <code>{N2}</code>（0 处）。N 校结束（N=2）。开放待决为空。B12 未在本包内开始。不改图片或 SVG，不 push。</p>
<p>版式按 t45u：同一个段落块里，第一组是应用遍的左右对照（左 before＝起点 <code>{START}</code>，右 after＝应用遍全部落定后、N1 之前的文本 <code>{APP}</code>），两侧都用颜色标出相对于另一侧的改动，参照 m-review-reader-B10-t25u-review。其后每一次 N 校：若未改该段，只标「Nx 校未改」，不列内容；若改了，就在上一组下方再列一组左右对照。每个改动段落的左右对照下方附该段四视角说明（TH／Pali、EN、reader 与全书规范、CN 母语读者）。有改动的段落默认展开，未改动的段落默认折叠，用户 prompt 默认折叠。按 <code>nav.md</code> 目录顺序列出全部 43 个顶层书稿。不重做已交付的 t48u／S3／S4／S5 审阅。</p>
</section>"""

sec2 = """<section><h2>二、本轮新增或修改的规范</h2>
<ul>
<li><b>T40-11、T40-12 落实到全书书稿</b>（条文本身已在 S1 写入 <code>revision-guide.md</code> 1.7，本步按 t46u 核查全书，不是只核查 B00 以来改过的内容）。T40-11：并列名相巴利加注对称，要么全组加注，要么全组不加。补充遍明确：正式并列组内对称优先于 1.2「同章后文不复注」（与 happiness L2406 同一标准）。例外：正在辨析的核心词、罕见单字术语、音译词本身。T40-12：改正文时附近脚注一并审视，译名、说法与正文对齐；脚注计数与注码仍冻结。</li>
<li><b>P-026 已决（建议 D）</b>：用户选定正文三处和脚注 59 都改成贴近泰文的「带偏」，不采用当时的推荐 B。happiness.md「所攫取」是另一个词，不改。</li>
<li><b>t51u</b>（<code>reader-workflow.md</code> 第二节）：用户原话『继续 只有有新待决才停』。N 校某一遍有新行文时，不再停下来等用户，继续下一次直到为 0 或满 4 次。只有出现新的开放待决才停。</li>
<li><b>t52u</b>（同节）：用户原话『S6 完成后直接继续B 批次 有新待决且开放才停，否则一直继续直至 Bxx 全部完成』。S6 完整包完成后直接进 B12，按 B12→B21 连续做；停点只有新的且仍开放的待决。本审阅包只覆盖 S6，不含 B12。</li>
<li>四视角、完整 reader＋全书规范、T40-6 全书全局等，已在 t48u 写入，本步沿用，不另立条文。</li>
<li>改的文件：书稿 18 个顶层 MD（见对照）；<code>reader-kit</code> 中的 <code>PROJECT-PLAN.md</code>、<code>reader-workflow.md</code>、<code>pending-items.md</code>、<code>revision-guide.md</code>（P-026 已决记入 T40-12 举例）、<code>tools/latin-allow.json</code>；本轮档案在 <code>reader-kit/rounds/m-review-reader-S6-t48u/</code>。</li>
</ul></section>"""

sec3 = ("<details><summary>三、用户原始 prompt（默认收起）：t48u、t49u、t50u、t51u、t52u 原话，逐字照录</summary>"
        f'<pre class="prompt">{esc(PROMPT)}</pre></details>')

pend = (KIT / "pending-items.md").read_text(encoding="utf-8")
# 开放栏 + 已决 P-026
open_and_p026 = pend[pend.index("## 开放"):pend.index("## 已决（t48u")]
sec4 = ("<section><h2>四、待决事项</h2><p><b>开放待决为空。</b>P-026 已由用户选定建议 D，并已写入书稿。以下是 <code>pending-items.md</code> 的开放栏与已决（P-026）现文：</p>"
        f'<pre class="pitem">{esc(open_and_p026.strip())}</pre></section>')

sec5 = """<section><h2>五、不改／暂不改的项目及理由</h2>
<ul>
<li><b>P-026 不改回</b>：用户已选建议 D，止观章正文三处（L273、L288、L329）与脚注 59 用「带偏」。N1／N2 均未改回。</li>
<li><b>happiness.md「所攫取」</b>（L2242）不是 viggahita 这一术语，不改。</li>
<li><b>S6-29 改回「清净者」</b>：首遍曾改脚注，补充遍确认与偈颂、泰文 วิสุทธชน、EN purified one 相符，已改回基线，对起点无净改动。</li>
<li><b>经文引文「善人（sappurisa）」</b>（awakened L1545）与附录三、脚注 203 对齐后，不改链接里的经名，不改附录三。</li>
<li><b>看过不改的 T40-11 候选</b>（见 <code>reviewed-nochange.json</code> 与 <code>increment.md</code> 第 4 节）：例如 six-sense-spheres L271 保留「触（phoṭṭhabba）」以别于「触（phassa）」；wise-reflection L637 保留罕见单字「食（āhāra）」；不补「专注注意」缺的巴利，等等。</li>
<li><b>1.2 后文重复括注</b>（如 calm-and-insight 后文 nevasaññānāsaññāyatana）：不在组内对称范围，本步不回溯全书 1.2。</li>
<li><b>正文 L1326 差摩迦经文引文</b>：N2 作为脚注 167 的锚点审过，读来顺，不改。</li>
<li><b>没有做</b>：N3、N4；没有改图片、SVG；没有 push。B12 不在本包内。</li>
</ul></section>"""

order = book_order()
toc = ["<section><h2>六、全书逐段对照（按 nav.md 目录顺序）</h2>",
       "<p>有改动的段落默认展开：第一组为应用遍的左右对照（左＝起点，右＝<code>0bebde8</code>），其下是该段四视角说明；其后是 N1、N2，未改只标「Nx 校未改」。未改动的段落默认折叠，点开可见终稿全文。</p><ul>"]
chapters = []
tot_chg = tot_same = 0
n1_chg_paras = 0
found = set()
plain_modes = []

for fn in order:
    T = [git_show(rev, f"_buddhadhamma/{fn}") for _, rev in REVS]
    assert len({len(t) for t in T}) == 1, fn
    assert T[2] == T[3], fn  # N2 0 book changes vs N1
    title = chapter_title(T[3], fn)
    blocks = []; n_chg = n_same = 0
    for a, b in para_spans(T[3]):
        P = ["\n".join(t[a:b+1]) for t in T]
        cap = f"{fn} {cap_lines(a, b)}"
        if P[0] == P[1] == P[2] == P[3]:
            blocks.append(f'<details class="same"><summary>{esc(cap)}（未改）</summary><div class="text dim">{esc(P[3])}</div></details>\n')
            n_same += 1
            continue
        n_chg += 1
        es = recs_in_span(APPLIED, fn, a, b, skip=SKIP_REQUIRED)
        # S6-20 may still be listed; drop if S6-58 present (already in recs_in_span)
        assert es, (fn, a + 1, "no applied id for changed para")
        for e in es:
            found.add(e["id"])
        ns1 = recs_in_span(N1REC, fn, a, b)
        ns2 = recs_in_span(N2REC, fn, a, b)
        meta = "；".join(f"{e['cat']}（{e['id']}）" for e in es)
        g_html, mode = pair(f"改前（{START}，本步起点原文）", f"改后（{APP}，应用遍全部落定、N1 之前）", P[0], P[1])
        if mode == "plain-full-block-large":
            plain_modes.append(f"{fn} L{a+1}")
        g = f'<div class="grp"><div class="grp-h">应用遍（{START} → {APP}）：{esc(meta)}</div>{g_html}</div>'
        fv = "".join(four_view(e, f"四视角说明（应用遍 {e['id']}）") for e in es)

        # N1
        if P[1] != P[2]:
            n1_chg_paras += 1
            n1_html, mode1 = pair(f"改前（{APP}，应用遍改完）", f"改后（{N1}，N1）", P[1], P[2])
            ch1 = [e for e in ns1 if e.get("changed")]
            meta1 = "；".join(f"{e['cat']}（{e['id']}）" for e in ch1) or "措辞"
            n1b = (f'<div class="grp"><div class="grp-h">N1 校（{APP} → {N1}）：{esc(meta1)}</div>{n1_html}</div>'
                   + "".join(four_view(e, f"四视角说明（N1 {e['id']}，是否改：是）") for e in ch1))
        else:
            n1fv = "".join(four_view(e, f"N1 复核四视角结论（{e['id']}，是否改：否）") for e in ns1)
            n1b = f'<div class="unch">N1 校未改</div>'
            if n1fv:
                n1b += f'<details class="nxfv"><summary>N1 校四视角结论（未改，点开）</summary>{n1fv}</details>'

        # N2 always 未改
        n2fv = "".join(four_view(e, f"N2 复核四视角结论（{e['id']}，是否改：否）") for e in ns2)
        n2b = f'<div class="unch">N2 校未改</div>'
        if n2fv:
            n2b += f'<details class="nxfv"><summary>N2 校四视角结论（未改，点开）</summary>{n2fv}</details>'

        blocks.append(f'<article class="chg" id="{esc(fn)}-L{a+1}"><h3>{esc(cap)}</h3>{g}{fv}{n1b}{n2b}</article>\n')
    tot_chg += n_chg; tot_same += n_same
    toc.append(f'<li><a href="#ch-{esc(fn)}">{esc(fn)}</a> · {esc(title)}（改动段落 {n_chg}，未改段落 {n_same}）</li>')
    chapters.append(f'<section id="ch-{esc(fn)}"><h2>{esc(fn)} · {esc(title)}</h2><p class="meta">改动段落 {n_chg}，未改段落 {n_same}</p>' + "".join(blocks) + "</section>\n")

required = {e["id"] for e in APPLIED} - SKIP_REQUIRED
# S6-20 is in required but we dropped it from display when S6-58 present; still should be "found" if we added it before drop
# recs_in_span drops S6-20 before adding to found if we only add from es after drop.
# So S6-20 may not be in found. That's OK.
required -= SUPERSEDED
missing = required - found
extra = found - {e["id"] for e in APPLIED}
assert not missing, missing
assert not extra, extra
assert n1_chg_paras == 1, n1_chg_paras

# 应用遍「其他」：对照段中的 T40-11／T40-12（不含不顺那一段的分类拆分说明）
# 表格采用：应用遍合计=改动段落数？不，合计用「书稿改动条目」叙述。
# 这里合计行写改动段落 tot_chg，分类按 increment。
APP_N_DISPLAY = tot_chg  # 改动段落；分类行另有说明
# 为避免「合计」和分类加总不一致，分类栏按 increment 文字，合计用改动段落，并在表下说明。
# 更好：合计 57 净条目不好精确。用改动段落作合计，分类：二次翻译腔 0、不顺 1、其他=tot_chg-1（该不顺段也是 T40-12，但 increment 计了不顺 1）。
# 分类加总应等于合计。若合计=tot_chg，则 其他=tot_chg-1。
APP_CATS = {"二次翻译腔": 0, "不顺": 1, "翻译腔": 0, "标点": 0, "其他": tot_chg - 1}

sec1 = f"""<section><h2>一、分类计数</h2>
<table><tr><th>遍次</th><th>合计</th>{''.join(f'<th>{x}</th>' for x in CAT_COLS)}</tr>
{cat_row(f'应用遍（{APP}，对起点的改动段落）', tot_chg, APP_CATS)}
{cat_row(f'N1（{N1}）', 1, N1_CATS)}
{cat_row(f'N2（{N2}）', 0, N2_CATS)}
</table>
<p>应用遍（含补充遍、随后修正、P-026 建议 D）对起点 <code>{START}</code> 共 <b>{tot_chg}</b> 个改动段落。分类以读者可见的段落为单位：二次翻译腔 0，不顺 1（S6-23 脚注 74 删去重复的「本注出自英文译者」），翻译腔 0，标点 0，其余 {tot_chg-1} 段为 T40-11（并列名相巴利加注对称）或 T40-12（脚注与正文对齐）。applied.json 登记 58 条（T40-11 16、T40-12 42）；其中 S6-29 补充遍已改回，对起点无净差异；S6-20 后为 P-026／S6-58 取代。N1：措辞 1（脚注 167 缅甸版转述不再套用中文正文前半「与这五取蕴相关的」）；二次翻译腔 0，不顺 0。N2：0 处（二次翻译腔 0，不顺 0）。</p>
</section>"""

toc.append(f"</ul><p>合计：改动段落 {tot_chg}，未改段落 {tot_same}。应用遍改了 {tot_chg} 段，N1 改了 {n1_chg_paras} 段，N2 改了 0 段。</p></section>")

warn = ""
if plain_modes:
    warn = "<section><h2>计数核对警告</h2><p>下列段落因过长未做字符级着色，仍是完整左右对照：" + esc("、".join(plain_modes)) + "</p></section>"

doc = ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
       f"<title>m-review-reader-S6-t48u 应用遍与 N 校对照</title><style>{style}</style></head><body>"
       + summary_head + warn + sec1 + sec2 + sec3 + sec4 + sec5 + "\n".join(toc) + "".join(chapters) + "</body></html>\n")
out = Path(sys.argv[1]); out.write_text(doc, encoding="utf-8")
print("ok", out, out.stat().st_size, "changed", tot_chg, "same", tot_same, "n1_paras", n1_chg_paras, "plain", plain_modes)
