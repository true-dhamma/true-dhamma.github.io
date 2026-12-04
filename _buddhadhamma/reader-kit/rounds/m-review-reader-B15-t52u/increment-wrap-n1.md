# t52u B15 收束修正锁定校对增量清单

- 分支 `m-review-reader-B15-t52u`，锁定校对范围锁定为收束修正改过的 9 处，不扩大。按四视角重读后 0 处改动（二次翻译腔 0，不顺 0）。锁定校对结束（N=1）。未改书稿、B14 两章和 `happiness.md`。不改图片、SVG。不补译。不改「思惟」用字。不推送。不开 B16。不是新待决。
- 明细见 `applied-wrap-n1.json`（空）。

重读未再改：FAC L19、L81、L100、L454、L518、L550；PFW L13、L189、L343。括注限定仍在；L13 不补译泰文独有内容；L343 仍用「思惟」（U+60DF）。

### 待决

不是新待决。开放待决仍为空。

### 校验

- `check_punctuation`／`check_corner_quotes`：方引号 0；分号 7291 → 7291（delta 0）。
- `frozen_check.py` 对 `3be74b9`：violations 空；changed 空（书稿未改）；脚注 2120／2120、AIPali 3300、内链 4325、硬换行 1540、列表项 2485。
- `check-kramdown.rb`：warnings 0；脚注引用／定义 2120／2120。
- `dom_skeleton.rb`：两章与 `3be74b9` 骨架相同。
- `check_list_patterns.py`：HEAD=35 MIX=6，与基线相同。
- `wenyan_scan.py`：0 处。

