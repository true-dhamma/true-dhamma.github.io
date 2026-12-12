# 阶段三 S3C：四个小项（Q-D-075、079、081、084）

都是 User 2026-12-12 已定的口径，书稿 8 条记录（S3C-A-001～008）。

- **Q-D-079（A）**：wise-reflection L1258 冻结 h3「思惟实相的视角」→「思惟真相的视角」。全书没有链接指向这个标题的锚点。frozen-allow headings 登记，revision-guide 第十五章定稿表同步。
- **Q-D-084**：faith-and-confidence 注 20 一处、path-factors-of-virtuous-conduct 注 48 五处「＝」改「 = 」（两条记录）。全书已无全角等号。
- **Q-D-075（A）**：the-buddhist-teachings-on-desire 注 2「SA II. 280」、awakened-beings 注 265「参见MA I. 151」（顺带补「参见」后的空格）、nibbana-supreme-peace 注 121「AA IV. 38」补点。frozen-allow refs 登记 3 条。
- **Q-D-081（B）**：path-factors-of-concentration「诸道支的和谐齐备」末段 AN 4.245 长引文补出处行。引用块内先加一行「>」，再加出处行，链接 `an-04-243-253-apattibhaya/#3-an-4245-学处功德经-sikkhānisaṃsasutta`。锚点按 AIPali 该页目录核对；同页 4.248、4.249 的锚点与书里已有链接一致。全书多段引文末用这种写法的有 47 处，不动上一行的硬换行。
  - frozen_check 原来只能放行删行（line_delete），这次新增 `line_insert`：按现稿行号与登记的整行原文逐字核对，相同才先去掉再比较。frozen-allow 登记两行。test_frozen_check 增一个负例（未登记的新增出处行要报错），20/20。

## 补做 Q-D-086 图号（S3C-A-009～022）

正文引用图时补图号，体例照第二章「如图 2.1“思与业”所示」：awakened-beings 5 处（图 7.1～7.5；L1122 原句漏「图」字，一并补上）、dependent-origination 4 处（图 4.1、4.2、4.3 与 4.4、4.6）、introduction-to-the-middle-way 2 处（图 12.1、12.2）、path-factors-of-wisdom L475「前面“正思惟”一节的图示」改为指明图 16.2（该图正是四梵住、四摄事与正思惟、正语、正业的对应）、wise-reflection 2 处（图 15.1、15.2）。第一、二、十六、十九章原已带号。图 4.5 正文未引用，不加引用句。wise-reflection L202 对图 2.2 的引称随 Q-D-085 定稿时改。

检查：frozen_check violations []；check-kramdown warning_count 0；test_frozen_check 20/20。
