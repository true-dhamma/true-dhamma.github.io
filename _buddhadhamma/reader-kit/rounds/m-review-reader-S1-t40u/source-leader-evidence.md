# 出处引导词复核证据（t40u S1）

资料：英文 `/workspace/bd-package/al_*.txt`（E 行为英文），书稿 `_buddhadhamma/*.md`（基线 c59d219）。脚本：本目录 `leader_align.py`（按章、按脚注编号把现书稿脚注与英文脚注 FN 对齐，统计同一脚注中中文引导词与英文引导词的共现）。共现是脚注级，不是逐词对齐；结论另经逐处抽查。

## 一、计数

英文资料包：vide 0；cf. 76、Cf. 31；See also 44、see also 18；See: 156；See 448、see 821；Compare 23、compare 36。

书稿字串（含正文实义）：参照 53、参见 744、参阅 86、对照 64、另参见 56、比较 127、参考 25。
书稿冒号引导形式：参照： 41（含另参照： 2）、对照： 34、参见： 373、参阅： 5、比较： 19、参考： 1（缘起章「供读者参考：」，实义）。

## 二、「参照」逐处核对

- 「参照：」41 处逐处按其后的出处字串回查英文：35 处英文前为 cf.，1 处 cf.＋See 同行（awakened-beings L698 的 qp，英文 `Cf.: DN 33 / D iii 210-11`），其余 5 处脚本未自动命中，人工查英文均为 cf.（law-of-kamma FN9 `cf.: Vism. 526-7`、dependent-origination FN172 `Cf.: VismṬ.`、path-factors-of-virtuous-conduct FN3 `cf.: Vbh. 106-07`、awakened-beings L1991 `Cf.: Nd. I. 92-3`、path-factors-of-virtuous-conduct FN98 `cf.: Kd 10 / Vin i 358`）。**结论：41 处「参照：」全部对应 cf.，没有一处对应纯 See。**
- 「另参照：」2 处（introduction-to-the-middle-way L460、law-of-kamma L1065）英文均为 `cf.:`。
- three-characteristics L923、L927「> 参照 [MN 148…]」「> 参照 [SN 22.59…]」英文为 `In reference to …`，不是 cf.。
- 其余约 10 处为实义：参照过去／未来来教导、参照点、参照框架、参照五盖和七觉支提出（英文 in reference to）、就此可参照（英文 compare，正文句法）。

## 三、脚注级共现（主要项）

```
21 ('参照', 'cf.')
3 ('参照', 'cf.+see')
315 ('参见', 'see')
23 ('参见', 'see also+see')
11 ('参见', 'cf.+see')
6 ('参见', '-')
1 ('参见', 'compare')
62 ('参阅', 'see')
5 ('参阅', 'see also+see')
3 ('参阅', '-')
26 ('另参见', 'see also+see')
7 ('另参见', 'see')
1 ('另参见', '-')
13 ('对照', 'cf.')
3 ('对照', '-')
3 ('对照', 'compare')
2 ('对照', 'cf.+see')
8 ('比较', 'compare')
6 ('比较', 'cf.')
3 ('比较', 'cf.+see')
2 ('比较', '-')
```

## 四、结论（写入 revision-guide 1.7 T40-8）

| 英文 | 现书稿 | 现行规范 |
|---|---|---|
| See / See: | 参见（主）、参阅（引向章节、附录、整书） | 参见；通读本书章节、附录、整部著作或较长解释用参阅 |
| See also | 另参见 | 另参见 |
| cf. / Cf.: | 参照：（41）、对照：（34 中多数）、比较：（约 20） | **对照**（S3 把作出处引导词的参照、比较改对照） |
| Compare | 对照、比较 | 对照；正文句法「可与……相比较」保留 |
| vide | 无 | 若遇到，按 See 作参见，不用参照 |
| In reference to | 参照（2） | S3 按语义改依据或参见 |

用户「参照可以对应 see/vide」经复核不成立：书稿里没有「参照」对应 See 的实例，英文无 vide。故不设「See/vide→参照」的映射；「参照」只保留实义。
