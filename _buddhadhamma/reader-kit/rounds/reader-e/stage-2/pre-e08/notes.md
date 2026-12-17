# pre-E08：落实 P-082～P-087 的决定

基线：reader-e-e07。User 2026-12-16 14:04Z 看完 E05～E07 后回复：P-083、P-084、P-085、P-087 按推荐；P-082 ①③按推荐，②批准改标题，但先调研 puñña／pāpa 对举的译法；P-086 交 Claude 斟酌。

## 改动（PE08-A-001～009，applied.jsonl）
- P-082②：业的法则章标题「善与恶，以及善法与不善法」→「福德与恶，以及善法与不善法」。
- P-082 调研连带：L385「远离善恶」「舍弃善恶」「超越善恶」依 TH 改「不染着于福与恶」「舍弃福与恶」「超越福与恶」；L387 依 TH 补《大义释》与「舍弃恶」。
- P-082③：VinṬ. 复注篇名 Paṭhamapaññatti 补 t（业的法则章脚注〔29〕，禅观章 L1492 同一拼写错一并改）。
- P-084：涅槃章标题改「人人皆可证得涅槃」。
- P-087：脚注〔82〕dilemma 62／54 改「第 62 难题」「第 54 难题」。
- P-086：脚注〔1〕改「译者注：即俗话所说的“无知是福”。」，去掉待删除标记。

## 调研结论（详见 pending-items-e.md P-082）
- 「恶行」「善行」「福行」「恶业」分别已是 duccarita、sucarita、puññābhisaṅkhāra、pāpa-kamma 的译名，不宜借来译 pāpa／puñña；pāpa 也不只指行为。
- 定：pāpa 仍作「恶」；与 puñña 对举作「福德与恶」，紧凑短语作「福与恶」。puñña 不作「善行」。词表 pāpa、puñña 两行已补（spec-changes.jsonl）。

## 检查
- frozen_check（基线 reader-d-final）：0 违例（两处标题记 frozen-allow headings，三处出处行记 latin-allow／frozen-allow refs，approved_by User 2026-12-16）。
- check-kramdown：脚注 2120，0 警告。三章行数不变。
- guard（基线 reader-e-e07）：无未记录改动，报警都是 B 类（同一记录文件跨章核对与同行二次修改）。
