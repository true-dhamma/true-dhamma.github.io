# t52u B16 N2 增量清单

- 分支 `m-review-reader-B16-t52u`，N2 范围锁定为 N1 改过的 3 处，不扩大。按四视角重读后 0 处改动（二次翻译腔 0，不顺 0）。N 校结束（N=2）。未改书稿、B15 与 B14 两章和 `happiness.md`。不改图片、SVG。不补译。不改「思惟」用字。不推送。不开 B17。
- 明细见 `applied-n2.json`（空）。

重读未再改：L65、L1114、L1151。

### 待决

开放待决为空。

### 校验

- `check_punctuation`／`check_corner_quotes`：方引号 0；分号 7286 → 7286（delta 0）。
- `frozen_check.py` 对 `672502a`：violations 空；changed 空（书稿未改）；脚注 2120／2120、AIPali 3300、内链 4325、硬换行 1540、列表项 2485。
- `check-kramdown.rb`：warnings 0；脚注引用／定义 2120／2120。
- `dom_skeleton.rb`：与 `672502a` 骨架相同。
- `check_list_patterns.py`：HEAD=35 MIX=6，与基线相同。
- `wenyan_scan.py`：0 处。

