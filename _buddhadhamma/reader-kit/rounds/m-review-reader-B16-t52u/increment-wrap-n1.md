# t52u B16 收束修正锁定校对增量清单

- 分支 `m-review-reader-B16-t52u`，锁定校对范围锁定为收束修正改过的 8 处，不扩大。按四视角重读后 0 处改动（二次翻译腔 0，不顺 0）。锁定校对结束（N=1）。未改书稿、B15 与 B14 两章和 `happiness.md`。不改图片、SVG。不补译。不改「思惟」用字。L1339「邻里」未改。不推送。不开 B17。不是新待决。
- 明细见 `applied-wrap-n1.json`（空）。

重读未再改：L21、L23、L25、L246、L1124、L1155、L1552、L1798。L25 仍保留「记录资料」的态度，未写回「记录式地」；L1124 仍用「思惟」（U+60DF）。

### 待决

不是新待决。开放待决仍为空。

### 校验

- `check_punctuation`／`check_corner_quotes`：方引号 0；分号 7287 → 7287（delta 0）。
- `frozen_check.py` 对 `8d0cac2`：violations 空；changed 空（书稿未改）；脚注 2120／2120、AIPali 3300、内链 4325、硬换行 1540、列表项 2485。
- `check-kramdown.rb`：warnings 0；脚注引用／定义 2120／2120。
- `dom_skeleton.rb`：与 `8d0cac2` 骨架相同。
- `check_list_patterns.py`：HEAD=35 MIX=6，与基线相同。
- `wenyan_scan.py`：0 处。

