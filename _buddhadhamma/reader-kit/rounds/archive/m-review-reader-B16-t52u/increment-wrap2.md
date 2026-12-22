# t52u B16 再收束修正增量清单

- 分支 `m-review-reader-B16-t52u`，起点 `68dd167`（B16 上次收束与锁定校对交付尖）。这些再收束修正不是新待决。窄范围：只改点名的两句，以及为了让这两句读顺而必须动的同句周边。上次已接受的 8 处（L21、L23、L25、L246、L1124、L1155、L1552、L1798）未再改。轻度残留（L54、L81、L413、L475、L1114）未动。不把全章重新通读大改。未改 B15 两章、B14 两章和 `happiness.md`。不改图片、SVG。不补译。不改「思惟」（U+60DF）。L1339「邻里」未改。不推送。不开 B17。
- 再收束修正 2 处（2 行）：二次翻译腔 0，不顺 2。明细见 `applied-wrap2.json`（B16-W2-001～002）。

分类：

- 不顺 2：L1024 把悬空的「方面起着重要作用」提前，再分说两层；L1313 让「不同因缘」成为「产生」的主语。

点名 2 句均已改。

### 待决

不是新待决。开放待决仍为空。

### 校验

- `check_punctuation`／`check_corner_quotes`：方引号 0；分号 7287 → 7287（delta 0）。
- `frozen_check.py` 对 `68dd167`：violations 空；只改 `wise-reflection.md`；脚注 2120／2120、AIPali 3300、内链 4325、硬换行 1540、列表项 2485；latin-allow 未增。
- `check-kramdown.rb`：warnings 0；脚注引用／定义 2120／2120。
- `dom_skeleton.rb`：与 `68dd167` 骨架相同。
- `check_list_patterns.py`：HEAD=35 MIX=6，与基线相同。
- `wenyan_scan.py`：0 处。

