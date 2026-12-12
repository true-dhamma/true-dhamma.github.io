#!/usr/bin/env python3
"""Read-only guard for applied*.json fragment mismatches. Does not modify manuscripts."""
from __future__ import annotations
import json
import sys
from pathlib import Path

SENT_END = "。！？；…"


def is_short_fragment(s: str) -> bool:
    s = (s or "").strip()
    if not s:
        return True
    if len(s) < 8 and not any(ch in s for ch in SENT_END):
        return True
    return False


def looks_orphan_period_comma(s: str) -> bool:
    return ("。" + "，") in s or "．，" in s or "。," in s


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: check_applied_sentence_guard.py applied.json ...", file=sys.stderr)
        return 2
    warns = 0
    for path in argv[1:]:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        items = data if isinstance(data, list) else data.get("items") or data.get("edits") or []
        for it in items:
            eid = it.get("id", "?")
            old, new = it.get("old", ""), it.get("new", "")
            reasons = []
            if is_short_fragment(old) or is_short_fragment(new):
                reasons.append("short-fragment")
            if looks_orphan_period_comma(new) or looks_orphan_period_comma(old):
                reasons.append("orphan-period-comma")
            if old and new and old[:4] != new[:4] and len(old) > 20 and len(new) < 20:
                reasons.append("long-old-short-new")
            if reasons:
                warns += 1
                print(f"WARN {path} {eid}: {','.join(reasons)}")
                print(f"  old: {old[:120]!r}")
                print(f"  new: {new[:120]!r}")
    print(f"SUMMARY warns={warns}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
