# Reader-E 项目计划

状态：**2026-12-12 已搭好框架，等 User 推送 E 轮专家意见后启动。**

## 一、这轮是什么

Reader-E 是继 Reader-D 之后的又一轮外部专家意见审校，流程和做法与 D 一致：逐条读懂专家意见，独立判断采纳、部分采纳或否决，按章改书，跨章事项入队，拿不准的记待决。User 预计 E 的意见量明显少于 D。

User 2026-12-12 的整体判断：离定稿还需要两三个像 D 这样的循环，再加一次全书跨章节审阅（目前都是单章审阅）。E 是其中一个循环，跨章节审阅不在 E 的范围内，除非 User 另定。

## 二、轻装原则

- **E 只带现行规则，不带 D 的过程史。** 现行流程写在 `workflow-e.md`，自成一体；遇到 D 的旧条文，以 `workflow-e.md` 为准。
- **规范与词表照用，不重构。** User 2026-12-12 定不做阶段四，现行 `reader-workflow.md`、`reader-style-guide.md`、`revision-guide.md`、`glossary-final.csv` 可用。E 中的修改照旧增量写入这几份文件，标明 `reader-e`。
- **D 的定案继续有效。** P-001～P-062 存于 `pending-items.md`（只读档案），不重开；E 的新待决记在 `pending-items-e.md`，编号从 P-063 接续，永不复用。
- **冻结基线换新。** E 以 Reader-D 结束时的书稿为基线（git 标签 `reader-d-final`），D 的各种白名单不再需要；E 的放行登记写入新的 `tools/latin-allow-e.json`、`tools/frozen-allow-e.json`。

## 三、文件一览

| 用途 | E 用哪份 | 说明 |
|---|---|---|
| 项目计划 | `PROJECT-PLAN-E.md` | 新建（本文件） |
| 流程细则 | `workflow-e.md` | 新建；由 workflow-d 的现行规则整理而来 |
| 对话记录 | `chatlog-E.md` | 新建；格式同 chatlog-D |
| 跨章队列 | `queue-e.md` | 新建；接收 D 结转的 5 项，编号 Q-E-001 起 |
| 待决 | `pending-items-e.md` | 新建；P-063 起 |
| 台账 | `ledger-e.csv` | 新建；列与 ledger-d 相同，现在只有表头 |
| 专家意见 | `sources/reader-e-experts/` | 新建；留空，等 User 推送 |
| 轮次档案 | `rounds/reader-e/` | 新建 |
| 冻结放行 | `tools/latin-allow-e.json`、`tools/frozen-allow-e.json` | 新建；后者只带 D 定的「说话人标签解冻」一条 |
| 规范与词表 | `reader-workflow.md`、`reader-style-guide.md`、`revision-guide.md`、`glossary-final.csv` | 复用 |
| D 定案档案 | `pending-items.md`（P-001～P-062） | 复用，只读 |
| 工具 | `tools/` 下全部脚本 | 复用；`frozen_check.py` 加了 `--frozen-allow`，`reader_d_items.py`、`reader_d_review.py`、`reader_d_fold.py` 可用环境变量指向 E 的目录与台账（见 workflow-e 第九节） |
| Agent Duet 落笔辅助 | `BDCN/workspace/tools/duet/` | 新存入 BDCN；见该目录 README |
| 对勘源 | `BDCN/workspace/source/en/`、`BDCN/workspace/source/thai/` | 复用 |

## 四、阶段

1. **开工（专家意见到位后）**：读目录，弄清每位专家的文件格式（是否有编号和卡片类型），把工具适配到 E 的格式，定子批次表并写进本文件第五节，向 User 报一次总量。
2. **阶段一（视需要）**：只有专家意见里含规范／词表层面的需求时才做；做法同 D 阶段一，先出方案给 User 定，再改规范，不改书。
3. **阶段二**：按章子批次 E01、E02……，一章只在一个子批次里做完；最后 E-final 回扫 `queue-e.md`。
4. **阶段三**：集中处理阶段二积攒的待决与冻结修改，User 定后落实。

## 五、子批次表

（专家意见到位后填写。原则：按专家意见实际覆盖的章节分批，意见少的章可以合批；顺序默认按书序，User 另有安排时从其安排。）

## 六、交付与节奏（沿用 D 的 User 定案）

- 只推私有仓库 BDCN（`git push origin main`），始终不动公开仓库 true-dhamma.github.io，上传由 User 自己做。
- 每个子批次收批就推 BDCN；review HTML 放 `rounds/reader-e/stage-2/eNN/`，不在聊天里发，User 从仓库看。
- 不等 User 审完就接着做下一批；待决记进 `pending-items-e.md`，按推荐暂行，User 后补。
- 聊天里每批只报一两行，有待决另列。
