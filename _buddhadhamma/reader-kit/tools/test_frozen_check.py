#!/usr/bin/env python3
"""Negative tests for the project-level freeze guard (frozen_check.py). Read-only toward the real repo.

Checks out <base> into a temporary git worktree, injects ONE fault at a time into a copy of the book,
runs frozen_check.py against <base>, and expects: faults -> exit 1 naming the right metric;
harmless Chinese-only edits and registered (frozen-allow) changes -> exit 0.

usage (from repo root): python3 _buddhadhamma/reader-kit/tools/test_frozen_check.py [base=f38670f]
"""
import json, os, re, shutil, subprocess, sys, tempfile

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
TOOLS = os.path.dirname(os.path.abspath(__file__))
BASE = sys.argv[1] if len(sys.argv) > 1 else "f38670f"
F = "_buddhadhamma/dependent-origination.md"


def git(*a, cwd=REPO):
    return subprocess.run(["git", "-c", f"safe.directory=*", "-C", cwd, *a], capture_output=True, text=True)


def sub1(t, pat, rep, regex=False):
    n = len(re.findall(pat, t)) if regex else t.count(pat)
    assert n >= 1, f"pattern not in base: {pat}"
    return re.sub(pat, rep, t, count=1) if regex else t.replace(pat, rep, 1)


CASES = [  # (name, expected metric or None for pass, mutate(text)->text)
    ("AIPali 链接锚点改动", "urls", lambda t: sub1(t, "#1-an-101-", "#1-an-102-")),
    ("经号数字 MN 24→MN 25（链接文字）", "refs", lambda t: sub1(t, "[MN 24 / M i 149-150]", "[MN 25 / M i 149-150]")),
    ("PTS 页码 149→194", "refs", lambda t: sub1(t, "[MN 24 / M i 149-150]", "[MN 24 / M i 194-150]")),
    ("正文经号 Vism. 517→571", "refs", lambda t: sub1(t, "Vism. 517-586", "Vism. 571-586")),
    ("巴利变音 ā→a", "latin_per_line", lambda t: sub1(t, "majjhena-dhammadesanā", "majjhena-dhammadesana")),
    ("删一个脚注定义锚", "fn_def", lambda t: sub1(t, '{:id="fn-fn84"}', "", ) if '{:id="fn-fn84"}' in t else sub1(t, r'id="fn-fn84"', 'id="fn-fnX"')),
    ("脚注引用锚改号", "fn_ref", lambda t: sub1(t, 'id="fr-fn84"', 'id="fr-fn84x"')),
    ("未登记的标题改动", "headings", lambda t: sub1(t, "\n## 缘起的意义", "\n## 缘起之意义")),
    ("合并两段（删空行）", "blank_lines", lambda t: sub1(t, "\n\n中道教法描述了这两个过程", "\n中道教法描述了这两个过程")),
    ("图片 alt 改动", "images", lambda t: sub1(t, "厌离、离欲，达到解脱与烦恼", "厌离、离贪，达到解脱与烦恼")),
    ("列表符号改动", "list_markers", lambda t: sub1(t, r"\n\*   ", "\n-   ", regex=True)),
    ("front matter 改动", "frontmatter", lambda t: re.sub(r"^(---\n.*?title: *)", r"\1X", t, count=1, flags=re.S)),
    ("纯中文润色（应通过）", None, lambda t: sub1(t, "中道教法描述了这两个过程", "中道教法说明了这两个过程")),
    ("已登记的标题解冻（应通过）", None, lambda t: sub1(t, "\n## 缘起与中道教法\n", "\n## 缘起与中道法义\n")),
    ("有序列表编号改动、宽度不变（已登记 list_renumber，应通过）", None, lambda t: sub1(t, "\n2.  从人的生死", "\n3.  从人的生死")),
    ("未登记的整行删除", "lines", lambda t: re.sub(r"\n[^\n]*中道教法描述了这两个过程[^\n]*", "", t, count=1)),
    ("有序列表编号改动且宽度变了", "list_markers", lambda t: sub1(t, "\n2.  从人的生死", "\n2. 从人的生死")),
    ("说话人标签改称呼（已登记 speaker_unfreeze，应通过）", None, lambda t: sub1(t, "〔阿难：〕", "〔尊者阿难：〕")),
    ("删去说话人标签", "speaker", lambda t: sub1(t, "〔阿难：〕", "")),
    ("未登记的新增整行（出处行）", "lines", lambda t: sub1(t, "\n\n中道教法描述了这两个过程", "\n\n> [MN 1 / M i 1](https://aipali.true-dhamma.com/x)\n\n中道教法描述了这两个过程")),
]


def main():
    tmp = tempfile.mkdtemp(prefix="fc-test-")
    wt = os.path.join(tmp, "wt")
    r = git("worktree", "add", "--detach", wt, BASE)
    if r.returncode:
        print(r.stderr); return 2
    try:
        orig = open(os.path.join(wt, F), encoding="utf-8").read()
        fail = 0
        for name, want, mut in CASES:
            open(os.path.join(wt, F), "w", encoding="utf-8").write(mut(orig))
            p = subprocess.run([sys.executable, os.path.join(TOOLS, "frozen_check.py"), wt, BASE,
                                "--allow", os.path.join(TOOLS, "latin-allow.json")],
                               capture_output=True, text=True, env={**os.environ, "GIT_CONFIG_COUNT": "1",
                               "GIT_CONFIG_KEY_0": "safe.directory", "GIT_CONFIG_VALUE_0": "*"})
            try:
                out = json.loads(p.stdout)
            except Exception:
                print(f"✗ {name}: frozen_check crashed\n{p.stderr[-500:]}"); fail += 1; continue
            kinds = {v[1] for v in out["violations"]}
            ok = (p.returncode == 0 and not kinds) if want is None else (p.returncode == 1 and want in kinds)
            print(f"{'✓' if ok else '✗'} {name}: exit={p.returncode} 报 {sorted(kinds) or '无'}")
            fail += not ok
        open(os.path.join(wt, F), "w", encoding="utf-8").write(orig)
        print(f"\n{len(CASES) - fail}/{len(CASES)} 通过")
        return 1 if fail else 0
    finally:
        git("worktree", "remove", "--force", wt)
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
