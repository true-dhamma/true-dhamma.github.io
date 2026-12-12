#!/usr/bin/env python3
"""Reader-D 人工落笔助手（workflow-d 17.6）。

只执行人逐条写好的替换，不生成、不推断任何改法。每条记录：
  {"ids":["sp2-ch04-010#1"],"old":"…","new":"…","reason":"…","th":"…","en":"…","norm":"…"}
规则：
  - old 必须在书中恰好出现 1 次，否则拒绝该条（不改书）。
  - 替换后打印新文所在整句及前后各约 60 字，供人复读。
  - 成功的条目追加进 applied.jsonl（自动编号 rec，记 pass、时间、行号）。
用法：reader_d_apply.py --file dependent-origination.md --log <applied.jsonl> --pass 应用遍 --prefix D05-A < recs.json
      （recs.json 是 JSON 数组；也可用 --dry 只检查唯一性不改书）
"""
from __future__ import annotations

import argparse
import datetime
import json
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parents[2]


def ctx(text: str, pos: int, length: int, pad: int = 60) -> str:
    a = max(0, text.rfind("\n", 0, pos) + 1, pos - pad)
    nl = text.find("\n", pos + length)
    b = min(len(text), nl if nl != -1 else len(text), pos + length + pad)
    return text[a:pos] + "【" + text[pos:pos + length] + "】" + text[pos + length:b]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True)
    ap.add_argument("--log", required=True)
    ap.add_argument("--pass", dest="pas", required=True)
    ap.add_argument("--prefix", required=True)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    path = BOOK / a.file
    text = path.read_text(encoding="utf-8")
    recs = json.load(sys.stdin)
    log = Path(a.log)
    log.parent.mkdir(parents=True, exist_ok=True)
    n0 = sum(1 for ln in log.read_text(encoding="utf-8").splitlines() if ln.strip()) if log.exists() else 0
    ok = 0
    for r in recs:
        old, new = r["old"], r["new"]
        c = text.count(old)
        if c != 1:
            print(f"✗ 拒绝（出现 {c} 次）：{old[:60]}")
            continue
        pos = text.index(old)
        line = text.count("\n", 0, pos) + 1
        if a.dry:
            print(f"· 可改 L{line}：{old[:60]}")
            continue
        text = text[:pos] + new + text[pos + len(old):]
        ok += 1
        rec = dict(r)
        rec.update(rec=f"{a.prefix}-{n0 + ok:03d}", file=a.file, pass_=a.pas, line=line,
                   time=datetime.datetime.now().isoformat(timespec="seconds"))
        rec["pass"] = rec.pop("pass_")
        with log.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(f"✓ {rec['rec']} L{line} {','.join(r.get('ids', []))}\n   {ctx(text, pos, len(new))}")
    if not a.dry and ok:
        path.write_text(text, encoding="utf-8")
    print(f"完成：{ok}/{len(recs)}")


if __name__ == "__main__":
    main()
