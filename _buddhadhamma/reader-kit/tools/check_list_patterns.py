#!/usr/bin/env python3
"""Scan Markdown list heads and same-list sentence patterns.

Flags:
  HEAD  list item starts as 概念（pali），…： or 概念（pali），即…
  MIX   same numbered list mixes 概念（pali）：定义 and full sentences
"""
import re, sys
from pathlib import Path

LP = "（"; RP = "）"; COL = "："
PALI = r"[A-Za-z\u00C0-\u024F\u1E00-\u1EFF\-][A-Za-z\u00C0-\u024F\u1E00-\u1EFF\- ]{1,60}"
ITEM = re.compile(r"^(?P<indent>\s*(?:>\s*)?)(?P<mark>(?:\d+\.|[-*+]))\s+(?P<body>.*)$")
excluded = "^" + LP + "(:" + COL   # chars not allowed at start of term
HEAD_BAD = re.compile("^(?P<term>[" + excluded + "]{1,40}" + LP + PALI + RP + ")，(?P<rest>.*)$")
TERM_COLON = re.compile("^[" + excluded + "]{1,40}" + LP + PALI + RP + COL)
TERM_ONLY = re.compile("^[" + excluded + "]{1,40}" + LP + PALI + RP + "。?$")

def classify(body):
    s = body.strip()
    if TERM_COLON.match(s):
        return "term_colon"
    if re.match("^[" + excluded + "]{1,30}" + COL, s) and "。" not in s.split(COL, 1)[0]:
        return "term_colon"
    if TERM_ONLY.match(s) or re.match("^[" + excluded + "。]{1,20}。$", s):
        return "term_only"
    return "sentence"

def is_book_md(p):
    return p.suffix == ".md" and "reader-kit" not in p.parts

def scan_file(path):
    lines = path.read_text().splitlines()
    out = []
    group = []
    def flush():
        nonlocal group
        if len(group) >= 2:
            kinds = {k for *_, k in group if k != "term_only"}
            if "term_colon" in kinds and "sentence" in kinds:
                locs = ", ".join(f"{i}:{k}" for i, _, _, k in group)
                out.append(("MIX", path.name, group[0][0], locs))
        group = []
    for i, l in enumerate(lines, 1):
        m = ITEM.match(l)
        if not m:
            flush(); continue
        body = m.group("body")
        hm = HEAD_BAD.match(body)
        if hm:
            rest = hm.group("rest")
            if rest.startswith("即") or COL in rest or ":" in rest:
                out.append(("HEAD", path.name, i, body[:180]))
        kind = classify(body)
        if re.match(r"\d+\.$", m.group("mark")):
            group.append((i, m.group("mark"), body, kind))
        else:
            flush()
    flush()
    return out

def main(argv):
    args = argv[1:] or ["/workspace/true-dhamma/_buddhadhamma"]
    files = []
    for a in args:
        p = Path(a)
        if p.is_dir():
            files += sorted(x for x in p.rglob("*.md") if is_book_md(x))
        elif p.is_file():
            files.append(p)
    n = {"HEAD": 0, "MIX": 0}
    for f in files:
        for typ, fn, i, msg in scan_file(f):
            print(f"{typ} {fn}:{i}: {msg}")
            n[typ] = n.get(typ, 0) + 1
    print(f"# HEAD={n['HEAD']} MIX={n['MIX']} files={len(files)}")

if __name__ == "__main__":
    main(sys.argv)
