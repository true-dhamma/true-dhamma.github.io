#!/usr/bin/env python3
"""Reader-D batch statistics (workflow-d §14, §17.7). Counts only; every verdict comes from dispositions.tsv.

usage (from _buddhadhamma):
  python3 reader-kit/tools/reader_d_stats.py --dir reader-kit/rounds/reader-d/stage-2/d05 --file dependent-origination.md \
      --base f38670f --est sp2-ch04-001='《阿毗达摩》' ...
writes <dir>/stats.json. Atoms come from <dir>/atoms.json.
Dedup (§14.3): a unit whose 重复于 is set AND whose verdict class equals 采纳 is the same edit as its main
item -> leaves the denominator; same spot with a different outcome stays (counted separately).
"""
import argparse, collections, json, os, re, subprocess
from pathlib import Path

BOOK = Path(__file__).resolve().parents[2]
KIT = Path(__file__).resolve().parents[1]
CLS = {"认同并改": "采纳", "认同不改": "采纳", "部分认同并改": "部分", "否决": "否决"}
EST_PAT = {  # global-check cards: what to count in base vs now (regex)
    "《阿毗达摩》": "《阿毗达摩》",
    "“中文”（巴利）引号": r"“[^“”]{1,30}”（[A-Za-zāīūṁṅñṭḍṇḷ][^）]{0,80}）",
    "参见类后冒号": "(参见|对照|参阅|请参见|例如参见)：",
    "分号（；）": "；",
    "「思惟」": "思惟",
    "「佛教」": "佛教",
    # D06 起
    "「靠」「凭」": "[靠凭]",
    "参见类后冒号（含见于）": "(参见|对照|参阅|参照以下经文|请参见|另请参见|例如参见|参见例如|见于)：",
    "声称／实相／概念化／心识": "声称|实相|概念化|概念活动|心识",
    "靠／声称／实相／精神": "靠|声称|实相|精神",
    # D07 起
    "「寂灭」": "寂灭",
    "心识／精神成就": "心识|精神成就|精神事件|精神因素",
    "「声称」": "声称",
    "「实相」": "实相",
    # D08 起
    "「应供者」": "应供者",
    "有情主语「称为」": "(?<!被)称为",
    "凭／声称／实相／训练": "凭|声称|实相|训练",
    # D09 起
    "「果报」": "果报",
    "「神通」": "神通",
    "「成就」": "成就",
    "句号后附注括号": "。（参见附注",
    # D10 起
    "Indra／Brahmā 括注": "（(?:Indra|Brahmā|Sakka 或 Indra)）",
    "加持／声称／训练／精神": "加持|声称|训练|精神",
    # D11 起
    "参见类后冒号（含复注见／例如见）": "(参见|对照|参阅|请参见|另参见|并参见|例如参见|参见例如|复注见|例如见|更多解释参见)：|（对：",
    # D12 起
    "靠／藉": "靠|藉",
    "「信仰」": "信仰",
    "社会层面的乐": "社会层面的乐(?!趣)",
    "「训练」": "训练",
    "佛教教义／教义上": "佛教教义|教义上",
    "「戒律」": "戒律",
    "「精神」": "精神",
    "最高／最终目标、精神、训练": "最高目标|最终目标|精神|训练",
    "殊胜之人／诚实的人／贤智／贤善之人": "殊胜之人|诚实的人|贤智之人|贤善之人",
    # D19 起
    "「禅定」": "禅定",
    # D20 起
    "「痛苦」「苦难」": "痛苦|苦难",
    "精神问题／精神事务": "精神问题|精神事务|精神品质|精神生活",
    "精神／实相／声称／训练": "精神|实相|声称|训练",
}


def topic(c):
    """卡的主题：取专家原文卡头下「问题现状」一句的开头，取不到就用位置"""
    try:
        f, n = c["来源行"].rsplit(":", 1)
        src = (KIT / "sources" / os.environ.get("READER_EXPERTS_DIR", "reader-e-experts") / f).read_text(encoding="utf-8").split("\n")
        for l in src[int(n):int(n) + 4]:
            m = re.match(r"\*\s*\*\*问题现状\*\*[：:]\s*(.*)", l.strip())
            if m:
                t = re.sub(r"[`*]", "", m.group(1))
                return t[:40] + ("…" if len(t) > 40 else "")
    except Exception:
        pass
    return c["位置"]


def tally(ids, disp):
    c = collections.Counter(CLS[disp[i][1]] for i in ids)
    n = len(ids)
    return {"n": n, "采纳": c["采纳"], "部分": c["部分"], "否决": c["否决"],
            "有采纳率": round((c["采纳"] + c["部分"]) / n * 100, 1) if n else None,
            "全认同率": round(c["采纳"] / n * 100, 1) if n else None}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True); ap.add_argument("--file", required=True); ap.add_argument("--base", required=True)
    ap.add_argument("--est", nargs="*", default=[], help="card=对象 (对象 must be a key of EST_PAT)")
    a = ap.parse_args()
    d = Path(a.dir)
    atoms = json.loads((d / "atoms.json").read_text(encoding="utf-8"))
    haskids = {x["父卡"] for x in atoms if x["层级"] != "卡"}
    unit = {x["意见编号"]: x for x in atoms if x["层级"] != "卡" or x["意见编号"] not in haskids}
    card = {x["意见编号"]: x for x in atoms if x["层级"] == "卡"}
    disp = {}
    for l in (d / "dispositions.tsv").read_text(encoding="utf-8").split("\n")[1:]:
        if l.strip():
            f = (l.split("\t") + [""] * 5)[:5]
            disp[f[0]] = f
    missing = [i for i in unit if i not in disp]
    if missing:
        raise SystemExit(f"缺处置：{missing[:10]}")
    same = [i for i in unit if disp[i][4] and CLS[disp[i][1]] == "采纳"]
    diff = [i for i in unit if disp[i][4] and CLS[disp[i][1]] != "采纳"]
    den = [i for i in unit if i not in same]
    out = {"units": len(unit), "cards": len(card), "disposition_counts": dict(collections.Counter(disp[i][1] for i in unit))}
    out["total_raw"] = tally(list(unit), disp)
    t = tally(den, disp); t["同改法重复(出分母)"] = len(same); t["异改法同位置(留分母)"] = len(diff)
    t["低于80%"] = t["有采纳率"] < 80
    out["total_dedup_s14"] = t
    out["by_expert"] = {e: {"cards": sum(1 for c in card.values() if c["专家"] == e),
                            "raw": tally([i for i in unit if unit[i]["专家"] == e], disp),
                            "dedup_s14": tally([i for i in den if unit[i]["专家"] == e], disp)}
                        for e in sorted({u["专家"] for u in unit.values()})}
    out["by_type"] = {ty: {"cards": sum(1 for c in card.values() if c["类型"] == ty),
                           "dedup": tally([i for i in den if unit[i]["类型"] == ty], disp)}
                      for ty in sorted({u["类型"] for u in unit.values()})}
    base = subprocess.run(["git", "-c", f"safe.directory={BOOK.parent}", "-C", str(BOOK.parent), "show",
                           f"{a.base}:_buddhadhamma/{a.file}"], capture_output=True, text=True).stdout
    cur = (BOOK / a.file).read_text(encoding="utf-8")
    est = []
    for spec in a.est:
        cid, label = spec.split("=", 1)
        c = card[cid]; p = EST_PAT[label]
        b, n = len(re.findall(p, base)), len(re.findall(p, cur))
        est.append({"card": cid, "对象": label, "约出现": c["专家估算出现"], "预计应改": c["专家估算应改"],
                    "预计应留": c["专家估算应留"], "实际出现": b, "实际改": b - n, "实际留": n})
    # User 2026-12-15：全局核查卡的估算表在没给 --est 时是空的。凡卡上有专家估算、又没配检索式的，按子点自动补一行：
    # 出现＝专家列出的子点数，改＝该卡及其子点的改动记录数，留＝处置为认同不改／否决的子点数（「法」列写明按子点计）。
    done = {e["card"] for e in est}
    recs = [json.loads(l) for l in (d / "applied.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    for cid, c in card.items():
        if cid in done or not any(c[k] for k in ("专家估算出现", "专家估算应改", "专家估算应留")):
            continue
        kids = [x for x in atoms if x["父卡"] == cid]
        ids = {cid} | {x["意见编号"] for x in kids}
        nrec = len({r["rec"] for r in recs if ids & set(r["ids"])})
        keep = sum(1 for x in kids if disp.get(x["意见编号"], [""] * 2)[1] in ("认同不改", "否决"))
        est.append({"card": cid, "对象": topic(c), "约出现": c["专家估算出现"], "预计应改": c["专家估算应改"],
                    "预计应留": c["专家估算应留"], "实际出现": len(kids), "实际改": nrec, "实际留": keep, "法": "按子点计"})
    out["estimates"] = est
    (d / "stats.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("units", "disposition_counts", "total_dedup_s14")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
