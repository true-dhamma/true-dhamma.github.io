# t52u B15 N2 增量清单

- 分支 `m-review-reader-B15-t52u`，N2 范围锁定为 N1 改过的 6 处，不扩大。按四视角重读后 0 处改动（二次翻译腔 0，不顺 0）。N 校结束（N=2）。未改 B14 两章和 `happiness.md`。不改图片、SVG。不补译。不推送。不开 B16。
- 明细见 `applied-n2.json`（空）。

重读未再改：FAC L19、L56、L450；PFW L15、L343、L361。

### 待决

开放待决为空。

### 校验

- `check_punctuation`／`check_corner_quotes`：方引号 0；分号 7291 → 7291（delta 0）。
- `frozen_check.py` 对 `20b8ca5`：violations 空；changed 空（书稿未改）；脚注 2120／2120、AIPali 3300、内链 4325、硬换行 1540、列表项 2485。
- `check-kramdown.rb`：warnings 0；脚注引用／定义 2120／2120。
- `dom_skeleton.rb`：两章与 `20b8ca5` 骨架相同。
- `check_list_patterns.py`：HEAD=35 MIX=6，与基线相同。
- `wenyan_scan.py`：0 处。

