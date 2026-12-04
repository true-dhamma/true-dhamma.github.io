# t52u B15 收束修正增量清单

- 分支 `m-review-reader-B15-t52u`，起点 `1b64482`（B15 应用遍与 N 校交付尖）。这些是收束修正，不是新待决。窄范围：只改点名的句子，以及改这些句时同一句里必须贴着改的连接。不把两章重新通读大改。未改 B14 已定的 `introduction-to-the-middle-way.md`、`virtuous-friendship.md`，未改 `happiness.md`。不改图片、SVG。不补译。经文引文不因润色改经文用语。不改「思惟」（U+60DF）用字。不推送。不开 B16。
- 收束修正 9 处（9 行）：二次翻译腔 3，不顺 6。明细见 `applied-wrap.json`（B15-W-001～009）。

分类：

- 二次翻译腔 3：FAC L19「合理可达的真相」；PFW L343「爆发为」且「这些」范围不清；FAC L550「是……如何……的一个例子」。
- 不顺 6：FAC L81 括注叠「的」；PFW L13 引号把法则说成施事者，且「造作……因缘」偏硬；漏网 FAC L100 定语缠绕、L454「带来……没有烦躁」、L518 定语过长、PFW L189「介绍他接触」缺「给」。

点名句均已改，无一处经四视角后维持原句。

### 待决

不是新待决。开放待决仍为空。

### 校验

- `check_punctuation`／`check_corner_quotes`：方引号 0；分号 7291 → 7291（delta 0）。
- `frozen_check.py` 对 `1b64482`：violations 空；只改 `faith-and-confidence.md`、`path-factors-of-wisdom.md`；脚注 2120／2120、AIPali 3300、内链 4325、硬换行 1540、列表项 2485；latin-allow 未增。
- `check-kramdown.rb`：warnings 0；脚注引用／定义 2120／2120。
- `dom_skeleton.rb`：两章与 `1b64482` 骨架相同。
- `check_list_patterns.py`：HEAD=35 MIX=6，与基线相同。
- `wenyan_scan.py`：0 处。

