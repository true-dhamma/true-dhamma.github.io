# t52u B15 N1 增量清单

- 分支 `m-review-reader-B15-t52u`，N1 范围锁定为应用遍改过的 22 处，不扩大到未改段落。未改 B14 两章和 `happiness.md`。不改图片、SVG。不补译。经文引文不因润色改经文用语。不推送。
- N1 6 处（6 行）：二次翻译腔 1，不顺 5。明细见 `applied-n1.json`（B15-N1-001～006）。

分类：

- 二次翻译腔 1：FAC L450 句首「由于……并且……」仍是 Because…and when… 的悬挂结构，改为「信心非常重要，而且运用得当、正确时……」。
- 不顺 5：FAC L19 补「那些」；L56 同句「诉诸他人相信……威胁不信者以惩罚的方法」改为「靠劝人相信……或以惩罚威胁不信者的做法」；PFW L15 去掉冒号后重复的「人们」；L343「这些后来的思惟」改为「这些思惟进而」；L361「特别是，这指的是相反的品质」改为「尤其是指相反的品质」。

应用遍其余 16 处本轮重读后未再改。

### 待决

开放待决为空。

### 校验

- `check_punctuation`／`check_corner_quotes`：方引号 0；分号 7291 → 7291（delta 0）。
- `frozen_check.py` 对 `1d544bd`：violations 空；只改 `faith-and-confidence.md`、`path-factors-of-wisdom.md`；脚注 2120／2120、AIPali 3300、内链 4325、硬换行 1540、列表项 2485；latin-allow 未增。
- `check-kramdown.rb`：warnings 0；脚注引用／定义 2120／2120。
- `dom_skeleton.rb`：两章与 `1d544bd` 骨架相同。
- `check_list_patterns.py`：HEAD=35 MIX=6，与基线相同。
- `wenyan_scan.py`：0 处。

