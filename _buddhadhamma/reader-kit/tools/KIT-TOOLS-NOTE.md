本目录只含文字与 Markdown 校验、定位、差异渲染工具。有意不收录任何图片生成、SVG 或位图处理脚本。完整检测口令见 `../reader-workflow.md` 第四节（不要再用 `bd-audit/tools/` 路径）。

- `check-kramdown.rb`：全书 kramdown 解析，0 警告，脚注 2120／2120。
- `frozen_check.py`：与某 git 基线比较冻结项；`--allow latin-allow.json`。
- `dom_skeleton.rb`：kramdown HTML 标签骨架，用于对比结构。
- `check_punctuation.py`：方引号门禁与分号计数（t19u）。包装脚本：`check_corner_quotes.py`、`check_semicolons.py`。
- `check_list_patterns.py`：列表词头与同一编号列表句式（t16u 起）。
- `wenyan_scan.py`：相对旧文是否新增文言标记（t34u 起不再标出「之」，RT34-1）。
- `latin-allow.json`：经批准的拉丁词改动白名单。
- `md_fuzzy_locator.py`、`render_review_diff.py`：只读定位与审阅 HTML 差异渲染。
