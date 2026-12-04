# t52u B16 N1 增量清单

- 分支 `m-review-reader-B16-t52u`，N1 范围锁定为应用遍改过的 31 处，不扩大。未改 B15、B14 两章和 `happiness.md`。不改图片、SVG。不补译。不改「思惟」用字。不推送。
- N1 3 处（3 行）：二次翻译腔 0，不顺 3。明细见 `applied-n1.json`（B16-N1-001～003）。

分类：

- 不顺 3：L65「过平衡的生活」改为「过一种平衡的生活」；L1114「涉及的另一个人」改为「另一方」；L1151「这对于日常修行的阶段是如此」改为「日常修行的阶段也是如此」。

应用遍其余 28 处本轮重读后未再改。

### 待决

开放待决为空。

### 校验

- `check_punctuation`／`check_corner_quotes`：方引号 0；分号 7286 → 7286（delta 0）。
- `frozen_check.py` 对 `67ddaba`：violations 空；只改 `wise-reflection.md`；脚注 2120／2120、AIPali 3300、内链 4325、硬换行 1540、列表项 2485。
- `check-kramdown.rb`：warnings 0；脚注引用／定义 2120／2120。
- `dom_skeleton.rb`：与 `67ddaba` 骨架相同。
- `check_list_patterns.py`：HEAD=35 MIX=6，与基线相同。
- `wenyan_scan.py`：0 处。

