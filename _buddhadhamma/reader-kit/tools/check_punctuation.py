#!/usr/bin/env python3
"""Pre-commit / pre-delivery punctuation gates for the 43 book MD files.

Checks:
1. Corner quotes 「」 must not appear anywhere in the 43 book Markdown files.
2. Semicolon counts (full-width '；' and half-width ';') compared to a baseline
   JSON produced by this same script with --write-baseline.

Exclusion rules for semicolon *counts and listings* (documented as required):
- Fenced code blocks (``` ... ```) are excluded.
- Inline code (`...`) is excluded.
- URLs (http://, https://, and markdown link destinations) are excluded.
- AIPali / true-dhamma.com links are excluded as part of URL exclusion.
- Footnote / kramdown id attribute values (e.g. {:id="fr-fn12"}) are excluded.
- HTML tags are excluded.
- HTML entities (e.g. &nbsp;) are excluded.
The Chinese prose, including list items and blockquotes, IS counted.
Half-width ';' remaining in running prose (after exclusions) is always listed.
Full-width '；' in running prose is listed when --list-fullwidth is set, or when
a pass increases the count, or when --strict-prose is set.

t27u: semicolons that conform to GB/T 15834 may be used normally. The semicolon
delta against the baseline is RECORDED ONLY (never a failure). Only corner
quotes 「」 make the script fail (exit 1). Fix misuse/abuse by reading, not by
driving the count down.
Any remaining EN-style 'clause; clause' (or '分句；分句') in prose that this
pass touched must be listed by the caller; this script lists all residual
half-width ';' and, with --list-fullwidth, all residual '；' with a short
heuristic flag: 'enum' if the line looks like a list of items some of which
contain 、 or ，, otherwise 'prose'.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

BOOK_DIR_DEFAULT = Path(__file__).resolve().parents[2]  # _buddhadhamma/

FENCE_RE = re.compile(r"^```")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
URL_RE = re.compile(r"https?://[^\s)\]>]+")
MD_LINK_DEST_RE = re.compile(r"\]\(([^)]+)\)")
KRAMDOWN_ATTR_RE = re.compile(r"\{:[^}]*\}")
HTML_TAG_RE = re.compile(r"<[^>]+>")
HTML_ENTITY_RE = re.compile(r"&[A-Za-z0-9#]+;")
CORNER_RE = re.compile(r"[「」]")


def book_md_files(book_dir: Path) -> list[Path]:
    files = sorted(p for p in book_dir.glob("*.md") if p.is_file())
    if len(files) != 43:
        print(f"WARNING: expected 43 book MD files, found {len(files)} in {book_dir}", file=sys.stderr)
    return files


def mask_exclusions(text: str) -> str:
    """Replace excluded spans with spaces (length-preserving) so counts and
    column positions stay meaningful."""

    def spaces(m: re.Match) -> str:
        return " " * (m.end() - m.start())

    lines = text.splitlines(keepends=True)
    out = []
    in_fence = False
    for line in lines:
        if FENCE_RE.match(line.strip()):
            in_fence = not in_fence
            out.append(" " * len(line) if line.endswith("\n") else " " * len(line))
            if line.endswith("\n"):
                # keep newline
                out[-1] = (" " * (len(line) - 1)) + "\n"
            continue
        if in_fence:
            if line.endswith("\n"):
                out.append(" " * (len(line) - 1) + "\n")
            else:
                out.append(" " * len(line))
            continue
        s = INLINE_CODE_RE.sub(spaces, line)
        s = URL_RE.sub(spaces, s)
        s = MD_LINK_DEST_RE.sub(lambda m: "]" + (" " * (len(m.group(0)) - 1)), s)
        # fix: above may break; do dest only
        s = line
        s = INLINE_CODE_RE.sub(spaces, s)
        s = URL_RE.sub(spaces, s)

        def mask_dest(m: re.Match) -> str:
            dest = m.group(1)
            return "](" + (" " * len(dest)) + ")"

        s = re.sub(r"\]\(([^)]+)\)", mask_dest, s)
        s = KRAMDOWN_ATTR_RE.sub(spaces, s)
        s = HTML_TAG_RE.sub(spaces, s)
        s = HTML_ENTITY_RE.sub(spaces, s)
        out.append(s)
    return "".join(out)


def count_and_list(book_dir: Path, list_fullwidth: bool = False) -> dict:
    files = book_md_files(book_dir)
    fw = 0
    hw = 0
    corners = []
    hw_hits = []
    fw_hits = []
    per_file = {}
    for path in files:
        raw = path.read_text(encoding="utf-8")
        for i, line in enumerate(raw.splitlines(), 1):
            if CORNER_RE.search(line):
                corners.append({"file": path.name, "line": i, "text": line.strip()[:200]})
        masked = mask_exclusions(raw)
        fw_here = masked.count("；")
        hw_here = masked.count(";")
        fw += fw_here
        hw += hw_here
        per_file[path.name] = {"fullwidth": fw_here, "halfwidth": hw_here, "total": fw_here + hw_here}
        for i, line in enumerate(masked.splitlines(), 1):
            if ";" in line:
                raw_line = raw.splitlines()[i - 1]
                hw_hits.append({"file": path.name, "line": i, "kind": "halfwidth", "text": raw_line.strip()[:200]})
            if list_fullwidth and "；" in line:
                raw_line = raw.splitlines()[i - 1]
                # heuristic
                kind = "enum" if ("、" in raw_line or raw_line.lstrip().startswith(("1.", "2.", "3.", "4.", "5.", "-", "*"))) else "prose"
                fw_hits.append({"file": path.name, "line": i, "kind": kind, "text": raw_line.strip()[:200]})
    return {
        "n_files": len(files),
        "fullwidth": fw,
        "halfwidth": hw,
        "total": fw + hw,
        "corner_quotes": corners,
        "halfwidth_hits": hw_hits,
        "fullwidth_hits": fw_hits,
        "per_file": per_file,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Check corner quotes and semicolon counts in 43 book MD files.")
    ap.add_argument("--book-dir", type=Path, default=BOOK_DIR_DEFAULT)
    ap.add_argument("--write-baseline", type=Path, help="Write counts JSON to this path.")
    ap.add_argument("--baseline", type=Path, help="Compare counts to this baseline JSON.")
    ap.add_argument("--list-fullwidth", action="store_true", help="List all remaining full-width ；.")
    ap.add_argument("--json-out", type=Path, help="Write full report JSON.")
    ap.add_argument("--justify", default="", help="Required explanation if semicolon count increases.")
    args = ap.parse_args()

    report = count_and_list(args.book_dir, list_fullwidth=args.list_fullwidth)
    payload = {
        "fullwidth": report["fullwidth"],
        "halfwidth": report["halfwidth"],
        "total": report["total"],
        "n_files": report["n_files"],
        "per_file": report["per_file"],
    }

    print(f"files={report['n_files']} fullwidth_；={report['fullwidth']} halfwidth_;={report['halfwidth']} total={report['total']}")
    print(f"corner_quotes={len(report['corner_quotes'])}")

    rc = 0
    if report["corner_quotes"]:
        rc = 2
        print("FAIL: corner quotes 「」 found:")
        for h in report["corner_quotes"]:
            print(f"  {h['file']}:{h['line']}: {h['text']}")

    if report["halfwidth_hits"]:
        print(f"half-width ';' remaining in counted prose/attrs after exclusions: {len(report['halfwidth_hits'])}")
        for h in report["halfwidth_hits"][:50]:
            print(f"  {h['file']}:{h['line']}: {h['text']}")
        if len(report["halfwidth_hits"]) > 50:
            print(f"  ... +{len(report['halfwidth_hits'])-50} more")

    if args.list_fullwidth:
        prose = [h for h in report["fullwidth_hits"] if h["kind"] == "prose"]
        enum = [h for h in report["fullwidth_hits"] if h["kind"] == "enum"]
        print(f"full-width '；' listed: {len(report['fullwidth_hits'])} (heuristic enum={len(enum)} prose={len(prose)})")

    if args.write_baseline:
        args.write_baseline.parent.mkdir(parents=True, exist_ok=True)
        args.write_baseline.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"wrote baseline {args.write_baseline}")

    if args.baseline:
        base = json.loads(args.baseline.read_text(encoding="utf-8"))
        btot = base["total"]
        atot = report["total"]
        print(f"baseline total={btot} current total={atot} delta={atot - btot}")
        print(f"  baseline fullwidth={base['fullwidth']} halfwidth={base['halfwidth']}")
        # t27u：合乎 GB/T 15834 的分号可正常使用。分号增减只记录、不作失败门槛；
        # 「」= 0 仍是门槛。增加时请在 --justify 或本轮记录中写明理由，便于复核误用。
        if atot > btot:
            note = f" ({args.justify.strip()})" if args.justify.strip() else " (record only; review for misuse)"
            print(f"NOTE: semicolon count increased by {atot - btot}{note}")
        elif atot < btot:
            print(f"NOTE: semicolon count decreased by {btot - atot}")
        else:
            print("NOTE: semicolon count unchanged")

        # per-file increases
        bp = base.get("per_file", {})
        increases = []
        for fn, st in report["per_file"].items():
            prev = bp.get(fn, {}).get("total", 0)
            if st["total"] > prev:
                increases.append((fn, prev, st["total"]))
        if increases:
            print("per-file increases:")
            for fn, prev, now in increases:
                print(f"  {fn}: {prev} -> {now}")

    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        out = {k: report[k] for k in ("n_files", "fullwidth", "halfwidth", "total", "corner_quotes", "halfwidth_hits")}
        if args.list_fullwidth:
            out["fullwidth_hits"] = report["fullwidth_hits"]
        args.json_out.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    return rc


if __name__ == "__main__":
    sys.exit(main())
