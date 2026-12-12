#!/usr/bin/env python3
"""Parse structured Reader-D expert opinion cards (专家2 / 专家4).

Card title lines use #### or ##### and look like:
  #### [类型] `sp2-ch04-001` | `P0` | 位置或范围
Optional estimation line inside the card:
  * **估算参考计数**：约出现 22 处｜预计应改约 13 处｜预计应留约 9 处

Only title-line ids count as cards; bare ids mentioned in body are ignored.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path

CARD_RE = re.compile(
    r"^(#{4,5})\s+\[([^\]]+)\]\s+`([a-z0-9-]+)`\s*\|\s*`([^\`]+)`\s*\|\s*(.*?)\s*$"
)
EST_RE = re.compile(r"\*\*估算参考计数\*\*[：:]\s*(.+)")
NUM_RE = re.compile(r"(\d+)")


def parse_est(blob: str) -> tuple[str | None, str | None, str | None]:
    if not blob:
        return None, None, None
    appear = change = keep = None
    # split on fullwidth or halfwidth pipes
    parts = re.split(r"[｜|]", blob)
    for p in parts:
        p = p.strip()
        nums = NUM_RE.findall(p)
        if not nums:
            continue
        if "出现" in p:
            appear = nums[0]
        elif "应改" in p or "预计应改" in p:
            change = nums[0]
        elif "应留" in p or "预计应留" in p:
            keep = nums[0]
    return appear, change, keep


def parse_file(path: Path, expert: str) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    cards: list[dict] = []
    i = 0
    while i < len(lines):
        m = CARD_RE.match(lines[i])
        if not m:
            i += 1
            continue
        heading, typ, oid, prio, loc = m.groups()
        start = i
        i += 1
        # card body until next ####/##### heading or EOF
        body_lines: list[str] = []
        while i < len(lines):
            if re.match(r"^#{4,5}\s+", lines[i]):
                break
            body_lines.append(lines[i])
            i += 1
        body = "\n".join(body_lines)
        est_raw = None
        for bl in body_lines:
            em = EST_RE.search(bl)
            if em:
                est_raw = em.group(1).strip()
                break
        appear, change, keep = parse_est(est_raw or "")
        cards.append(
            {
                "专家": expert,
                "来源文件": path.name,
                "意见编号": oid,
                "类型": typ,
                "优先级": prio,
                "位置": loc.strip(),
                "标题层级": heading,
                "估算原文": est_raw,
                "专家估算出现": appear,
                "专家估算应改": change,
                "专家估算应留": keep,
                "起始行": start + 1,
            }
        )
    return cards


def scan(root: Path) -> list[dict]:
    out: list[dict] = []
    for expert in ("专家2", "专家4"):
        d = root / expert
        if not d.is_dir():
            continue
        for path in sorted(d.glob("*.md")):
            out.extend(parse_file(path, expert))
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--root",
        default=str(
            Path(__file__).resolve().parents[1] / "sources" / "reader-d-experts"
        ),
    )
    ap.add_argument("--json", help="write all cards as JSON")
    ap.add_argument("--csv", help="write all cards as CSV")
    ap.add_argument("--summary", action="store_true")
    args = ap.parse_args()
    cards = scan(Path(args.root))
    # uniqueness check
    seen = {}
    dups = []
    for c in cards:
        key = c["意见编号"]
        if key in seen:
            dups.append((key, seen[key], f"{c['专家']}/{c['来源文件']}"))
        else:
            seen[key] = f"{c['专家']}/{c['来源文件']}"
    if args.json:
        Path(args.json).write_text(
            json.dumps(cards, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    if args.csv:
        fields = [
            "专家",
            "来源文件",
            "意见编号",
            "类型",
            "优先级",
            "位置",
            "标题层级",
            "估算原文",
            "专家估算出现",
            "专家估算应改",
            "专家估算应留",
            "起始行",
        ]
        with open(args.csv, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            for c in cards:
                w.writerow({k: c.get(k) or "" for k in fields})
    if args.summary or not (args.json or args.csv):
        from collections import Counter, defaultdict

        by_e = Counter(c["专家"] for c in cards)
        by_f = defaultdict(Counter)
        by_heading = Counter(c["标题层级"] for c in cards)
        for c in cards:
            by_f[c["专家"]][c["来源文件"]] += 1
        print(f"cards={len(cards)} dups={len(dups)}")
        for e, n in sorted(by_e.items()):
            print(f"  {e}: {n}")
        print("headings:", dict(by_heading))
        for e in ("专家2", "专家4"):
            print(f"-- {e} --")
            for f, n in sorted(by_f[e].items()):
                print(f"  {f}: {n}")
        if dups:
            print("DUPLICATES:")
            for d in dups[:20]:
                print(" ", d)


if __name__ == "__main__":
    main()
