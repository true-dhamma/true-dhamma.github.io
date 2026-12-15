#!/usr/bin/env python3
"""Look up VRI (Chaṭṭha Saṅgāyana) Pali text for collation. Read-only.

Data: VRI romanized XML from github.com/VipassanaTech/tipitaka-xml (folder romn, UTF-16), cloned to
td-dev shared/vri/data/raw/tipitaka-xml/romn (override with --root or env VRI_ROMN).
First use builds a plain-text cache next to it (vri-text/), one line per paragraph:
  <para-no>\t<PTS pages in this para, e.g. P1.0149 P1.0150>\t<text>

usage:
  vri_pali.py pts "M i 149-150"          # book citation form (D/M/S/A/Vin + roman vol + page[-page])
  vri_pali.py grep "imassa nirodhā" [--all] [--max 20]
                                          # search mūla texts (ṁ/ṃ and case ignored); --all adds aṭṭhakathā/ṭīkā
  vri_pali.py pts "S ii 65" --context 1   # also print 1 paragraph before/after
The book writes ṁ, VRI writes ṃ; both are accepted and output keeps VRI spelling.
"""
import argparse, glob, os, re, sys

# 2026-12-14 起默认用 td-dev 共用的 VRI 下载（shared/vri/tools/fetch_vri.sh 生成，UTF-16 原文）；旧的 BDCN 本地路径作后备。
_TD = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 6))
_SHARED = os.path.join(_TD, "shared", "vri", "data", "raw", "tipitaka-xml", "romn")
_OLD = os.path.join(_TD, "projects", "bdcn", "workspace", "source", "vri-tipitaka-xml", "romn")
DEF_ROOT = os.environ.get("VRI_ROMN", _SHARED if os.path.isdir(_SHARED) or not os.path.isdir(_OLD) else _OLD)
NIKAYA = {"D": "s01", "M": "s02", "S": "s03", "A": "s04", "Vin": "vin"}
ROMAN = {"i": 1, "ii": 2, "iii": 3, "iv": 4, "v": 5, "vi": 6}


def norm(s):
    return s.replace("ṁ", "ṃ").replace("Ṁ", "Ṃ").lower()


def cache_dir(root):
    d = os.path.join(os.path.dirname(root.rstrip("/")), "vri-text")
    os.makedirs(d, exist_ok=True)
    return d


def to_text(xml_path):
    t = open(xml_path, encoding="utf-16").read()
    t = re.sub(r"<note>.*?</note>", "", t, flags=re.S)
    out = []
    for m in re.finditer(r'<p rend="([^"]+)"(?: n="([^"]*)")?>(.*?)</p>', t, flags=re.S):
        rend, n, body = m.groups()
        pages = re.findall(r'<pb ed="P" n="([^"]+)"', body)
        body = re.sub(r'<pb [^>]*/>', "", body)
        body = re.sub(r"<[^>]+>", "", body)
        body = re.sub(r"\s+", " ", body).strip()
        if body:
            out.append(f"{n or ''}\t{' '.join('P' + p for p in pages)}\t[{rend}] {body}")
    return out


def load(root, name):
    cp = os.path.join(cache_dir(root), name.replace(".xml", ".txt"))
    src = os.path.join(root, name)
    if not os.path.exists(cp) or os.path.getmtime(cp) < os.path.getmtime(src):
        open(cp, "w", encoding="utf-8").write("\n".join(to_text(src)))
    return open(cp, encoding="utf-8").read().split("\n")


def files(root, prefix="", mula_only=True):
    fs = sorted(os.path.basename(f) for f in glob.glob(os.path.join(root, prefix + "*.xml")))
    return [f for f in fs if (".mul." in f) or not mula_only]


def cmd_pts(a):
    m = re.match(r"\s*(Vin|[DMSA])\.?\s+([ivx]+)\.?\s+(\d+)(?:\s*[-–]\s*(\d+))?", a.ref)
    if not m:
        sys.exit("格式：D/M/S/A/Vin + 罗马卷号 + 页码，例如 \"M i 149-150\"")
    nik, vol, p1, p2 = m.group(1), ROMAN[m.group(2)], int(m.group(3)), int(m.group(4) or m.group(3))
    if p2 < p1:  # "149-50" style
        p2 = int(str(p1)[: len(str(p1)) - len(str(p2))] + str(p2))
    want = {f"P{vol}.{p:04d}" for p in range(p1, p2 + 1)}
    hit = False
    for f in files(a.root, NIKAYA[nik]):
        L = load(a.root, f)
        idx = [i for i, l in enumerate(L) if want & set(l.split("\t")[1].split())]
        if not idx:
            continue
        # the page starts inside the paragraph that carries its marker; include the paragraph before the first marker
        lo, hi = max(0, idx[0] - 1 - a.context), min(len(L), idx[-1] + 1 + a.context)
        # text of the last page runs until the paragraph carrying the next page's marker
        nxt = f"P{vol}.{p2 + 1:04d}"
        for j in range(idx[-1] + 1, min(len(L), idx[-1] + 30)):
            if nxt in L[j].split("\t")[1].split():
                hi = max(hi, j + 1 + a.context)
                break
        print(f"== {f}  ({a.ref} → {', '.join(sorted(want))})")
        for l in L[lo:hi]:
            n, pg, body = l.split("\t", 2)
            print(f"§{n} {('〔' + pg + '〕') if pg else ''} {body}\n")
        hit = True
    if not hit:
        print("未找到该 PTS 页（检查卷号；Khuddaka 各书请用 grep）")


def cmd_grep(a):
    q = norm(a.query)
    n = 0
    for f in files(a.root, "", mula_only=not a.all):
        last_pg = ""
        for l in load(a.root, f):
            para, pg, body = l.split("\t", 2)
            if pg:
                last_pg = pg.split()[-1]
            k = norm(body).find(q)
            if k >= 0:
                s = body[max(0, k - a.width): k + len(q) + a.width]
                print(f"{f} §{para} 〔{pg.split()[0] if pg else last_pg}〕 …{s}…")
                n += 1
                if n >= a.max:
                    print(f"（已达 --max {a.max}）")
                    return
    if not n:
        print("无结果")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=DEF_ROOT)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("pts"); p.add_argument("ref"); p.add_argument("--context", type=int, default=0)
    g = sp.add_parser("grep"); g.add_argument("query"); g.add_argument("--all", action="store_true")
    g.add_argument("--max", type=int, default=20); g.add_argument("--width", type=int, default=80)
    a = ap.parse_args()
    if not os.path.isdir(a.root):
        sys.exit(f"找不到 VRI 数据目录 {a.root}；先 git clone --depth 1 --filter=blob:none --sparse "
                 "https://github.com/VipassanaTech/tipitaka-xml.git 再 sparse-checkout set romn")
    {"pts": cmd_pts, "grep": cmd_grep}[a.cmd](a)


if __name__ == "__main__":
    main()
