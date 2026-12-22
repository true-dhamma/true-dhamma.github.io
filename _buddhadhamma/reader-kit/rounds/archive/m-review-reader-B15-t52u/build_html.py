#!/usr/bin/env python3
"""B15 暗色完整语境审阅 HTML（t45u 左右对照；t48u 四视角；N 校未改只标明）。
第一组：起点 3d510a7 → 应用遍 1d544bd。
其后 N1（20b8ca5）：改了则另列一组；未改只标「N1 校未改」。
N2（680f286）书稿与 N1 相同，一律标「N2 校未改」。
收束修正（3be74b9）：点名 9 处；锁定校对（8032d30）0 处，标「锁定校对未改」。
已有应用遍、N 校对照保留不重做。不重做已交付的 B14 审阅。
用法: build_html.py <输出 html>
"""
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path
from html import escape as esc

KIT = Path("/workspace/true-dhamma/_buddhadhamma/reader-kit")
sys.path.insert(0, str(KIT / "tools"))
from render_review_diff import CSS, render_pair, strip_generated

REPO = "/workspace/true-dhamma"
ROUND = KIT / "rounds/m-review-reader-B15-t52u"
START, APP, N1, N2 = "3d510a7", "1d544bd", "20b8ca5", "680f286"
WRAP, WRAP_N = "3be74b9", "8032d30"
FILES = [
    "faith-and-confidence.md",
    "path-factors-of-wisdom.md",
]
CAT_COLS = ["二次翻译腔", "不顺", "体例", "用词", "其他"]
EXPECTED_LINES = {
    "faith-and-confidence.md": 733,
    "path-factors-of-wisdom.md": 565,
}

def git_show(rev, path):
    return subprocess.run(
        ["git", "-C", REPO, "show", f"{rev}:{path}"],
        capture_output=True, text=True, check=True,
    ).stdout.splitlines()

def para_spans(lines):
    if lines and lines[-1] == "":
        body = lines[:-1]
    else:
        body = lines
    i, e = 0, len(body)
    while i < e:
        a = i
        while i < e and body[i].strip():
            i += 1
        while i < e and not body[i].strip():
            i += 1
        yield a, i - 1

def cap_lines(a, b):
    return f"第 {a+1} 行" if a == b else f"第 {a+1}–{b+1} 行"

def load_json(n):
    return json.loads((ROUND / n).read_text(encoding="utf-8"))

APPLIED = load_json("applied.json")
N1REC = load_json("applied-n1.json")
N2REC = load_json("applied-n2.json")
WRAPREC = load_json("applied-wrap.json")
WRAPNREC = load_json("applied-wrap-n1.json")

def recs_in_span(recs, fn, a, b, changed_only=None):
    out = []
    for e in recs:
        if e.get("file") and e["file"] != fn:
            continue
        ln = int(str(e["line"]).lstrip("L"))
        if a + 1 <= ln <= b + 1:
            if changed_only is None or bool(e.get("changed", True)) == changed_only:
                out.append(e)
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
    rows = [
        ("TH／Pali", e.get("th_pali") or ""),
        ("EN", e.get("en") or ""),
        ("reader 规范与全书规范", e.get("norms") or ""),
        ("CN 母语读者视角（最高原则）", e.get("cn_reader") or ""),
    ]
    return (
        f'<div class="fv"><div class="fv-h">{esc(title)}</div><table class="fvt">'
        + "".join(f'<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>' for k, v in rows)
        + "</table></div>"
    )

def join_para(lines, a, b):
    return "\n".join(lines[a:b+1])

PROMPT = (ROUND / "user-prompt.md").read_text(encoding="utf-8")
style = (
    "body{background:#0f1115;color:#e6e6e6;font:15px/1.75 \"Noto Sans CJK SC\",\"PingFang SC\",sans-serif;margin:0 auto;max-width:1400px;padding:24px}"
    "h1,h2,h3{color:#9cdcfe}h1{font-size:22px}h2{font-size:18px}h3{font-size:15px;margin:0 0 8px}"
    "article,section{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:12px 16px;background:#161a22}"
    "details{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:8px 16px;background:#161a22}"
    "summary{cursor:pointer;color:#9cdcfe;font-weight:600}"
    "details.same{background:#12151c;border-color:#252a33;margin:8px 0;padding:6px 16px}"
    "details.same summary{color:#8a94a6;font-weight:400}"
    "details.prompt{margin:18px 0}"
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
    "pre.prompt{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:12px;color:#c8c8c8}"
    + CSS
)

def cat_count(recs, changed_only=True):
    d = {k: 0 for k in CAT_COLS}
    n = 0
    for e in recs:
        if changed_only and e.get("changed") is False:
            continue
        n += 1
        c = e.get("cat") or "其他"
        d[c if c in d else "其他"] += 1
    return n, d

def cat_row(label, n, cats):
    return f'<tr><td>{esc(label)}</td><td class="num">{n}</td>' + "".join(f'<td class="num">{cats[x]}</td>' for x in CAT_COLS) + "</tr>"

APP_N, APP_CATS = cat_count(APPLIED, True)
N1_N, N1_CATS = cat_count(N1REC, True)
N2_N, N2_CATS = 0, {k: 0 for k in CAT_COLS}
WRAP_N_COUNT, WRAP_CATS = cat_count(WRAPREC, True)

tot_chg = tot_same = n1_chg_paras = wrap_chg_paras = 0
plain_modes = []
blocks = []

for FILE in FILES:
    PATH = f"_buddhadhamma/{FILE}"
    lines_s = git_show(START, PATH)
    lines_a = git_show(APP, PATH)
    lines_n1 = git_show(N1, PATH)
    lines_n2 = git_show(N2, PATH)
    lines_w = git_show(WRAP, PATH)
    lines_wn = git_show(WRAP_N, PATH)
    assert lines_n1 == lines_n2
    assert lines_w == lines_wn
    nexp = EXPECTED_LINES[FILE]
    assert len(lines_s) == len(lines_a) == len(lines_n1) == len(lines_w) == nexp, (FILE, len(lines_s), len(lines_a), len(lines_n1), len(lines_w))
    print("line count", FILE, len(lines_s))
    blocks.append(f"<section><h2>{esc(FILE)}</h2></section>")
    cs, ca, cn1, cw = lines_s, lines_a, lines_n1, lines_w
    for a, b in para_spans(cs):
        before = join_para(cs, a, b)
        after_app = join_para(ca, a, b)
        after_n1 = join_para(cn1, a, b)
        after_wrap = join_para(cw, a, b)
        cap = cap_lines(a, b)
        if before == after_app == after_n1 == after_wrap:
            tot_same += 1
            blocks.append(
                f'<details class="same"><summary>未改　{esc(FILE)}　{cap}</summary>'
                f'<div class="text dim">{esc(before)}</div></details>'
            )
            continue
        tot_chg += 1
        body = f'<article id="{esc(FILE)}-p-{a+1}"><h3>'
        app_recs = recs_in_span(APPLIED, FILE, a, b)
        wrap_recs_h = recs_in_span(WRAPREC, FILE, a, b)
        if before != after_app:
            html_pair, mode = pair(f"起点 {START}", f"应用遍 {APP}", before, after_app)
            if mode == "plain-full-block-large":
                plain_modes.append(f"{FILE} {cap}")
            ids = "、".join(e["id"] for e in app_recs) or "（段落有差异）"
            cats = "、".join(sorted({e.get("cat") or "?" for e in app_recs}))
            fv = "".join(four_view(e, f"{e['id']}　{e.get('cat') or ''}") for e in app_recs)
            body += f'{esc(FILE)}　{cap}　{esc(ids)}　{esc(cats)}</h3>'
            body += f'<div class="grp"><div class="grp-h">应用遍</div>{html_pair}{fv}</div>'
            if after_app != after_n1:
                n1_chg_paras += 1
                n1_recs = recs_in_span(N1REC, FILE, a, b, changed_only=True)
                p2, mode2 = pair(f"N1 前（应用遍 {APP}）", f"N1 {N1}", after_app, after_n1)
                if mode2 == "plain-full-block-large":
                    plain_modes.append(f"{FILE} {cap} N1")
                fv1 = "".join(four_view(e, f"{e['id']}　{e.get('cat') or ''}") for e in n1_recs)
                body += f'<div class="grp"><div class="grp-h">N1</div>{p2}{fv1}</div>'
                body += '<p class="unch">N2 校未改</p>'
            else:
                body += '<p class="unch">N1 校未改</p><p class="unch">N2 校未改</p>'
        else:
            heading_recs = wrap_recs_h
            ids = "、".join(e["id"] for e in heading_recs) or "（段落有差异）"
            cats = "、".join(sorted({e.get("cat") or "?" for e in heading_recs}))
            body += f'{esc(FILE)}　{cap}　{esc(ids)}　{esc(cats)}</h3>'
            body += '<p class="unch">应用遍未改</p><p class="unch">N1 校未改</p><p class="unch">N2 校未改</p>'
        if after_n1 != after_wrap:
            wrap_chg_paras += 1
            wrap_recs = recs_in_span(WRAPREC, FILE, a, b)
            p3, mode3 = pair(f"收束修正前（交付 {N2}／1b64482）", f"收束修正 {WRAP}", after_n1, after_wrap)
            if mode3 == "plain-full-block-large":
                plain_modes.append(f"{FILE} {cap} 收束修正")
            fv3 = "".join(four_view(e, f"{e['id']}　{e.get('cat') or ''}") for e in wrap_recs)
            body += f'<div class="grp"><div class="grp-h">收束修正</div>{p3}{fv3}</div>'
            body += '<p class="unch">锁定校对未改</p>'
        elif before != after_n1:
            body += '<p class="unch">收束修正未改</p><p class="unch">锁定校对未改</p>'
        body += "</article>"
        blocks.append(body)

assert APP_N == 22, APP_N
assert N1_N == 6, N1_N
assert n1_chg_paras == 6, n1_chg_paras
assert WRAP_N_COUNT == 9, WRAP_N_COUNT
assert wrap_chg_paras == 9, wrap_chg_paras

summary = f"""<h1>m-review-reader-B15-t52u：第十四章《信心》与第十六章《道支：智慧》（全文；应用遍、N 校与收束修正）</h1>
<section>
<p>分支 <code>m-review-reader-B15-t52u</code>。起点 <code>{START}</code>（B14 第三次收束修正、锁定校对与重打包的尖；父级已接受）。应用遍 <code>{APP}</code>。N1 <code>{N1}</code>。N2 <code>{N2}</code>（书稿与 N1 相同）。收束修正 <code>{WRAP}</code>（9 处）。锁定校对 <code>{WRAP_N}</code>（0 处）。范围：<code>faith-and-confidence.md</code>、<code>path-factors-of-wisdom.md</code>。未改 B14 已定的 <code>introduction-to-the-middle-way.md</code>、<code>virtuous-friendship.md</code>，未改 <code>happiness.md</code>。开放待决为空。这些收束修正不是新待决。收束修正与锁定校对已完成，完整包待父级复核。不要重做已交付的 B14 审阅。未开 B16。</p>
<p>版式按 t45u：左 before、右 after，两侧着色。第一组是起点对应用遍。已有应用遍、N 校对照保留不重做。N 校未改只标「Nx 校未改」；改了再列一组。收束修正在上一组下方另列一组。仅该遍改动的段落标明先前各遍未改，再列该遍对照。收束未改的既有改动段只标「收束修正未改」。锁定校对未改只标「锁定校对未改」。改动段下附四视角（t48u）。未改段落与复核说明默认折叠。</p>
<table>
<tr><th>遍次</th><th>处／段</th>{''.join(f'<th>{esc(c)}</th>' for c in CAT_COLS)}</tr>
{cat_row(f'应用遍（{APP}）', APP_N, APP_CATS)}
{cat_row(f'N1（{N1}）', N1_N, N1_CATS)}
{cat_row(f'N2（{N2}）', N2_N, N2_CATS)}
{cat_row(f'收束修正（{WRAP}）', WRAP_N_COUNT, WRAP_CATS)}
{cat_row(f'锁定校对（{WRAP_N}）', 0, {k: 0 for k in CAT_COLS})}
</table>
<p>应用遍 22 处（22 行）：二次翻译腔 3，不顺 7，体例 10，用词 2。N1：6 处（6 段），二次翻译腔 1，不顺 5。N2：0 处。收束修正：9 处（9 段），二次翻译腔 3，不顺 6。锁定校对：0 处。分号应用遍后为 7291，收束与锁定校对 delta 0。方引号 0。冻结结构无违规。</p>
</section>
<details class="prompt"><summary>复核说明（默认折叠）</summary><pre class="prompt">{esc(PROMPT)}</pre></details>
<section>
<h2>目录</h2>
<p>合计：改动段落 {tot_chg}，未改段落 {tot_same}。应用遍与 N 校的对照仍按原交付；N1 改了 {n1_chg_paras} 段，N2 改了 0 段，收束修正改了 {wrap_chg_paras} 段，锁定校对改了 0 段。</p>
</section>
"""

warn = ""
if plain_modes:
    warn = "<section><h2>计数核对警告</h2><p>下列段落因过长未做字符级着色，仍是完整左右对照：" + esc("、".join(plain_modes)) + "</p></section>"

doc = (
    '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
    f'<title>m-review-reader-B15-t52u 应用遍与 N 校对照</title><style>{style}</style></head><body>'
    + summary + warn + "\n".join(blocks) + "</body></html>\n"
)
out = Path(sys.argv[1])
out.write_text(doc, encoding="utf-8")
print("ok", out, out.stat().st_size, "changed", tot_chg, "same", tot_same, "n1_paras", n1_chg_paras, "wrap_paras", wrap_chg_paras, "plain", plain_modes)
