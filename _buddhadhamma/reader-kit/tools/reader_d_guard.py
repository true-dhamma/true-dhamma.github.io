#!/usr/bin/env python3
"""Reader-D 对账守卫（只读，不改书）。workflow-d 第十七节 17.6。

把某章现文与 git 基线逐行（段）比对，并与落笔记录 applied.jsonl 对账：
  A. 书里每个改动段落都必须被至少一条记录覆盖（记录新文在段内，或记录旧文在基线段内且为删除）。
  B. 每条有效记录的新文必须在书中；旧文不应仍留在原段。
  C. 残句信号：「。，」「，。」「，，」「。。」、段落句末缺标点、同段重复句、
     基线中有而现文消失且无记录提及的整句、新文与底稿别处已有句子相同（错位配对嫌疑）。
记录格式（applied.jsonl，一行一条）：
  {"rec":"D05-A-001","ids":["sp2-ch04-010#1"],"pass":"应用遍","old":"…","new":"…",
   "reason":"…","th":"…","en":"…","norm":"…","superseded_by":""}
用法：reader_d_guard.py --file dependent-origination.md --records <applied.jsonl> [--base f38670f]
退出码：0 无报警；1 有报警。
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
BOOK = REPO / "_buddhadhamma"
BAD = ["。，", "，。", "，，", "。。", "；，", "，；", "：，", "、，", "，、", "（）", "“”"]
END_PUNCT = "。！？”’）」』…：；—*）]>|"
SENT_RE = re.compile(r"[^。！？]+[。！？]?")


def git_show(base: str, rel: str) -> str:
    return subprocess.run(["git", "-c", f"safe.directory={REPO}", "-C", str(REPO), "show", f"{base}:{rel}"],
                          capture_output=True, text=True, check=True).stdout


def sents(line: str) -> list[str]:
    return [s.strip() for s in SENT_RE.findall(line) if len(s.strip()) >= 6]


def load_records(p: Path) -> list[dict]:
    if not p.exists():
        return []
    out = []
    for i, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if ln.strip():
            r = json.loads(ln)
            r["_line"] = i
            out.append(r)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True)
    ap.add_argument("--records", required=True)
    ap.add_argument("--base", default="f38670f")
    ap.add_argument("--cur", help="测试用：比对这个文件而不是书稿")
    a = ap.parse_args()
    rel = f"_buddhadhamma/{a.file}"
    base = git_show(a.base, rel).splitlines()
    cur = Path(a.cur or BOOK / a.file).read_text(encoding="utf-8").splitlines()
    recs = load_records(Path(a.records))
    live = [r for r in recs if not r.get("superseded_by")]
    alarms: list[str] = []

    sm = difflib.SequenceMatcher(a=base, b=cur, autojunk=False)
    changed = []  # (base_lines, cur_lines, cur_start)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            changed.append((base[i1:i2], cur[j1:j2], j1 + 1))

    # A. every changed paragraph explained
    cur_all = "\n".join(cur)
    # multi-line records: each non-trivial line piece counts, if the whole new text is live in the file
    ml_pieces = [p.strip() for r in recs if r.get("new") and "\n" in r["new"] and r["new"] in cur_all
                 for p in r["new"].split("\n") if len(p.strip()) >= 4]
    for bl, cl, start in changed:
        btxt, ctxt = "\n".join(bl), "\n".join(cl)
        for k, line in enumerate(cl):
            if not line.strip():
                continue
            if any(p in line for p in ml_pieces):
                continue
            if not any(r.get("new") and r["new"] in line for r in recs) and \
               not any(r.get("old") and r["old"] in btxt and (r.get("new", "") == "" or r["new"] in ctxt) for r in recs):
                alarms.append(f"[A 未登记改动] L{start + k}: {line[:90]}")
        if not cl and bl:  # whole paragraph deleted
            if not any(r.get("old") and r["old"] in btxt for r in recs):
                alarms.append(f"[A 段落被删且无记录] 基线: {btxt[:90]}")

    # B. records present
    whole = "\n".join(cur)
    based = "\n".join(base)
    for r in live:
        new, old = r.get("new", ""), r.get("old", "")
        if new and new not in whole:
            alarms.append(f"[B 记录新文不在书中] {r.get('rec')}: {new[:70]}")
        if old and new and old not in new and whole.count(old) >= based.count(old) and based.count(old) > 0:
            alarms.append(f"[B 旧文仍在（出现次数未减少）] {r.get('rec')}: {old[:70]}")
        # C. new text equals another sentence already in the baseline (mis-pairing)
        for s in sents(new):
            if len(s) >= 10 and s in based and s not in old:
                alarms.append(f"[C 新文句子底稿别处已有，疑错位配对] {r.get('rec')}: {s[:70]}")

    # C. two live records with identical new text but different old text (mis-pairing signature)
    seen_new = {}
    for r in live:
        n, o = r.get("new", ""), r.get("old", "")
        if len(n) >= 6:
            if n in seen_new and seen_new[n][1] != o:
                alarms.append(f"[C 两条记录新文相同而旧文不同，疑错位] {seen_new[n][0]} / {r.get('rec')}: {n[:60]}")
            seen_new.setdefault(n, (r.get("rec"), o))

    # C. broken-sentence signals on changed lines
    rec_olds = "\n".join(r.get("old", "") for r in recs)
    for bl, cl, start in changed:
        for k, line in enumerate(cl):
            for b in BAD:
                if b in line:
                    alarms.append(f"[C 残句信号 {b}] L{start + k}: {line[:90]}")
            ss = sents(line)
            dup = {s for s in ss if ss.count(s) > 1}
            for s in dup:
                alarms.append(f"[C 同段重复句] L{start + k}: {s[:70]}")
            stripped = line.rstrip()
            if stripped and not stripped.startswith(("#", "|", "!", "[^", "<", "-", "*", ">")) and len(stripped) > 20 \
                    and stripped[-1] not in END_PUNCT and not re.search(r"\[\^?\d+\]$|\)$|\}$", stripped):
                alarms.append(f"[C 段末缺标点] L{start + k}: …{stripped[-40:]}")
        lost = [s for s in sents("\n".join(bl)) if s not in "\n".join(cl) and s not in rec_olds
                and not any(s in r.get("old", "") or r.get("old", "") in s for r in recs if r.get("old"))]
        for s in lost:
            alarms.append(f"[C 整句消失且无记录] 约 L{start}: {s[:70]}")

    print(f"file={a.file} base={a.base} 改动块={len(changed)} 记录={len(recs)}（有效 {len(live)}） 报警={len(alarms)}")
    for x in alarms:
        print(" ", x)
    sys.exit(1 if alarms else 0)


if __name__ == "__main__":
    main()
