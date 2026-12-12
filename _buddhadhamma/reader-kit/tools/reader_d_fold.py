#!/usr/bin/env python3
"""Fold a Reader-D batch's dispositions.tsv + applied.jsonl into ledger-d.csv (statistics only; never touches book text).

usage (from _buddhadhamma):
  python3 reader-kit/tools/reader_d_fold.py --batch D05 --dir reader-kit/rounds/reader-d/stage-2/d05 \
      [--queue sp2-ch04-001=Q-D-056 ...]

dispositions.tsv columns: id, 处置, 理由, 核对, 重复于  (header line required)
Parent cards that were atomized get a roll-up: 处置="子点：认同并改n；…", 实际改动数 = sum over sub-items.
Idempotent: rerunning overwrites the same fields.
"""
import argparse, collections, csv, io, json
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
CHANGED = ("认同并改", "部分认同并改")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", required=True)
    ap.add_argument("--dir", required=True)
    ap.add_argument("--queue", nargs="*", default=[], help="id=Q-D-xxx (card id applies to the card row only)")
    a = ap.parse_args()
    d = Path(a.dir)
    disp = {}
    for l in (d / "dispositions.tsv").read_text(encoding="utf-8").split("\n")[1:]:
        if l.strip():
            f = (l.split("\t") + [""] * 5)[:5]
            disp[f[0]] = f
    nrec = collections.Counter()
    for l in (d / "applied.jsonl").read_text(encoding="utf-8").splitlines():
        if l.strip():
            for i in set(json.loads(l)["ids"]):
                nrec[i] += 1
    queue = dict(q.split("=", 1) for q in a.queue)
    path = KIT / __import__("os").environ.get("READER_LEDGER", "ledger-d.csv")  # Reader-E：READER_LEDGER=ledger-e.csv
    raw = path.read_text(encoding="utf-8")
    rows = list(csv.DictReader(io.StringIO(raw)))
    fields = list(rows[0].keys())
    kids = collections.defaultdict(list)
    for r in rows:
        if r["父卡"]:
            kids[r["父卡"]].append(r["意见编号"])
    n = missing = 0
    byid = {r["意见编号"]: r for r in rows}
    # 「批次」可为多批（如 misc 卡的 D01/D21）：叶子只填本批处置过的；卡的汇总按台账里各子点现有处置合计（D21 起）
    multi = lambda r: "/" in r["批次"]
    for r in rows:
        if a.batch not in r["批次"].split("/"):
            continue
        i = r["意见编号"]
        if i in disp:
            f = disp[i]
            r.update({"处置": f[1], "理由摘要": f[2], "重复于": f[4],
                      "是否改了书": "是" if f[1] in CHANGED else "否", "实际改动数": str(nrec.get(i, 0))})
        elif i in kids and multi(r):
            continue
        elif i in kids:
            ks = [disp[k] for k in kids[i] if k in disp]
            c = collections.Counter(k[1] for k in ks)
            r.update({"处置": "子点：" + "；".join(f"{k}{v}" for k, v in c.items()),
                      "是否改了书": "是" if any(k[1] in CHANGED for k in ks) else "否",
                      "实际改动数": str(sum(nrec.get(k, 0) for k in kids[i]) + nrec.get(i, 0))})
        elif multi(r):
            continue
        else:
            missing += 1
            continue
        if i in queue:
            r["是否入queue"] = queue[i]
        n += 1
    for r in rows:
        i = r["意见编号"]
        if a.batch not in r["批次"].split("/") or not multi(r) or i not in kids:
            continue
        ks = [byid[k] for k in kids[i] if byid[k]["处置"]]
        if not ks:
            continue
        c = collections.Counter(k["处置"] for k in ks)
        r.update({"处置": "子点：" + "；".join(f"{k}{v}" for k, v in c.items()) + ("" if len(ks) == len(kids[i]) else f"；待处置{len(kids[i]) - len(ks)}"),
                  "是否改了书": "是" if any(k["处置"] in CHANGED for k in ks) else "否",
                  "实际改动数": str(sum(int(k["实际改动数"] or 0) for k in ks) + nrec.get(i, 0))})
        n += 1
        if i in queue:
            r["是否入queue"] = queue[i]
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=fields, lineterminator="\r\n" if "\r\n" in raw else "\n")
    w.writeheader()
    w.writerows(rows)
    path.write_text(out.getvalue(), encoding="utf-8")
    print(f"{a.batch}: updated {n} rows; without disposition {missing}")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
