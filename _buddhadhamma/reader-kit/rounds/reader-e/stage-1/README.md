# Reader-E 阶段一：巴利用法

- `pali-proposal.html`：同一方案的暗色网页版（由 md 用 pandoc 生成，以 md 为准）。
- `pali-proposal.md`：方案稿（推荐方案 A、B／C 对比、与专家意见对照、17 个文件 32 个 test case、拟改规范条文草案）。
- 待决：`../../../pending-items-e.md` 的 P-063～P-066。
- 书稿改动：`../../../queue-e.md` 的 Q-E-006～Q-E-009，已于 2026-12-13 全书巴利一轮做完。
- `review-pali-pass.html`：全书巴利一轮的 diff 审阅（21 章 328 行，标 T 编号、P-068 复查、补巴利）。
- 检查脚本：`../../../tools/reader_e_pali_check.py`（REV 译义倒装、EQ 等号、DANG 悬空裸巴利、FN 脚注；`python3 reader-kit/tools/reader_e_pali_check.py [file] --json out.json`，在 _buddhadhamma 下运行）。

约束（已解除，P-063～P-069 已决）：User 定案前不改 revision-guide.md、reader-style-guide.md、glossary-final.csv，不改 43 个书稿 md，不改 latin-allow-e.json。阶段二在本方案定案后才开始（User 2026-12-13）。
