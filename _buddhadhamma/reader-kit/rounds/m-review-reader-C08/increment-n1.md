# C08 N1 增量清单

- 锁定应用遍已改行及必要上下文（±1，不含冻结标题）。
- 改动：**15 处**（不顺 15；FAC 9，PFW 6）。书稿在此遍后继续 N2。
- 开放待决：无
- 新增规范：无

主要修正：应用遍改写后的粘连或语序问题（PW L137 缺逗号；FC L229「充满信心地他拜访他」；FC L512 被动义「他们称为」；FC L559「借将此短语翻译」等），以及同句体例不统一（PW L364「被明确定义／定义为」）。

## 校验

- `check-kramdown.rb`：warnings 0；脚注 2120／2120。
- `frozen_check.py` 对照 `9255739`：violations 空；latin-allow 未增。
- `dom_skeleton.rb`：两章与基线相同。
- `wenyan_scan.py`：0 处。
- `check_list_patterns.py`：HEAD=35 MIX=6，与基线相同。
- `check_punctuation.py`：方引号 0；标点 delta=0。
- 正文与脚注对齐：FAC 34／34／34，PFW 25／25／25。
- 其他章节无改动。
