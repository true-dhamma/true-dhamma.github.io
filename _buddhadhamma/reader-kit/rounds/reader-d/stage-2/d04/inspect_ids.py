#!/usr/bin/env python3
from pathlib import Path
import re, subprocess
print(subprocess.getoutput("git show 188cc38 --stat | head -20"))
print("==== ledger patch ====")
print(subprocess.getoutput("git show 188cc38 -- _buddhadhamma/reader-kit/ledger-d.csv | head -80"))
t=Path("_buddhadhamma/reader-kit/sources/reader-d-experts/专家1/three-characteristics.md").read_text()
print("==== expert1 ====")
for i,l in enumerate(t.splitlines(),1):
  if re.match(r"^(#{2,4} |\d+\. \*\*)", l):
    print(i, l[:110])