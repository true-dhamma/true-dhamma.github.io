#!/usr/bin/env python3
"""S3 t43u 暗色完整语境审阅 HTML（t44u：同一段落按遍纵向列出全文）。"""
from __future__ import annotations
import collections, html, json, os, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, "/workspace/true-dhamma/_buddhadhamma/reader-kit/tools")
from render_review_diff import CSS, strip_generated
from difflib import SequenceMatcher
from html import escape as esc

REPO = "/workspace/true-dhamma"
ROUND = Path("/workspace/true-dhamma/_buddhadhamma/reader-kit/rounds/m-review-reader-S3-t43u")
START = "138b252"   # S2 终点，本步书稿起点
APP   = "e45de61"   # 应用遍
N1    = "07b49f7"   # N1
N2    = "245c5c6"   # N2（0 处，书稿同 N1）
PASSES = [
    ("本步起点原文", START),
    ("应用遍改成", APP),
    ("N1 改成", N1),
    ("N2 改成", N2),
]
CAT_ALIAS = {"T40-14分隔符": "T40-14 分隔符"}
CAT_ORDER = ["标点", "T40-14 分隔符", "出处引导词", "句式", "不顺", "二次翻译腔"]
EXPECTED = {
    "应用遍": {"n": 502, "cats": {"标点": 352, "T40-14 分隔符": 63, "出处引导词": 62, "句式": 21, "不顺": 4, "二次翻译腔": 0}},
    "N1": {"n": 16, "cats": {"标点": 11, "句式": 2, "出处引导词": 2, "不顺": 1, "二次翻译腔": 0}},
    "N2": {"n": 0, "cats": {"标点": 0, "T40-14 分隔符": 0, "出处引导词": 0, "句式": 0, "不顺": 0, "二次翻译腔": 0}},
}

def git_show(rev, path):
    return subprocess.run(
        ["git", "-C", REPO, "show", f"{rev}:{path}"],
        capture_output=True, text=True, check=True,
    ).stdout.splitlines()

def git_ls_md():
    out = subprocess.check_output(
        ["git", "-C", REPO, "ls-tree", "--name-only", f"{N2}:_buddhadhamma"],
        text=True,
    )
    return sorted(Path(x).name for x in out.splitlines() if x.endswith(".md"))

def book_order():
    nav = "\n".join(git_show(N2, "_buddhadhamma/nav.md"))
    names = [Path(m).name for m in re.findall(r"\]\(([^)]+\.md)\)", nav)]
    all_md = git_ls_md()
    order = []
    if "nav.md" in all_md:
        order.append("nav.md")
    for n in names:
        if n in all_md and n not in order:
            order.append(n)
    for n in all_md:
        if n not in order:
            order.append(n)
    assert len(order) == 43, (len(order), order)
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

def render_unified(before, after, max_chars=14000):
    if before == after:
        return esc(after)
    if len(before) + len(after) > max_chars:
        return esc(after)
    parts = []
    for op, i, j, k, l in SequenceMatcher(None, before, after, autojunk=False).get_opcodes():
        a, b = esc(before[i:j]), esc(after[k:l])
        if op == "equal":
            parts.append(b)
        elif op == "delete":
            if a:
                parts.append(f'<span class="diff-del">{a}</span>')
        elif op == "insert":
            if b:
                parts.append(f'<span class="diff-ins">{b}</span>')
        else:
            if a:
                parts.append(f'<span class="diff-del">{a}</span>')
            if b:
                parts.append(f'<span class="diff-ins">{b}</span>')
    html = "".join(parts)
    stripped = re.sub(r'<span class="diff-del">.*?</span>', "", html, flags=re.S)
    assert strip_generated(stripped) == after
    return html

def load_json(name):
    p = ROUND / name
    return json.loads(p.read_text(encoding="utf-8"))

def norm_cat(c):
    return CAT_ALIAS.get(c, c)

def count_rec(L):
    c = collections.Counter(norm_cat(e["cat"]) for e in L)
    return c, len(L)

def counts_phrase(label, L, expected):
    c, n = count_rec(L)
    exp = expected[label]
    mismatch = []
    if n != exp["n"]:
        mismatch.append(f"总处数 json={n}，父级={exp['n']}")
    for k, v in exp["cats"].items():
        if c[k] != v:
            mismatch.append(f"{k} json={c[k]}，父级={v}")
    parts = []
    seen = set()
    for k in CAT_ORDER:
        if k in c or k in exp["cats"] or k in ("不顺", "二次翻译腔"):
            parts.append(f"{k} {c[k]}")
            seen.add(k)
    for k, v in c.most_common():
        if k not in seen:
            parts.append(f"{k} {v}")
    phrase = f"{n} 处（" + "、".join(parts) + "）"
    return phrase, mismatch, c, n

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

def index_recs(L):
    by = collections.defaultdict(list)
    for e in L:
        for ln in e.get("lines") or [e.get("line")]:
            if ln:
                by[e["file"], int(ln)].append(e)
    return by

A0 = load_json("applied.json")
A1 = load_json("applied-n1.json")
A2 = load_json("applied-n2.json")
ph0, mis0, c0, n0 = counts_phrase("应用遍", A0, EXPECTED)
ph1, mis1, c1, n1 = counts_phrase("N1", A1, EXPECTED)
ph2, mis2, c2, n2 = counts_phrase("N2", A2, EXPECTED)
mismatches = mis0 + mis1 + mis2
idx0, idx1, idx2 = index_recs(A0), index_recs(A1), index_recs(A2)

def recs_in_span(idx, fn, a, b):
    out = []
    for ln in range(a + 1, b + 2):
        out.extend(idx.get((fn, ln), []))
    # unique by id
    seen, uniq = set(), []
    for e in out:
        i = e.get("id", id(e))
        if i not in seen:
            seen.add(i)
            uniq.append(e)
    return uniq

def meta_line(fn, a, b, changed_at):
    bits = []
    for lab, idx in (("应用遍", idx0), ("N1", idx1), ("N2", idx2)):
        es = recs_in_span(idx, fn, a, b)
        if es:
            cats = "、".join(dict.fromkeys(norm_cat(e["cat"]) for e in es))
            ids = "、".join(e.get("id", "?") for e in es)
            bits.append(f"{lab}：{cats}（{ids}）")
        elif lab in changed_at:
            bits.append(f"{lab}：本段有改动（见对照）")
        else:
            bits.append(f"{lab}：本遍未改")
    return "；".join(bits)

PROMPT = (ROUND / "user-prompt.md").read_text(encoding="utf-8")
T44U = "另外后面发 review 的时候把同一个段落中，应用遍改成什么，N 校依次改成什么都写在一起，方便我在同一个地方看到你多次修改的过程"

style = (
    "body{background:#0f1115;color:#e6e6e6;font:15px/1.75 \"Noto Sans CJK SC\",\"PingFang SC\",sans-serif;"
    "margin:0 auto;max-width:1100px;padding:24px}"
    "h1,h2,h3{color:#9cdcfe}h1{font-size:22px}h2{font-size:18px}h3{font-size:15px;margin:0 0 8px}"
    "article,section{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:12px 16px;background:#161a22}"
    "details{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:8px 16px;background:#161a22}"
    "summary{cursor:pointer;color:#9cdcfe;font-weight:600}"
    "details.same{background:#12151c;border-color:#252a33;margin:8px 0;padding:6px 16px}"
    "details.same summary{color:#8a94a6;font-weight:400}"
    ".text{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:10px}"
    ".dim{color:#b0b4bc}.lab{color:#8aa;font-size:12px;margin-bottom:4px}"
    ".lab.unchanged{color:#8a94a6}"
    ".meta{color:#9aa3b2;font-size:13px;margin:0 0 8px}"
    ".passes{display:flex;flex-direction:column;gap:10px}"
    ".pass{margin:0}"
    "ul{padding-left:20px}li{margin:6px 0}code{color:#ce9178}"
    "table{border-collapse:collapse;margin:10px 0}td,th{border:1px solid #2c313a;padding:4px 8px;vertical-align:top}"
    "th{background:#1b2028;color:#c8d0dc}td.num{text-align:right}"
    "pre.prompt{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:12px;color:#c8c8c8}"
    + CSS
)

warn = ""
if mismatches:
    warn = (
        "<section><h2>计数核对警告</h2><p>json 与父级核对的数字不一致（未改书稿去凑数）：</p><ul>"
        + "".join(f"<li>{esc(x)}</li>" for x in mismatches)
        + "</ul></section>"
    )

summary = f"""<h1>m-review-reader-S3-t43u 标点与句式回看对照</h1>
<section>
<p>分支 <code>m-review-reader-S3-t43u</code>。本步书稿起点 <code>{START}</code>（S2 终点；<code>929ebde</code> 只登记 t43u 已决，书稿未改）→ 应用遍 <code>{APP}</code> → N1 <code>{N1}</code> → t44u 审阅格式登记 <code>1b7f328</code>（只改 kit）→ N2 <code>{N2}</code>（0 处，书稿相对 N1 无差异）。N 校到此结束，不做 N3。只在本地提交，未推送。不开 S4、S5、S6、B12。P-017～P-021 已决，落实在 S4，本步未写入书稿或词表。</p>
<p>范围：全书 43 个顶层书稿的标点与句式回看（按 <code>nav.md</code> 目录顺序全文列出）。审阅 HTML 按 t44u：有改动的段落在同一个块里纵向列出四遍全文；某一遍未改该段，仍列出并标明「本遍未改」。N2 全书 0 处，故每个改动段落的 N2 均标「本遍未改」，文本与 N1 相同。未改段落默认折叠，点开可见一份终稿全文。</p>
<p><b>应用遍</b>：{esc(ph0)}。22 个顶层书稿。</p>
<p><b>N1</b>：{esc(ph1)}。</p>
<p><b>N2</b>：{esc(ph2)}。N 校结束（N=2）。</p>
<p>开放栏：无开放待决。</p>
</section>"""

sec1 = f"""<section><h2>一、分类计数</h2>
<p>下列数字与父级核对一致，并已与 <code>applied.json</code>、<code>applied-n1.json</code>、<code>applied-n2.json</code> 再核。</p>
<table>
<tr><th>遍次</th><th>合计</th><th>标点</th><th>T40-14 分隔符</th><th>出处引导词</th><th>句式</th><th>不顺</th><th>二次翻译腔</th></tr>
<tr><td>应用遍（{APP}）</td><td class="num">502</td><td class="num">352</td><td class="num">63</td><td class="num">62</td><td class="num">21</td><td class="num">4</td><td class="num">0</td></tr>
<tr><td>N1（{N1}）</td><td class="num">16</td><td class="num">11</td><td class="num">0</td><td class="num">2</td><td class="num">2</td><td class="num">1</td><td class="num">0</td></tr>
<tr><td>N2（{N2}）</td><td class="num">0</td><td class="num">0</td><td class="num">0</td><td class="num">0</td><td class="num">0</td><td class="num">0</td><td class="num">0</td></tr>
</table>
<p>应用遍 json 分类名「T40-14分隔符」在表中写作「T40-14 分隔符」，计数 63。二次翻译腔三遍均为 0（应用遍与 N1 的 json 中无此类别条目，按 0 计）。</p>
</section>"""

sec2 = """<section><h2>二、否定或部分否定、未直接采用的用户意见</h2>
<p>本步没有否定、部分否定或未直接采用的用户意见。</p>
<p>t43u「全部按推荐」已按当时写出的推荐定案（P-017～P-021）；落实在 S4，本步未写入书稿或词表，这是既定步骤，不是否定该决定。任务 1、任务 4 的标点与句式回看已按规范执行。t44u 审阅格式在本交付 HTML 中落实。</p>
</section>"""

sec3 = """<section><h2>三、本轮新增或修改的规范</h2>
<h3>t44u 审阅格式（交付说明，不是行文规范）</h3>
<p>用户 t44u 原话：『另外后面发 review 的时候把同一个段落中，应用遍改成什么，N 校依次改成什么都写在一起，方便我在同一个地方看到你多次修改的过程』。已写入 <code>reader-workflow.md</code> 第五节和 <code>delivery-policy-current.md</code>（提交 <code>1b7f328</code>）。本 HTML 按此格式：同一段落的四遍全文在同一个块里上下排列，不使用左右两栏 <code>.pair</code>，也不把 N1 单独对照放到远离该段的章节。</p>
<p>S3 没有新的行文体例。本步是按既有 reader 规范（workflow 第〇节、style-guide、revision-guide 1.7 T40-1～T40-14）回看标点与句式。</p>
<p>P-017～P-021 已决，落实在 S4，本步未写入书稿或词表，也没有把它们写成已写入书稿。</p>
</section>"""

sec4 = (
    "<details><summary>四、用户本轮原始 prompt 全文（默认收起）</summary>"
    f'<pre class="prompt">{esc(PROMPT)}\n\n## t44u 原话\n\n{esc(T44U)}\n</pre></details>'
)

sec5 = """<section><h2>五、待决事项</h2>
<p>开放栏：无开放待决（t43u：P-017～P-021 已决）。</p>
<p>已决 P-017～P-021（samāpatti／等至与定、cutūpapāta-ñāṇa、教师与学生、十六观智「寂静道」与「思惟／思维」、自然过程）见 <code>pending-items.md</code> 已决（t43u）栏。落实在 S4，本步未改书稿术语、未改词表。</p>
</section>"""

sec6 = """<section><h2>六、不改／暂不改的项目及理由</h2>
<ul>
<li><b>短译并列之间被应用遍删掉的逗号（约 15 个）</b>：N1 有意不恢复，N2 也不为统一而加回。例如 calm-and-insight L1411（“听闻的”“学习的”）、L1501（“识别”“发展观”），happiness 若干处，law-of-kamma L1987，virtuous-friendship L682（“国王”“陛下”），wise-reflection L363、L365、L2064。这些是短译并列，逗号只相当于顿号。N1 恢复的是成组对举和完整引号句之间的逗号（11 句、34 个逗号），不是这类短译。</li>
<li><b>law-of-kamma L868 双破折号夹注</b>：N2 保留。现文：<code>不会停留在期待个人的世间回报（loka-dhamma）——即物质利益、荣誉、快乐和赞美——的阶段</code>。该段是一处成对夹注，未超 T40-2。T40-6 虽说解释词语优先用括号，但「即物质利益、荣誉、快乐和赞美」超过 10 字，不能再放回括注（T40-1）。改成「……回报（loka-dhamma）的阶段，即……」会再次把「的阶段」接到解释语上；拆成另句则会松掉与后文「因为真正的善行……」的衔接。没有明显更好、又不用破折号的写法。详见 <code>increment-n2.md</code>。</li>
<li><b>wise-reflection L1378</b>：N2 保留 <code>以下是四种问答（pañhā-vyākaraṇa）：</code>。上文 L1376 已有「四种问答之一」；「四种问答」是该术语的中文专名，与上文一致，并不丢掉「回答问题的方式」这层意思。括号里只留巴利，冒号统领下列，符合 T40-1。</li>
<li><b>dependent-origination L475 用户点名保留的破折号</b>：现文仍为 <code>这样的染污——即“漏”——有四种：</code>，本步未改。</li>
<li><b>P-017～P-021、梵文→梵语、十六观智列表</b>：留到 S4。本步未写入书稿或词表，未改十六观智列表结构。</li>
</ul>
</section>"""

# Build chapter blocks
order = book_order()
texts = {rev: {} for _, rev in PASSES}
for fn in order:
    path = f"_buddhadhamma/{fn}"
    for _, rev in PASSES:
        texts[rev][fn] = git_show(rev, path)
    nset = {len(texts[rev][fn]) for _, rev in PASSES}
    assert len(nset) == 1, (fn, {rev: len(texts[rev][fn]) for _, rev in PASSES})
    # N2 == N1 for every line
    assert texts[N1][fn] == texts[N2][fn], fn

total_chg = total_same = 0
toc = ["<section><h2>七、全书逐段对照（按 nav.md 目录顺序）</h2>",
       "<p>有改动的段落默认展开，同一块里按时间顺序纵向列出四遍全文；各遍之间的增删相对上一遍标出（删除红、新增绿）。某一遍未改，仍列出该遍文本，标签标明「本遍未改」。未改段落（四遍相同）默认折叠，点开可见一份终稿全文。没有改动的章也列出，其段落全部折叠。N1 对照不另开远离该段的章节。</p>",
       "<ul>"]
chapters_html = []

for fn in order:
    t0, tA, t1, t2 = texts[START][fn], texts[APP][fn], texts[N1][fn], texts[N2][fn]
    title = chapter_title(t2, fn)
    blocks = []
    n_chg = n_same = 0
    for a, b in para_spans(t2):
        p0 = "\n".join(t0[a:b+1])
        pA = "\n".join(tA[a:b+1])
        p1 = "\n".join(t1[a:b+1])
        p2 = "\n".join(t2[a:b+1])
        cap = f"{fn} {cap_lines(a, b)}"
        if p0 == pA == p1 == p2:
            blocks.append(
                f'<details class="same"><summary>{esc(cap)}（未改）</summary>'
                f'<div class="text dim">{esc(p2)}</div></details>\n'
            )
            n_same += 1
            continue
        versions = [p0, pA, p1, p2]
        changed_at = set()
        if pA != p0:
            changed_at.add("应用遍")
        if p1 != pA:
            changed_at.add("N1")
        if p2 != p1:
            changed_at.add("N2")
        passes = []
        for i, ((lab, rev), text) in enumerate(zip(PASSES, versions)):
            if i == 0:
                label = f"{i+1}. {lab}（{rev}）"
                cls = "lab"
                body = esc(text)
            elif text == versions[i-1]:
                label = f"{i+1}. {lab}（{rev}，本遍未改）"
                cls = "lab unchanged"
                body = esc(text)
            else:
                label = f"{i+1}. {lab}（{rev}）"
                cls = "lab"
                body = render_unified(versions[i-1], text)
            passes.append(
                f'<div class="pass"><div class="{cls}">{esc(label)}</div>'
                f'<div class="text">{body}</div></div>'
            )
        # N2 must be marked 本遍未改 (0 changes). Assert.
        assert p2 == p1
        assert "本遍未改" in passes[-1]
        blocks.append(
            f'<article class="chg" id="{esc(fn)}-L{a+1}">'
            f"<h3>{esc(cap)}</h3>"
            f'<p class="meta">{esc(meta_line(fn, a, b, changed_at))}</p>'
            f'<div class="passes">{"".join(passes)}</div></article>\n'
        )
        n_chg += 1
    total_chg += n_chg
    total_same += n_same
    toc.append(
        f'<li><a href="#ch-{esc(fn)}">{esc(fn)}</a> · {esc(title)}'
        f'（改动段落 {n_chg}，未改段落 {n_same}）</li>'
    )
    chapters_html.append(
        f'<section id="ch-{esc(fn)}"><h2>{esc(fn)} · {esc(title)}</h2>'
        f'<p class="meta">改动段落 {n_chg}，未改段落 {n_same}</p>'
        + "".join(blocks)
        + "</section>\n"
    )

toc.append(f"</ul><p>合计：改动段落 {total_chg}，未改段落 {total_same}。</p></section>")

doc = (
    '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
    f"<title>m-review-reader-S3-t43u 标点与句式回看对照</title><style>{style}</style></head><body>"
    + summary + warn + sec1 + sec2 + sec3 + sec4 + sec5 + sec6
    + "\n".join(toc) + "".join(chapters_html)
    + "</body></html>\n"
)

out = Path(sys.argv[1])
out.write_text(doc, encoding="utf-8")
print("ok", out, "bytes", out.stat().st_size, "changed_paras", total_chg, "same_paras", total_same, "mismatches", mismatches)
