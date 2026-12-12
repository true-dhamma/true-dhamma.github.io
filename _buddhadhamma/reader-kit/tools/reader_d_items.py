#!/usr/bin/env python3
"""Reader-D：把结构化专家卡片拆成原子条目（只读专家意见；不碰书稿）。

卡片标题：#### [类型] `spX-chNN-NNN` | `Px` | 位置
拆分规则（每条原子＝一个必须得到处置的问题点）：
  定点改 / 存疑待核 / 跨章待决       → 整卡即原子，子点号为空
  批量清单                           → 卡内顶格编号清单 1. 2. …     → #1 #2 …
  全局核查+非机械替换                 → 正向案例 → #1 #2 …；反向案例 → #K1 #K2 …（须核对保留）；
                                       另加 #R ＝ 案例之外的全章同类处（实际改动数按全章统计）
  整段改                             → 要点拆解里每个 `[Px]` 段 → #1 #2 …（无要点拆解则整卡即原子）
  词表/指南修订                       → 建议修订里 ①②③… → #1 #2 …（无编号则整卡即原子）

用法：
  reader_d_items.py --build-ledger ledger-d.csv     # 全书重建台账（只在台账为空或重建时用）
  reader_d_items.py --file dependent-origination.md --summary   # 某章开批统计
  reader_d_items.py --file X.md --json out.json     # 某章全部原子（供逐条处置）
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, OrderedDict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from parse_expert_cards import parse_file  # noqa: E402

KIT = Path(__file__).resolve().parents[1]
import os  # noqa: E402
# Reader-E 复用：READER_EXPERTS=sources/reader-e-experts READER_EXPERT_DIRS=专家1,专家2（逗号分隔）
SRC = KIT / os.environ.get("READER_EXPERTS", "sources/reader-d-experts")
EXPERTS = tuple(os.environ["READER_EXPERT_DIRS"].split(",")) if os.environ.get("READER_EXPERT_DIRS") else ("专家2", "专家4")

# PROJECT-PLAN-D 第五节；misc 归 D01（前置）或 D21（后附）须看卡内位置，这里先标 D01/D21。
BATCH = OrderedDict([
    ("D05", ["dependent-origination.md"]), ("D06", ["law-of-kamma.md"]),
    ("D07", ["nibbana-supreme-peace.md"]), ("D08", ["awakened-beings.md"]),
    ("D09", ["calm-and-insight.md"]), ("D10", ["the-supernatural-and-the-divine.md"]),
    ("D11", ["the-buddhist-teachings-on-desire.md"]), ("D12", ["happiness.md"]),
    ("D13", ["introduction-to-the-middle-way.md"]), ("D14", ["virtuous-friendship.md"]),
    ("D15", ["faith-and-confidence.md"]), ("D16", ["wise-reflection.md"]),
    ("D17", ["path-factors-of-wisdom.md"]), ("D18", ["path-factors-of-virtuous-conduct.md"]),
    ("D19", ["path-factors-of-concentration.md"]), ("D20", ["four-noble-truths.md"]),
    ("D01", ["introduction.md"]), ("D02", ["five-aggregates.md"]),
    ("D03", ["six-sense-spheres.md"]), ("D04", ["three-characteristics.md"]),
    ("D01/D21", ["misc.md"]),
])
FILE2BATCH = {f: b for b, fs in BATCH.items() for f in fs}

PAIR_RE = re.compile(r"`([^`]*)`\s*→\s*`([^`]*)`")
LOC_RE = re.compile(r"^`\[(.*?)\]`")
NUM_ITEM_RE = re.compile(r"^(\s*)(\d+)\.\s+(.*)$")
CIRCLED = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮"

LEDGER_FIELDS = [
    # 旧 13 列（顺序不改）
    "意见编号", "专家", "文件", "优先级", "处置", "是否改了书", "是否入queue", "是否入待决",
    "类型", "专家估算出现", "专家估算应改", "专家估算应留", "实际改动数",
    # 2026-12-11 新增
    "层级", "父卡", "子点号", "子点类别", "批次", "位置", "原文", "专家建议",
    "重复于", "理由摘要", "来源行",
]


def card_bodies(path: Path) -> dict[str, list[str]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    out, cur = {}, None
    for ln in lines:
        m = re.match(r"^#{4,5}\s+\[[^\]]+\]\s+`([a-z0-9-]+)`", ln)
        if m:
            cur = m.group(1)
            out[cur] = []
            continue
        if re.match(r"^#{1,6}\s", ln) or ln.strip() == "---":
            cur = None  # any non-card heading or rule ends the card
            continue
        if cur:
            out[cur].append(ln)
    return out


PLUS_RE = re.compile(r"`([^`]*)`\s*\+\s*`([^`]*)`\s*→\s*`([^`]*)`\s*\+\s*`([^`]*)`")


def split_pair(text: str) -> list[tuple[str, str, str]]:
    """Return [(loc, old, new)]; a '`a` + `b` → `c` + `d`' item yields TWO pairs (a→c, b→d)."""
    loc = ""
    lm = LOC_RE.match(text.strip())
    if lm:
        loc = lm.group(1)
    pm = PLUS_RE.search(text)
    if pm:
        return [(loc, pm.group(1), pm.group(3)), (loc, pm.group(2), pm.group(4))]
    pm = PAIR_RE.search(text)
    if pm:
        return [(loc, pm.group(1), pm.group(2))]
    if "→" in text:  # note between quote and arrow: last quote before →, first after
        left, right = text.split("→", 1)
        lq = re.findall(r"`([^`]*)`", left)
        rq = re.findall(r"`([^`]*)`", right)
        if lq and rq:
            return [(loc, lq[-1], rq[0])]
    return [(loc, "", text.strip())]


def section(body: list[str], label: str) -> list[str]:
    """Lines under a '* **label**' bullet until the next top-level '* **' bullet."""
    out, on = [], False
    for ln in body:
        if re.match(r"^\*\s+\*\*", ln):
            on = label in ln
            if on:
                out.append(ln)
            continue
        if on:
            out.append(ln)
    return out


def numbered(lines: list[str]) -> list[str]:
    items = []
    for ln in lines:
        m = NUM_ITEM_RE.match(ln)
        if m:
            items.append(m.group(3))
        elif items and ln.startswith("     ") and ln.strip():
            items[-1] += " " + ln.strip()
    return items


def field(body: list[str], label: str) -> str:
    for ln in body:
        m = re.match(r"^\*\s+\*\*" + re.escape(label) + r"\*\*[：:]\s*(.*)$", ln)
        if m:
            return m.group(1).strip()
    return ""


def atoms_for(card: dict, body: list[str]) -> list[dict]:
    typ, cid = card["类型"], card["意见编号"]
    out = []

    def add(no, kind, loc="", old="", new=""):
        out.append({"子点号": no, "子点类别": kind, "位置": loc, "原文": old, "专家建议": new})

    if typ == "批量清单":
        top = [ln for ln in body if NUM_ITEM_RE.match(ln) and not NUM_ITEM_RE.match(ln).group(1)]
        for i, ln in enumerate(top, 1):
            prs = split_pair(NUM_ITEM_RE.match(ln).group(3))
            for j, (loc, old, new) in enumerate(prs):
                add(f"#{i}" + ("ab"[j] if len(prs) > 1 else ""), "清单项" + ("（+ 拆分）" if len(prs) > 1 else ""), loc, old, new)
    elif typ.startswith("全局核查"):
        for i, it in enumerate(numbered(section(body, "正向案例")), 1):
            prs = split_pair(it)
            for j, (loc, old, new) in enumerate(prs):
                add(f"#{i}" + ("ab"[j] if len(prs) > 1 else ""), "正向案例", loc, old, new)
        for i, it in enumerate(numbered(section(body, "反向案例")), 1):
            loc, old, new = split_pair(it)[0]
            add(f"#K{i}", "反向案例（核对保留）", loc, old, new)
        add("#R", "案例外全章同类处")
    elif typ == "整段改":
        kp = field(body, "要点拆解")
        segs = [s.strip(" ；;。") for s in re.split(r"(?=`\[P\d\]`)", kp) if s.strip(" ；;。")]
        segs = [s for s in segs if s.startswith("`[P")]
        for i, s in enumerate(segs, 1):
            pm = PAIR_RE.search(s[6:])
            add(f"#{i}", "要点", "", pm.group(1) if pm else "", s)
    elif typ == "词表/指南修订":
        sug = field(body, "建议修订")
        parts = [p.strip() for p in re.split("[" + CIRCLED + "]", sug) if p.strip()]
        if len(parts) <= 1:
            parts = numbered(section(body, "建议修订"))
        if len(parts) > 1:
            for i, p in enumerate(parts, 1):
                add(f"#{i}", "条款", "", "", p)
    if not out:
        old = field(body, "原文").strip("`")
        new = field(body, "改为").strip("`") or field(body, "推荐方案") or field(body, "核查目标与处理分支")
        add("", "整卡", card["位置"], old, new)
    return out


def items_for_file(fname: str) -> list[dict]:
    rows = []
    for ex in EXPERTS:
        p = SRC / ex / fname
        if not p.exists():
            continue
        bodies = card_bodies(p)
        for c in parse_file(p, ex):
            cid = c["意见编号"]
            base = {
                "专家": ex, "文件": fname, "优先级": c["优先级"], "类型": c["类型"],
                "专家估算出现": c["专家估算出现"] or "", "专家估算应改": c["专家估算应改"] or "",
                "专家估算应留": c["专家估算应留"] or "", "批次": FILE2BATCH.get(fname, ""),
                "来源行": f"{ex}/{fname}:{c['起始行']}",
            }
            ats = atoms_for(c, bodies.get(cid, []))
            card_row = dict(base, 意见编号=cid, 层级="卡", 父卡="", 子点号="",
                            子点类别=f"{len(ats)} 子点" if ats[0]["子点号"] else "整卡",
                            位置=c["位置"], 原文="", 专家建议="")
            rows.append(card_row)
            if ats[0]["子点号"]:
                for a in ats:
                    rows.append(dict(base, 意见编号=f"{cid}{a['子点号']}", 层级="子点", 父卡=cid,
                                     专家估算出现="", 专家估算应改="", 专家估算应留="", **a))
            else:
                card_row.update(原文=ats[0]["原文"], 专家建议=ats[0]["专家建议"])
    return rows


def all_files() -> list[str]:
    names = set()
    for ex in EXPERTS:
        names |= {p.name for p in (SRC / ex).glob("*.md")}
    order = [f for fs in BATCH.values() for f in fs]
    return sorted(names, key=lambda n: order.index(n) if n in order else 999)


def summary(rows: list[dict]) -> str:
    cards = [r for r in rows if r["层级"] == "卡"]
    atoms = [r for r in rows if r["层级"] == "子点" or r["子点类别"] == "整卡"]
    out = [f"卡片 {len(cards)}；原子条目 {len(atoms)}"]
    out.append("| 专家 | 卡片 | 原子 | " + " | ".join(TYPES) + " |")
    out.append("|---|---:|---:|" + "---:|" * len(TYPES))
    for ex in EXPERTS + ("合计",):
        cs = [c for c in cards if ex == "合计" or c["专家"] == ex]
        az = [a for a in atoms if ex == "合计" or a["专家"] == ex]
        tc = Counter(c["类型"] for c in cs)
        out.append(f"| {ex} | {len(cs)} | {len(az)} | " + " | ".join(str(tc.get(t, 0)) for t in TYPES) + " |")
    est = [c for c in cards if c["专家估算出现"]]
    if est:
        out.append("\n含估算的卡：")
        for c in est:
            out.append(f"- {c['意见编号']} [{c['类型']}] 出现≈{c['专家估算出现']} 应改≈{c['专家估算应改']} 应留≈{c['专家估算应留']}")
    return "\n".join(out)


TYPES = ["定点改", "整段改", "批量清单", "全局核查+非机械替换", "存疑待核", "词表/指南修订", "跨章待决"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file")
    ap.add_argument("--summary", action="store_true")
    ap.add_argument("--json")
    ap.add_argument("--build-ledger")
    a = ap.parse_args()
    if a.build_ledger:
        rows = [r for f in all_files() for r in items_for_file(f)]
        ids = Counter(r["意见编号"] for r in rows)
        dup = [k for k, v in ids.items() if v > 1]
        if dup:
            sys.exit(f"重复编号，拒绝写台账：{dup[:10]}")
        with open(a.build_ledger, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=LEDGER_FIELDS)
            w.writeheader()
            for r in rows:
                w.writerow({k: r.get(k, "") for k in LEDGER_FIELDS})
        print(f"ledger rows={len(rows)}")
        print(summary(rows))
        return
    rows = items_for_file(a.file)
    if a.json:
        Path(a.json).write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    if a.summary or not a.json:
        print(summary(rows))


if __name__ == "__main__":
    main()
