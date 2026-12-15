# Reader-E 轮次档案

- `stage-1/`：仅当专家意见含规范／词表需求时才建（见 `workflow-e.md` 第四节）。
- `stage-2/eNN/`：每个子批次一个目录，放 `atoms.json`、`dispositions.tsv`、`applied.jsonl`、`notes.md` 和 review HTML。
- `stage-3/`：阶段三待决落实。

冻结校验基线：git 标签 `reader-d-final`（指向原 BDCN 提交 `ad67a3a` 里 `true-dhamma.github.io/` 的目录树 `05c3405`，即 Reader-D 结束时的书稿）。标签只在本地，重建命令：`git tag reader-d-final ad67a3a:true-dhamma.github.io`。
