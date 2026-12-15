#!/usr/bin/env python3
"""Build the Reader-D batch review HTML (workflow-d §17.9). Layout only: every verdict and reason comes from
the batch's dispositions.tsv / applied.jsonl / spec-changes.jsonl written by the reviewing agent.

usage (from _buddhadhamma):
  python3 reader-kit/tools/reader_d_review.py --batch D05 --file dependent-origination.md \
      --dir reader-kit/rounds/reader-d/stage-2/d05 --base f38670f --atoms <atoms.json> --out <html>
"""
import argparse, collections, difflib, html, json, re, subprocess
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
BOOK = KIT.parent
REPO = BOOK.parent
EXP = KIT / __import__("os").environ.get("READER_EXPERTS", "sources/reader-d-experts")  # Reader-E：READER_EXPERTS=sources/reader-e-experts
SENT_END = "。！？；\n"
CLS = {"认同并改": "采纳", "认同不改": "采纳", "部分认同并改": "部分", "否决": "否决"}
BLOCK = {"采纳": "已改／认同", "部分": "部分改", "否决": "否决"}
E = html.escape


def git_show(rev, rel):
    return subprocess.run(["git", "-c", f"safe.directory={REPO}", "-C", str(REPO), "show", f"{rev}:{rel}"],
                          capture_output=True, text=True).stdout


def sent_window(line, start, end, extra=1):
    """expand [start,end) to whole sentences plus `extra` sentences on each side"""
    s = start
    for _ in range(extra + 1):
        k = max(line.rfind(c, 0, max(s - 1, 0)) for c in SENT_END)
        s = k + 1 if k >= 0 else 0
        if s == 0:
            break
    e = end
    for _ in range(extra + 1):
        ks = [line.find(c, e) for c in SENT_END]
        ks = [k for k in ks if k >= 0]
        e = min(ks) + 1 if ks else len(line)
        if e >= len(line):
            break
    return max(s, 0), e


def chardiff(a, b):
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    oa, ob = [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            oa.append(E(a[i1:i2])); ob.append(E(b[j1:j2]))
        else:
            if i2 > i1:
                oa.append(f"<del>{E(a[i1:i2])}</del>")
            if j2 > j1:
                ob.append(f"<ins>{E(b[j1:j2])}</ins>")
    return "".join(oa), "".join(ob)


def card_raw(src):
    """src like '专家2/dependent-origination.md:121' -> card markdown block"""
    f, ln = src.rsplit(":", 1)
    L = (EXP / f).read_text(encoding="utf-8").splitlines()
    i = int(ln) - 1
    out = [L[i]]
    for l in L[i + 1:]:
        if l.startswith("#### ") or l.startswith("## ") or l.startswith("### "):
            break
        out.append(l)
    return "\n".join(out).strip()


IDRE = re.compile(r"(sp\d-ch\d{2}-\d{3}(?:#[A-Za-z0-9]+)?)")


def linkify(h):
    """turn every opinion id inside already-escaped HTML text into a jump link (not inside tags)"""
    parts = re.split(r"(<[^>]+>)", h)
    return "".join(p if p.startswith("<") else IDRE.sub(r'<a class="idl" data-id="\1">\1</a>', p) for p in parts)


LISTLINE = re.compile(r"\s*(?:[-*+]|\d+[.、）)])\s")


def md_breaks(text):
    """User 2026-12-15：待决全文挤成一团。kramdown 不认紧贴段落的列表，也会把段内单个换行并掉。
    这里在列表前补空行，段内单个换行改成硬换行（行末两个空格），标题、列表、引用、表格行不动。"""
    out, prev = [], ""
    for l in text.split("\n"):
        if LISTLINE.match(l) and prev.strip() and not LISTLINE.match(prev) and not prev.startswith((" ", "\t")):
            out.append("")
        elif (l.strip() and prev.strip() and not LISTLINE.match(l) and not LISTLINE.match(prev)
              and not l.lstrip().startswith(("#", ">", "|")) and not prev.lstrip().startswith(("#", "|"))
              and not prev.endswith("  ")):
            out[-1] = out[-1] + "  "
        out.append(l)
        prev = l
    return "\n".join(out)


def render_md(texts):
    """render expert card markdown with kramdown (the site's renderer); one ruby process for all cards"""
    rb = ('require "kramdown"; require "json"; '
          'puts JSON.generate(JSON.parse(STDIN.read).map { |s| Kramdown::Document.new(s, auto_ids: false, '
          'hard_wrap: false, syntax_highlighter: nil).to_html })')
    p = subprocess.run(["ruby", "-e", rb], input=json.dumps(texts), capture_output=True, text=True)
    if p.returncode:
        return [f"<pre>{E(s)}</pre>" for s in texts]
    return json.loads(p.stdout)


def main():
    ap = argparse.ArgumentParser()
    for k in ("batch", "file", "dir", "base", "atoms", "out"):
        ap.add_argument("--" + k, required=True)
    a = ap.parse_args()
    d = Path(a.dir)
    atoms = json.loads(Path(a.atoms).read_text(encoding="utf-8"))
    subs = [x for x in atoms if x["层级"] != "卡"]
    haskids = {x["父卡"] for x in subs}
    cards = {x["意见编号"]: x for x in atoms if x["层级"] == "卡"}
    units = [x for x in atoms if x["层级"] != "卡" or x["意见编号"] not in haskids]
    disp = {}
    for l in (d / "dispositions.tsv").read_text(encoding="utf-8").split("\n")[1:]:
        if l.strip():
            f = (l.split("\t") + [""] * 5)[:5]
            disp[f[0]] = f
    recs = [json.loads(l) for l in (d / "applied.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    spec = [json.loads(l) for l in (d / "spec-changes.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()] \
        if (d / "spec-changes.jsonl").exists() else []
    stats = json.loads((d / "stats.json").read_text(encoding="utf-8"))
    files = a.file.split(",")  # 多文件批次（D21 起）：逗号分隔
    BASE = {f: git_show(a.base, f"_buddhadhamma/{f}").split("\n") for f in files}
    CUR = {f: (BOOK / f).read_text(encoding="utf-8").split("\n") for f in files}
    BASE_ALL = {f: "\n".join(BASE[f]) for f in files}
    FI = {f: k for k, f in enumerate(files)}
    by_id = collections.defaultdict(list)
    by_rec = {r["rec"]: r for r in recs}
    for r in recs:
        for i in r["ids"]:
            by_id[i].append(r)
    # records logged under a card id that was later atomized: hand them to the non-duplicate sub-items
    for cid in list(by_id):
        if cid in haskids:
            heirs = [s["意见编号"] for s in subs if s["父卡"] == cid and not disp.get(s["意见编号"], [""] * 5)[4]] \
                or [s["意见编号"] for s in subs if s["父卡"] == cid]  # 子点全是重复条目时交给全部子点（D15 修）
            for h in heirs:
                by_id[h].extend(r for r in by_id[cid] if r not in by_id[h])
    spec_by_id = collections.defaultdict(list)
    for s in spec:
        for i in s["ids"]:
            spec_by_id[i].append(s)

    def locate(u):
        rs = by_id.get(u["意见编号"])
        if rs:
            return min((FI.get(r.get("file", files[0]), 0), r["line"]) for r in rs)
        o = (u.get("原文") or "").strip("` ")
        o = re.sub(r"\[\\?\[?(\d+)\\?\]?\]", "", o)[:24]
        if len(o) >= 6:
            for f in files:
                k = BASE_ALL[f].find(o)
                if k >= 0:
                    return (FI[f], BASE_ALL[f].count("\n", 0, k) + 1)
        if u["父卡"]:
            sib = [min((FI.get(r.get("file", files[0]), 0), r["line"]) for r in by_id[s["意见编号"]]) for s in subs
                   if s["父卡"] == u["父卡"] and by_id.get(s["意见编号"])]
            if sib:
                return min(sib)
        return (len(files), 10 ** 6)

    def rec_html(r):
        ln = r["line"]
        base, cur = BASE[r.get("file", files[0])], CUR[r.get("file", files[0])]
        b, c = base[ln - 1] if ln - 1 < len(base) else "", cur[ln - 1] if ln - 1 < len(cur) else ""
        old_first = r["old"].split("\n")[0]
        new_first = r["new"].split("\n")[0]
        bi = b.find(old_first) if old_first else -1
        ci = c.find(new_first) if new_first else -1
        if "\n" in r["old"] or "\n" in r["new"] or bi < 0 or ci < 0:
            n_lines = max(r["old"].count("\n"), r["new"].count("\n")) + 1
            bt = "\n".join(base[ln - 1: ln - 1 + n_lines])
            ct = "\n".join(cur[ln - 1: ln - 1 + n_lines])
            note = "" if (bi >= 0 and ci >= 0) else '<span class="note">（此处后来又有改动，显示的是底稿与现稿整行）</span>'
        else:
            s0, e0 = sent_window(b, bi, bi + len(old_first))
            s1, e1 = sent_window(c, ci, ci + len(new_first))
            bt, ct, note = b[s0:e0], c[s1:e1], ""
        da, db = chardiff(bt, ct)
        chk = E(r.get("th", "") or "")
        en = E(r.get("en", "") or "")
        return (f'<div class="rec"><div class="rhead"><b>{E(r["rec"])}</b> · L{ln} · {E(r.get("norm",""))}{note}</div>'
                f'<div class="diff"><div class="old"><span class="lab">原</span>{da}</div>'
                f'<div class="new"><span class="lab">现</span>{db}</div></div>'
                f'<div class="why">{E(r.get("reason",""))}</div>'
                + (f'<div class="cmp"><span class="lab2">对勘</span>{chk}{(" ｜ EN：" + en) if en else ""}</div>' if (chk or en) else "")
                + "</div>")

    # 重复条目成簇（dup 链接可能互指成环，D07 起）：每簇选一个主条显示全部改动，其余指向主条（D15 修）
    uids = [u["意见编号"] for u in units]
    uf = {i: i for i in uids}
    def find(x):
        while uf[x] != x:
            uf[x] = uf[uf[x]]; x = uf[x]
        return x
    for i in uids:
        t = disp.get(i, ["", "", "", "", ""])[4]
        if t and t in uf:
            uf[find(i)] = find(t)
    clusters = {}
    for i in uids:
        clusters.setdefault(find(i), []).append(i)
    main_of = {}
    for mem in clusters.values():
        mem = sorted(mem)
        cand = ([m for m in mem if by_id.get(m) and not disp.get(m, ["", "", "", "", ""])[4]]
                or [m for m in mem if by_id.get(m)] or mem)
        for m in mem:
            main_of[m] = cand[0]
    cluster_recs = {}
    for mem in clusters.values():
        seen = {}
        for m in sorted(mem):
            for r in by_id.get(m, []):
                seen.setdefault(r["rec"], r)
        cluster_recs[main_of[mem[0]]] = sorted(seen.values(), key=lambda r: r["rec"])

    items = []
    for u in units:
        i = u["意见编号"]
        f = disp.get(i, [i, "（缺）", "", "", ""])
        cl = CLS.get(f[1], "否决")
        parent = u["父卡"] or i
        pc = cards.get(parent, u)
        rs = by_id.get(i, [])
        mi = main_of.get(i, i)
        rs_main = cluster_recs.get(i, rs) if mi == i else []
        body = "".join(rec_html(r) for r in rs_main)
        if mi != i and (rs or cluster_recs.get(mi)):
            shown = cluster_recs.get(mi) or rs
            body += (f'<div class="note">书稿改动记在主条 {E(mi)}'
                     f'（{", ".join(E(r["rec"]) for r in shown)}），此处不重复显示。</div>')
        for s in spec_by_id.get(i, []):
            da, db = chardiff(s["old"], s["new"])
            body += (f'<div class="rec spec"><div class="rhead"><b>规范文件</b> · {E(s["file"])} 第 {s["line"]} 行</div>'
                     f'<div class="diff"><div class="old"><span class="lab">前</span>{da or "（新增）"}</div>'
                     f'<div class="new"><span class="lab">后</span>{db}</div></div><div class="why">{E(s["reason"])}</div></div>')
        if not body and "改" in f[1] and "不改" not in f[1]:
            # 改动记在兄弟子点等其他编号下：按理由里引用的记录号取出来显示（D07 起）
            cited = [by_rec[x] for x in dict.fromkeys(re.findall(r"D\d\d-[AP]-\d+", f[2])) if x in by_rec]
            if cited:
                body = (f'<div class="note">书稿改动记在其他编号下（{", ".join(E(r["rec"]) for r in cited)}）：</div>'
                        + "".join(rec_html(r) for r in cited))
        if not body:
            o, sgg = (u.get("原文") or ""), (u.get("专家建议") or "")
            body = (f'<div class="rec none"><div class="rhead">未改书稿</div>'
                    + (f'<div class="q"><span class="lab">原</span>{E(o)}</div>' if o else "")
                    + (f'<div class="q"><span class="lab">议</span>{E(sgg)}</div>' if sgg else "") + "</div>")
        raw = card_raw(pc["来源行"]) if pc.get("来源行") else ""
        items.append(dict(id=i, line=locate(u), cl=cl, disp=f[1], why=f[2], chk=f[3], dup=f[4], exp=u["专家"],
                          typ=u["类型"], px=pc["优先级"], loc=(u["位置"] or pc["位置"]), body=body, raw=raw,
                          parent=u["父卡"], sub=u["子点类别"], n=len(rs_main)))
    items.sort(key=lambda x: (x["line"], x["id"]))
    raws = sorted({x["raw"] for x in items if x["raw"]})
    rendered = dict(zip(raws, render_md(raws)))
    for x in items:
        x["raw_html"] = rendered.get(x["raw"], "")
        rel = {x["id"], x["parent"] or x["id"]} | ({x["dup"]} if x["dup"] else set())
        rel |= set(IDRE.findall(x["why"])) | set(IDRE.findall(x["body"]))
        rel |= {r.split("#")[0] for r in rel}
        x["rel"] = " ".join(sorted(rel))

    def item_html(x):
        dup = f'<span class="dup">重复于 {linkify(E(x["dup"]))}</span>' if x["dup"] else ""
        sub = f'<span class="sub">{E(x["sub"])}</span>' if x["parent"] else ""
        fi, ln = x["line"]
        loc = "" if ln >= 10 ** 6 else (f'{files[fi]} ' if len(files) > 1 else "") + f'L{ln}'
        return (f'<article class="item c-{x["cl"]}" id="u-{E(x["id"])}" data-rel="{E(x["rel"])}" data-cl="{x["cl"]}" data-typ="{E(x["typ"])}" data-exp="{x["exp"]}" '
                f'data-px="{E(x["px"])}"><header><a class="id idl" data-id="{E(x["id"])}">{E(x["id"])}</a>'
                f'<span class="px px-{E(x["px"][:2])}">{E(x["px"])}</span><span class="typ">{E(x["typ"])}</span>{sub}'
                f'<span class="exp">{x["exp"]}</span><span class="loc">{loc} {E(x["loc"])}</span>'
                f'<span class="badge b-{x["cl"]}">{E(x["disp"])}</span>{dup}</header>'
                f'<div class="reason"><b>理由：</b>{linkify(E(x["why"]))}<span class="chk">［{E(x["chk"])}］</span></div>'
                f'{linkify(x["body"])}<details class="raw"><summary>专家原始意见（{E(x["parent"] or x["id"])}）</summary>'
                f'<div class="md">{linkify(x["raw_html"])}</div></details></article>')

    unit_ids = {u["意见编号"] for u in units} | set(cards)
    other = [r for r in recs if not any(i in unit_ids for i in r["ids"])]
    other_spec = [s for s in spec if not any(i in unit_ids for i in s["ids"])]
    blocks = []
    if other or other_spec:
        oh = "".join(f'<div class="item c-采纳" style="border-left-color:#7aa2f7"><header><span class="id">{E(", ".join(r["ids"]))}</span></header>'
                     f'{linkify(rec_html(r))}</div>' for r in sorted(other, key=lambda r: r["line"]))
        for s in other_spec:
            da, db = chardiff(s["old"], s["new"])
            oh += (f'<div class="item" style="border-left-color:#7aa2f7"><header><span class="id">{E(", ".join(s["ids"]))}</span></header>'
                   f'<div class="rec spec"><div class="rhead"><b>规范／工具文件</b> · {E(s["file"])}{(" 第 " + str(s["line"]) + " 行") if s["line"] else ""}</div>'
                   f'<div class="diff"><div class="old"><span class="lab">前</span>{da or "（新增）"}</div>'
                   f'<div class="new"><span class="lab">后</span>{db}</div></div><div class="why">{E(s["reason"])}</div></div></div>')
        blocks.append(f'<details class="block" open><summary><h2>非专家条目的改动：待决落实、自查、工具（{len(other) + len(other_spec)}）</h2></summary>{oh}</details>')
    for cl in ("采纳", "部分", "否决"):
        its = [x for x in items if x["cl"] == cl]
        op = "" if cl == "采纳" else " open"
        blocks.append(f'<details class="block"{op}><summary><h2>{BLOCK[cl]}（{len(its)}）</h2></summary>'
                      + "".join(item_html(x) for x in its) + "</details>")

    # overview table
    ov = []
    for cid, c in cards.items():
        kids = [x for x in items if x["parent"] == cid] or [x for x in items if x["id"] == cid]
        cnt = collections.Counter(x["disp"] for x in kids)
        nrec = len({r["rec"] for x in kids for r in by_id.get(x["id"], []) if not x["dup"]})
        ov.append((min(x["line"] for x in kids), f'<tr><td><a class="idl" data-id="{E(cid)}">{E(cid)}</a></td><td>{E(c["类型"])}</td><td>{E(c["优先级"])}</td>'
                   f'<td class="n">{len(kids)}</td><td class="n">{E(c["专家估算出现"])}</td><td class="n">{E(c["专家估算应留"])}</td>'
                   f'<td class="n pair">{E(c["专家估算应改"])}</td><td class="n pair2">{nrec}</td>'
                   f'<td>{"；".join(f"{k}{v}" for k, v in cnt.items())}</td></tr>'))
    ov.sort(key=lambda t: t[0])
    est = "".join(f'<tr><td><a class="idl" data-id="{E(e["card"])}">{E(e["card"])}</a></td><td>{E(e["对象"])}{"（按子点计）" if e.get("法") else ""}</td>'
                  f'<td class="n pair">{E(str(e["约出现"])) or "—"}</td><td class="n pair2">{e["实际出现"]}</td>'
                  f'<td class="n pair">{E(str(e["预计应改"])) or "—"}</td><td class="n pair2">{e["实际改"]}</td>'
                  f'<td class="n pair">{E(str(e["预计应留"])) or "—"}</td><td class="n pair2">{e["实际留"]}</td></tr>'
                  for e in stats["estimates"]) or '<tr><td colspan="8">本批没有带专家估算的全局核查卡。</td></tr>'
    est_note = ("「按子点计」的卡没有配检索式：实际出现＝专家列出的子点数，实际改＝该卡及子点的改动记录数，实际留＝处置为认同不改或否决的子点数。"
                if any(e.get("法") == "按子点计" for e in stats["estimates"]) else "")
    t14 = stats["total_dedup_s14"]

    def tr(name, v):
        return (f'<tr><td>{E(name)}</td><td>{v["n"]}</td><td>{v["采纳"]}</td><td>{v["部分"]}</td><td>{v["否决"]}</td>'
                f'<td>{v.get("有采纳率", v.get("率"))}%</td><td>{v.get("全认同率", v.get("全采纳率"))}%</td></tr>')
    rate_rows = tr("合计（去重，§14）", t14) + "".join(tr(e, v["dedup_s14"]) for e, v in stats["by_expert"].items()) \
        + "".join(tr(t, v["dedup"]) for t, v in stats["by_type"].items())
    typs = sorted({x["typ"] for x in items})
    pxs = sorted({x["px"] for x in items})
    exps = sorted({x["exp"] for x in items})  # E00 起：专家名取自条目本身；D 轮写死「专家2、专家4」，E 轮条目全被筛掉（分组展开后是空的）
    rnd = "Reader-E" if a.batch.startswith("E") else "Reader-D"
    chk = lambda grp, vals: "".join(f'<label><input type="checkbox" data-f="{grp}" value="{E(v)}" checked>{E(v)}</label>' for v in vals)
    extra = (d / "review-notes.html").read_text(encoding="utf-8") if (d / "review-notes.html").exists() else ""
    if (d / "pending.md").exists():  # User 2026-12-13：本批待决的背景、选项、利弊、推荐全文放进 review
        extra = ('<details class="block pend" open><summary><h2>本批待决（全文）</h2></summary><div class="md">'
                 + render_md([md_breaks((d / "pending.md").read_text(encoding="utf-8"))])[0] + '</div></details>') + extra
    page = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="dark">
<title>{rnd} {a.batch} 审阅（{E(a.file)}）</title><style>
:root{{--bg:#16181c;--card:#1e2127;--card2:#23272e;--fg:#d6d9de;--mut:#8b929c;--line:#333842;--acc:#7aa2f7;
--ins:#163d24;--insf:#8fe0a6;--del:#47201f;--delf:#f2a19a;--old:#1f1b1b;--new:#19211b}}
html{{background:var(--bg)}} body{{font:15px/1.75 "PingFang SC","Noto Sans CJK SC",system-ui,sans-serif;background:var(--bg);color:var(--fg);margin:0}}
a{{color:var(--acc)}} main{{max-width:1280px;margin:auto;padding:16px 20px 120px}} h1{{font-size:22px;color:#e8eaed}} h2{{display:inline;font-size:18px}} h3{{color:#c9ccd1}}
table{{border-collapse:separate;border-spacing:0;margin:8px 0 16px;font-size:13px}} td,th{{border-bottom:1px solid var(--line);border-right:1px solid var(--line);padding:3px 8px;text-align:left}}
th{{background:#2a2f37;color:#e2e5e9;font-weight:600}} td.n{{text-align:right;font-variant-numeric:tabular-nums}}
td.pair,th.pair{{background:rgba(122,162,247,.08)}} td.pair2,th.pair2{{background:rgba(122,162,247,.16);font-weight:600}} th.grp{{text-align:center;background:#2f3b52}}
.tblwrap{{max-height:72vh;overflow:auto;border:1px solid var(--line);border-radius:4px;display:inline-block;max-width:100%}}
.tblwrap thead{{position:sticky;top:0;z-index:2}} .tblwrap table{{margin:0}}
.bar{{position:sticky;top:0;background:#1b1e23;border-bottom:1px solid var(--line);padding:6px 20px;z-index:5;font-size:13px}}
.bar fieldset{{display:inline-block;border:1px solid var(--line);margin:2px 6px 2px 0;padding:1px 8px}} .bar legend{{color:var(--mut)}} .bar label{{margin-right:8px;white-space:nowrap}}
button{{background:#2a2f37;color:var(--fg);border:1px solid var(--line);border-radius:3px;padding:2px 8px;cursor:pointer}}
.item{{background:var(--card);border:1px solid var(--line);border-left:5px solid #666;border-radius:4px;margin:10px 0;padding:8px 12px;scroll-margin-top:calc(var(--barh,60px) + 12px)}}
.c-采纳{{border-left-color:#3fa66b}} .c-部分{{border-left-color:#d9a03a}} .c-否决{{border-left-color:#e06055}}
.item.focus{{outline:2px solid var(--acc);outline-offset:2px}} .item.rel{{box-shadow:0 0 0 1px rgba(122,162,247,.45)}}
.item header span,.item header a{{margin-right:8px;font-size:13px}} .id{{font-family:ui-monospace,monospace;font-weight:600}}
.px{{padding:0 5px;border-radius:3px;background:#333}} .px-P0{{background:#5a2a26;color:#ffc9c2}} .px-P1{{background:#54451d;color:#ffe3a1}} .px-待核{{background:#3d3462;color:#d9cfff}}
.typ,.sub,.exp{{color:var(--mut)}} .loc{{color:#a9b4c6}} .badge{{padding:0 6px;border-radius:3px;color:#0f1113;font-weight:600}}
.b-采纳{{background:#5cc287}} .b-部分{{background:#e5b75a}} .b-否决{{background:#ef7d73}} .dup{{background:#2a3247;padding:0 5px;border-radius:3px}}
.reason{{margin:6px 0}} .chk{{color:var(--mut);font-size:12px;margin-left:6px}}
.rec{{border-top:1px dashed var(--line);padding:6px 0}} .rhead{{font-size:12px;color:var(--mut)}}
.diff{{display:grid;grid-template-columns:1fr 1fr;gap:6px}} .diff div,.q{{white-space:pre-wrap;word-break:break-all;padding:4px 8px;margin:2px 0;border-radius:3px}}
.old{{background:var(--old);color:#b7b3b3}} .new{{background:var(--new);color:#e6ebe7}}
del{{background:var(--del);color:var(--delf);text-decoration:line-through;text-decoration-color:rgba(242,161,154,.6)}} ins{{background:var(--ins);color:var(--insf);text-decoration:none;font-weight:600}}
.lab,.lab2{{display:inline-block;font-size:11px;color:#111;background:#9aa3ad;border-radius:2px;padding:0 4px;margin-right:6px}}
.why{{font-size:13px;color:#c3c7cd;margin:2px 6px}} .cmp{{font-size:12px;color:#aeb8cc;background:#1c2230;padding:2px 6px;margin:2px 0}}
body.nocmp .cmp,body.nocmp .chk{{display:none}} .note{{font-size:12px;color:#e0b46a}} .spec{{background:#22241d}}
details.raw summary{{cursor:pointer;color:var(--mut);font-size:12px}}
.md{{font-size:13px;background:#1a1d22;border:1px solid var(--line);padding:4px 12px;border-radius:4px}} .md code{{background:#2a2f37;padding:0 3px;border-radius:2px;color:#e6d3a3}}
.md h4{{margin:6px 0;font-size:14px}} .md ul,.md ol{{padding-left:22px}} .md blockquote{{border-left:3px solid var(--line);margin:4px 0;padding-left:10px;color:var(--mut)}}
details.block>summary{{cursor:pointer;margin-top:18px}} .hide{{display:none}} .count{{color:var(--mut)}}
.notes{{background:var(--card)!important;border-color:var(--line)!important}}
a.idl{{cursor:pointer;text-decoration:none;border-bottom:1px dotted var(--acc)}}
#nav{{position:fixed;right:16px;bottom:16px;background:#232838;border:2px solid var(--acc);border-radius:6px;padding:6px 10px;font-size:14px;z-index:9;display:none;box-shadow:0 4px 16px rgba(0,0,0,.6)}}
#nav button{{margin-left:4px}} #nav .hint{{display:block;font-size:11px;color:var(--mut);margin-top:2px}}
#nav b{{font-family:ui-monospace,monospace}}
</style></head><body>
<div class="bar"><fieldset><legend>处置</legend>{chk("cl", ["采纳", "部分", "否决"])}</fieldset>
<fieldset><legend>卡片类型</legend>{chk("typ", typs)}</fieldset>
<fieldset><legend>专家</legend>{chk("exp", exps)}</fieldset>
<fieldset><legend>优先级</legend>{chk("px", pxs)}</fieldset>
<label><input type="checkbox" id="cmp" checked>显示 TH／EN 对勘</label>
<button id="rawall">展开全部专家原文</button> <span class="count" id="cnt"></span></div>
<div id="nav"><b id="navid"></b> <span id="navpos"></span> <button id="prev">◀ 上一条</button> <button id="next">下一条 ▶</button> <button id="back">↩ 返回</button> <button id="close">✕</button><span class="hint">浏览器后退键＝返回上一个位置；Esc 关闭</span></div>
<main><h1>{rnd} {a.batch} 审阅：{E(a.file)}</h1>
<p>底稿 {E(a.base)}。{"、".join(f"{k} {v['cards']} 张卡" for k, v in stats["by_expert"].items())}，共 {stats["cards"]} 张，原子化后 {stats["units"]} 个点；
同改法跨专家重复 {t14["同改法重复(出分母)"]} 个（标「重复于」，不进分母），同位置不同改法 {t14["异改法同位置(留分母)"]} 个（分别计），去重后 {t14["n"]} 个。
<b>有采纳率 {t14["有采纳率"]}%</b>，全认同率 {t14["全认同率"]}%（§14 触发线 80%：{"已触发，须回头核查" if t14["有采纳率"] < 80 else "未触发"}）。书稿改动记录 {len(recs)} 条。点击任一意见编号，会跳到它所在的卡，右上角出现「上一条／下一条／返回」浮动条，可在所有提到它的卡之间来回翻；浏览器后退键或「返回」回到跳转前的位置。</p>
{extra}
<h3>采纳率（去重后）</h3><table><tr><th>范围</th><th>点数</th><th>采纳</th><th>部分</th><th>否决</th><th>有采纳率</th><th>全认同率</th></tr>{rate_rows}</table>
<h3>专家估算与实际（全局核查卡）</h3><p class="count">每组左列是专家估算，右列（深色）是实际。「实际改」是底稿与现稿该对象的出现数之差，含其他卡顺带改的（如分号）。估算仅供参考，不凑数。{est_note}</p>
<div class="tblwrap"><table><thead><tr><th rowspan="2">卡</th><th rowspan="2">对象</th><th colspan="2" class="grp">出现</th><th colspan="2" class="grp">应改</th><th colspan="2" class="grp">应留</th></tr>
<tr><th class="pair">预计</th><th class="pair2">实际</th><th class="pair">预计</th><th class="pair2">实际</th><th class="pair">预计</th><th class="pair2">实际</th></tr></thead><tbody>{est}</tbody></table></div>
<details><summary><h3 style="display:inline">专家意见总表（{len(cards)} 张卡，书稿顺序；表头固定）</h3></summary>
<div class="tblwrap"><table><thead><tr><th rowspan="2">编号</th><th rowspan="2">类型</th><th rowspan="2">Px</th><th rowspan="2">点数</th><th rowspan="2">约出现</th><th rowspan="2">预计应留</th><th colspan="2" class="grp">应改</th><th rowspan="2">处置</th></tr>
<tr><th class="pair">预计</th><th class="pair2">实际改动</th></tr></thead><tbody>{"".join(t for _, t in ov)}</tbody></table></div>
<p class="count">「实际改动」是该卡（含子点）书稿改动记录条数；一条记录可能改多处同类问题，重复条目的改动算在主条上。</p></details>
{"".join(blocks)}
</main><script>
const q=s=>[...document.querySelectorAll(s)];
function apply(){{const on={{}};q('input[data-f]').forEach(i=>{{(on[i.dataset.f]=on[i.dataset.f]||new Set);if(i.checked)on[i.dataset.f].add(i.value)}});
let n=0;q('article.item').forEach(a=>{{const ok=['cl','typ','exp','px'].every(k=>on[k].has(a.dataset[k]));a.classList.toggle('hide',!ok);if(ok)n++}});
document.getElementById('cnt').textContent='显示 '+n+' / '+q('article.item').length;}}
q('input[data-f]').forEach(i=>i.addEventListener('change',apply));
document.getElementById('cmp').addEventListener('change',e=>document.body.classList.toggle('nocmp',!e.target.checked));
let rawOpen=false;document.getElementById('rawall').onclick=e=>{{rawOpen=!rawOpen;q('details.raw').forEach(d=>d.open=rawOpen);e.target.textContent=rawOpen?'收起全部专家原文':'展开全部专家原文'}};
/* 编号跳转（D07 起）：目标避开固定页头；每次跳转写入浏览器历史，后退键／「返回」回到原处 */
const bar=document.querySelector('.bar'),nav=document.getElementById('nav');
function setBarH(){{document.documentElement.style.setProperty('--barh',bar.offsetHeight+'px')}}
setBarH();window.addEventListener('resize',setBarH);
let hits=[],pos=0,cur='';
function collect(id){{const own=q('article.item').filter(a=>a.id==='u-'+id||a.id.startsWith('u-'+id+'#'));
const rel=q('article.item').filter(a=>!own.includes(a)&&(a.dataset.rel||'').split(' ').some(r=>r===id||r.startsWith(id+'#')));
return own.concat(rel);}}
function mark(id){{q('.item.rel').forEach(a=>a.classList.remove('rel'));cur=id;hits=collect(id);hits.forEach(a=>a.classList.add('rel'));
document.getElementById('navid').textContent=id;nav.style.display=hits.length?'block':'none';}}
function reveal(a){{a.classList.remove('hide');let p=a.parentElement;while(p){{if(p.tagName==='DETAILS')p.open=true;p=p.parentElement}}}}
function goto(a){{setBarH();reveal(a);q('.item.focus').forEach(x=>x.classList.remove('focus'));a.classList.add('focus');
const y=a.getBoundingClientRect().top+window.scrollY-bar.offsetHeight-12;window.scrollTo(0,Math.max(0,y));
document.getElementById('navpos').textContent=(pos+1)+' / '+hits.length;}}
function show(k,push=true){{if(!hits.length)return;
if(push)history.replaceState(Object.assign({{}},history.state||{{}},{{y:window.scrollY}}),'');
pos=(k+hits.length)%hits.length;goto(hits[pos]);
if(push)history.pushState({{y:window.scrollY,id:cur,pos:pos}},'','#'+encodeURIComponent(hits[pos].id));}}
function jump(id,from,exact){{mark(id);if(!hits.length)return;
let k=0;const e=exact?hits.findIndex(a=>a.id==='u-'+id):-1;if(e>=0)k=e;else if(from){{const i=hits.indexOf(from);if(i>=0&&hits.length>1)k=(i+1)%hits.length}}show(k);}}
window.addEventListener('popstate',e=>{{const s=e.state||{{}};
if(s.id){{mark(s.id);pos=s.pos||0;q('.item.focus').forEach(x=>x.classList.remove('focus'));if(hits[pos]){{reveal(hits[pos]);hits[pos].classList.add('focus');document.getElementById('navpos').textContent=(pos+1)+' / '+hits.length;}}}}
else{{nav.style.display='none';q('.item.rel,.item.focus').forEach(a=>a.classList.remove('rel','focus'));}}
if(typeof s.y==='number')window.scrollTo(0,s.y);}});
document.addEventListener('click',e=>{{const l=e.target.closest('a.idl');if(!l)return;e.preventDefault();jump(l.dataset.id,l.closest('.item'),!!l.closest('.note'));}});
document.getElementById('prev').onclick=()=>show(pos-1);document.getElementById('next').onclick=()=>show(pos+1);
document.getElementById('back').onclick=()=>history.back();
function closeNav(){{nav.style.display='none';q('.item.rel,.item.focus').forEach(a=>a.classList.remove('rel','focus'));apply();}}
document.getElementById('close').onclick=closeNav;
document.addEventListener('keydown',e=>{{if(e.key==='Escape'&&nav.style.display==='block')closeNav();}});
/* 浏览器自带的滚动恢复会在 popstate 之后把位置覆盖掉（D07 实测），改由本页自己恢复 */
if('scrollRestoration' in history)history.scrollRestoration='manual';
history.replaceState({{y:window.scrollY}},'');
apply();</script></body></html>"""
    Path(a.out).write_text(page, encoding="utf-8")
    print(a.out, len(page), "bytes;", len(items), "items")


if __name__ == "__main__":
    main()
