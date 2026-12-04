# t52u B14 N1 增量清单

- 分支 `m-review-reader-B14-t52u`，起点 `f450675`（应用遍 40 处）。
- 范围：锁定应用遍改过的 40 处及其所在段落；四视角复核。不扩到未改段落，不补译。
- 7 处改动（二次翻译腔 1，不顺 6）。明细见 `applied-n1.json`（B14-N1-001～007）。
- 二次翻译腔 1：IM L725「重要的是要强调……的重要性」。
- 不顺 6：IM L13「对佛法教义理解」；L59「尽量提高」；L129 同段首句英语词序；L240「佛法中整个」；L499「关系到或呼吁」；VF L597 前置定语叠床。
- 其余应用遍改句复核后保持。无新的开放待决。

### 校验

- `check_punctuation`／`check_corner_quotes`：方引号 0；分号 7294 → 7294（delta 0）。
- `frozen_check.py` 对 `f450675`：violations 空；脚注 2120／2120、AIPali 3300、内链 4325、硬换行 1540、列表项 2485；latin-allow 未增；speaker 无新增或减少。R027 无新变化。
- `check-kramdown.rb`：warnings 0；脚注引用／定义 2120／2120。
- `dom_skeleton.rb`：两章与应用遍骨架相同。
- `check_list_patterns.py`：HEAD=35 MIX=6，与应用遍相同。
- `wenyan_scan.py`：0 处。
