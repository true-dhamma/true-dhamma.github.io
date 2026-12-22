---
Last updated at: 2026-12-22 12:30
Created at: 2026-12-22 05:08
---
# 佛法（Buddhadhamma）中文版 · 图片修改任务书

范围：`_uploads/buddhadhamma/images/` 下全部图片（diagrams 30 张、illustrations 49 张、opening-pages 3 张、cover 2 张）。
书稿一侧（图题、alt、正文引称）已由审校方改好，见文末「附：书稿已同步的改动」。你只改图片文件。

---

## 〇、已由 Kevin 定的事项与仍待定的封面

1. **ch-7-buddha-trade.jpg 的年代**：英文版原图注写「14th century BE (7-8th century CE)」，中文图注照译为「佛历14世纪（公元7至8世纪）」。这条有两处错：佛历14世纪约合公元757–857年，不是7–8世纪；而且图注同时写「素可泰时期」，素可泰时期在公元13–15世纪，素可泰行佛一般断在公元14世纪前后（泰国艺术厅出版的 Silpa Bhirasri《An Appreciation of Sukhothai Art》以素可泰行佛为14世纪之作，并点名本寺这尊行佛）。原文应是把公元14世纪误写为佛历。**改法见第四节**：改为「约公元14世纪」，删去佛历与括注。
2. **right-thought-expressions（图 16.2）**：P-111 已按推荐 A 定案（Kevin 2026-12-22），「平衡、平等的行为」改为「同事」，见第三节。

封面（cover/ 两张）是英文版封面的沿用稿，中文版封面与封底文案需由 Kevin 另定，本轮只按第二节出 600dpi 印刷版，不改内容。

---

## 一、字体（全部图片统一）

| 用途                                                     | 字体                                                                      | 加粗时                                             |
| ------------------------------------------------------ | ----------------------------------------------------------------------- | ----------------------------------------------- |
| 图中一般中文内容（正文、图注、表格单元、说明）                                | **Noto Serif SC Regular**（宋体）                                           | **Noto Serif SC Bold**                          |
| 巴利语、拉丁字母、英文寺名路名、阿拉伯数字、经号（如 SN 47.10 / S v 155-156）     | **Noto Serif Light**；原来是斜体的（如扉页巴利偈、图中巴利术语）用 **Noto Serif Light Italic** | **Noto Serif Regular**（与 Noto Serif SC Bold 搭配） |
| 标题类：图表表头、栏目名（如「修行的过程」「七圣者」「主导根」）、扉页「第一部」「中道法义」「导论」等标题字 | **Noto Sans SC Regular**（黑体）                                            | **Noto Sans SC Bold**                           |

要求：
- 中文与巴利/拉丁混排时按上表分字体，不得让巴利字母回退到中文字体（ā ī ū ṁ ṅ ñ ṭ ḍ ṇ ḷ 必须是 Noto Serif 的字形）。
- 字号保持原图的层级关系；
- 重排换行：行首不得出现标点；行末不留单独一个汉字；词语不拆在两行（例如表 19.1 现有「知问题是什｜么。」这类断行要消除）。
- 线条、底色、版式结构保持现状。
- **图表（diagrams）文字颜色改动（Kevin 2026-12-22）**：
  - 深灰中文字（现为 #2c3e50，即 rgb(44, 62, 80)，含继承此色、未单独写 fill 的文字）→ **黑色 #000000**；与中文同色的巴利/拉丁字（同一行里随中文的 taṇhā 等）一并改黑。
  - 灰色巴利/拉丁字（现为 #6b7785，即 rgb(107, 119, 133)）→ **灰度加深 30%：#4b535d**（rgb(75, 83, 93)，各通道 ×0.7）。同色的灰色中文小字（如图 2.3「自然过程」、图 7.5 顶部名单、表 18.1 图例）按同一规则改为 #4b535d，保持主次层级。
  - 其他颜色不变：线条 #4a5866、符号灰 #8a96a3、白字 #fff、底色 #f6f1e7/#eef3f8。
  - 只改图表；插图、扉页、封面的文字颜色不变。
- 图表的 `_text.svg` 中 `@font-face` 改为上述三种字体（删去 Source Sans 3 与 Noto Sans CJK SC）；`name.svg` 仍须全部文字转曲，其余遵守 `reader-kit/revision-guide.md`「附：SVG 输出规范〔IMG4〕」。

---

## 二、尺寸与输出（含新增 600dpi 印刷套）

| 类别                     | 现有网页版（保留路径和文件名，用新稿重出）                                | 新增 600dpi 印刷版                                                                                           |
| ---------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| 图表 diagrams（30 张）      | `name.svg`（转曲）、`name_text.svg`、`name.jpg`（宽 1600 px） | 同目录 `diagrams/name_600dpi.jpg`：宽 **3165 px**（= 版心宽 98% = 134.0 mm @600dpi），高按比例；也可直接由转曲 SVG 栅格化，不损清晰度 |
| 满版图 fullpage（41 张，见下表） | `name.jpg`，尺寸不变（1066 × 1600 px）                      | 同目录 `<原子目录>/name_600dpi.jpg`（如 `illustrations/ch-1-trade_600dpi.jpg`、`opening-pages/middle-way-p1315_600dpi.jpg`）：**4252 × 6378 px**（180 × 270 mm @600dpi，无出血、不裁不补边）                       |
| 装饰小图 ornament（12 张）    | 原尺寸                                                  | 同目录 `illustrations/name_600dpi.jpg`（pa-payutto-photo 输出 `pa-payutto-photo_600dpi.jpg`）：宽 **3229 px**（= 版心宽 136.7 mm @600dpi），排版时再缩小                      |

通用要求：
- 600dpi 文件须在 JPG 元数据里写入 600 × 600 dpi；quality ≥ 95；线稿与灰度图用灰度（L）通道，照片保持原色彩模式。
- **插图线稿的来源**：插图取自英文版 PDF。其中线稿类（ch-1～ch-19、各装饰图、法轮、菩提叶等，共 56 个）是**矢量**，请直接从 PDF 以 600dpi 渲染线稿，再按本任务书重排中文图注。只有 introduction-buddha-trade、part-1-buddha-trade、part-2-buddha-trade 三张是位图（约 165ppi），以及照片类（pa-payutto-photo、receiving-unesco-prize、封面）没有矢量源，这几张直接放大到 600dpi 即可（Kevin 2026-12-22 确认可以放大）。交付清单里注明每张是「矢量渲染」还是「放大」。
- 三张扉页（opening-pages）是纯文字页，请按第五节全文重排，直接以 600dpi 输出。

### 满版图的留白边框（Kevin 要求）

满版图现在四周有留白边框。改字体、改内容后，**画面内容（线稿＋图注文字）的外框要与正文页的版心一致**：
- 600dpi 版：整页 4252 × 6378 px，内容限定在 **3229 × 5339 px** 的版心框内，框距左右各 **510 px**、距上下各 **520 px**（即 21.6 mm / 22 mm）。
- 网页版（1066 × 1600 px）按同一比例：内容框 **810 × 1339 px**，距左右各 **128 px**、距上下各 **130 px**。
- 灰色或黑色底的满版图（如 ch-2、ch-7、ch-13、ch-17、white-bodhi-tree、三张扉页、bodhi-leaf-lineart），底色铺满整页，只有内容收进版心框。
- 图注文字的行宽、位置随版心重排，与正文页文字区左右对齐。

满版图清单（41）：bodhi-leaf-jayasaro-foreword-trade、bodhi-leaf-lineart-trade、bodhi-leaves-page-trade、buddha-bodhi-tree-trade、buddha-dhammacakka-trade、buddha-seated-trade、ch-1-trade 至 ch-19（含 ch-2-temple、ch-3-temple、ch-4-right、ch-5-temple、ch-7-buddha、ch-8-buddha、ch-10-buddha）、dhammacakka-trade、head-spiral、introduction-buddha-trade、lotus-decor-trade、part-1-buddha-trade、part-2-buddha-trade、postscript-trade、reclining-buddha-trade、stupa-trade、temple-translators-foreword-trade、wat-chai-trade、wat-sri-chum-trade、white-bodhi-tree-trade、opening-pages 三张（middle-teaching-p73、middle-way-p1315、supernatural-p980）、cover/buddhadhamma-cover-back。
装饰小图（12）：bells-eaves、bells-large-decor、flowers-collection-decor、lotus-buds、lotus-flowers、lotus-flowers-2、pa-payutto-photo（png）、receiving-unesco-prize、sala-flowers、sima-marker、temple-bell、white-garland-decor-black。

---

## 三、图表（diagrams）逐张修改

未列出的图表：只换字体、颜色、重排换行、出 600dpi，不改文字。

| 图（文件名） | 书中位置 | 改动（原文 → 改为） | 依据 |
|---|---|---|---|
| cognitive-process（图 2.3 认知过程） | six-sense-spheres | 「思量」→「寻」（巴利 vitakka 不变） | 词表 vitakka＝寻；正文与 alt 都作「寻（vitakka）」 |
| craving-conceit-views（表 4.1 渴爱、我慢与见解） | dependent-origination | ① 三行行首「爱」→「渴爱」、「慢」→「我慢」、「见」→「见解」；② 第 2 行「我慢 asmimāna」→「“我是”之慢 asmimāna」；③ 第 3 行「我所执 mamāyita」→「我执 mamāyita」（第 1 行的「我所执 mamāyita」不变）；④〔2026-12-22 新增〕第 2 行「我就是这个」→「我是这个」（巴利 esohamasmi 不变） | 词表：三者并列统作渴爱、我慢、见解；正文第四组说明 mamāyita 主指“我所”的执着，有时兼指对“我”的执着；Kevin 12-22 定经典三句作「这是我的，我是这个，这是我的自我」，全书已改 |
| destruction-of-defilements（图 4.5） | dependent-origination | 「离欲」→「离贪」 | P-096 已决；正文、alt 均作离贪 |
| ignorance-to-liberation（图 4.6） | dependent-origination | 「离欲」→「离贪」 | 同上 |
| training-and-development（图 19.1 修行与发展） | four-noble-truths | ① 「来世利益」→「后世利益」；② 「无上生活」→「崇高的生活」（magga 不变） | ① 词表 samparāyikattha＝后世利益；② 正文：道的同义词是梵行，意为“清净的生活”或“崇高的生活” |
| practice-right-thought（图 16.1 修习正思惟） | path-factors-of-wisdom | ① 「如实观照」→「如实观察」；② 「远离欲贪、嗔恚和残酷」→「远离欲、嗔恚和加害」 | 正文：“如实观察的如理作意”“没有欲、没有嗔恚、没有加害” |
| right-thought-expressions（图 16.2） | path-factors-of-wisdom | ① 图下注「DN 33 / D iii 248-9」→「DN 33 / D iii 248-249」；② 出离思惟一行「平衡、平等的行为」→「同事」 | ① 全书出处页码写全；② P-111 已决 A：四摄事 samānattatā 作「同事」，与词表、正文一致 |
| two-kinds-of-thinking（图 15.2） | wise-reflection | 「爱……等」→「渴爱等」（taṇhā 不变） | 与 alt、正文一致 |
| outline-spiritual-training（图 15.1 修行纲要） | wise-reflection | 增上心学说明「心的品质、心力、心理能力和心理健康」→「心的品质、心力、心的能力和心的健康」 | 与正文三学说明一致 |
| path-groups（八道支分三蕴） | introduction-to-the-middle-way | 三个归组标签「3. 慧」「1. 戒」「2. 定」→「3. 慧蕴」「1. 戒蕴」「2. 定蕴」 | 正文：三组称为戒蕴、定蕴、慧蕴；alt 同 |
| three-kinds-of-knowledge（表 19.1） | four-noble-truths | 〔2026-12-22 新增〕表头文字不变（「真理智」「职责智」「已作智」是既定译名，不要改成谛智、作智）；只按第一节重排换行（现有多处把词拆到下一行） | Kevin 12-22 11:45：保留真理智、职责智 |

---

## 四、插图图注（illustrations）

所有带文字的插图：图注改用第一节字体（中文宋体、拉丁 Noto Serif Light），按第二节收进版心框。带图注的有：ch-1 至 ch-19、ch-10（绘图署名）、dhammacakka、postscript、wat-chai、wat-sri-chum、white-bodhi-tree、introduction-buddha（标题「导论」用 Noto Sans SC Bold）。
**wat-sri-chum-trade**：图注现压在线稿上，难以辨认；请在图注下加与底色相同的衬底，或把图注移到线稿外的版心内空白处。

文字改动：

| 文件 | 原文 → 改为 | 依据 |
|---|---|---|
| ch-3-temple-trade | 「Wat Benchamaborphit Dusitwanaram」→「Wat Benchamabophit Dusitwanaram」 | 与 ch-7 统一为通行拼法 |
| ch-7-buddha-trade | ① 「佛历14世纪」「（公元7至8世纪）」两行 → 合为一行「约公元14世纪」；② 「Wat Benchamabophit Dusitvanaram」→「Wat Benchamabophit Dusitwanaram」。改后图注全文：约公元14世纪／青铜佛像／素可泰时期／云石寺（Wat Benchamabophit Dusitwanaram）／又称大理石寺／泰国曼谷律实区／拉玛五世路 | ① 见第〇节；② 与 ch-3 统一为通行拼法 |

其余图注文字核对无误，保持原文：ch-1（成功佛、帕西雷达纳玛哈泰寺）、ch-2（玉佛寺）、ch-4（南邦銮寺）、ch-5（郑王庙）、ch-6（猜亚大舍利寺）、ch-8 与 ch-12（卧佛寺／帕彻独彭寺，两图写法一致）、ch-11 与 ch-16（释迦牟尼佛、善见寺，两图写法一致）、ch-13、ch-14、ch-15、ch-17、ch-18、ch-19、dhammacakka「法轮（Dhammacakka）」、postscript、wat-chai、white-bodhi-tree。

---

## 五、扉页（opening-pages）

字体：「第一部」「第二部」「中道法义」「中道」用 Noto Sans SC Bold；其余中文用 Noto Serif SC；巴利偈用 Noto Serif Light Italic；经号用 Noto Serif Light。

| 文件 | 原文 → 改为 | 依据 |
|---|---|---|
| middle-teaching-p73 | 「婆罗门，如来不偏向这任何一个极端，而是以中道教导法：“以无明为缘，行生起；以行为缘，识生起……”」→「婆罗门，如来不偏向这两个极端中的任何一个，而是以中道教导法：“无明缘行；行缘识……”」 | 与正文第四章所引同类经文（SN 12.15 等）译法一致 |
| middle-way-p1315 | 「诸比丘，如来已觉悟中道，它不陷入这两种极端中的任何一种……它就是这八正道；即：正见……」→「比丘们，如来已觉悟中道，不陷入这两种极端中的任何一种……它就是这八正道，即正见……」 | 与正文第十二章所引 SN 56.11 一致 |
| supernatural-p980（第一段，MN 101） | 「在此，一位比丘在此法与律中：（1）当他未被痛苦困扰时，不为自己制造痛苦；（2）不放弃如法的乐；（3）不沉迷于那份乐（即便是如法的乐）；（4）为断除苦因而精进（即为证得至上之乐而精进）。」→「比丘于此法与律中：（1）当他未被苦困扰时，不为自己制造苦；（2）不舍弃如法之乐；（3）不沉溺于那份〔即便是如法的〕乐；（4）努力灭尽苦的根源（即努力证得至上安乐）。」 | 与正文第十一章所引 MN 101 一致 |
| supernatural-p980（第二段，SN 47.10） | 「阿难，还有另一种方法……比丘应将心导向某个鼓舞人心的心像。当他将心导向某个鼓舞人心的心像时，就会生起悦。当人心悦时，就会生起喜。当心被喜提升时，身体就会变得轻安。身轻安的人会体验到乐。有乐的人心会变得专注。」→「阿难，还有另一种方法……比丘应将心导向某个能激发净信的相。将心导向某个能激发净信的相之后，悦便生起；心悦者，喜便生起；意中有喜者，身得轻安；身轻安者，感受到乐；有乐者，心得定。」 | 全书 nimitta 不作「心相/心像」（User 2026-12-22）；悦、喜、轻安、乐、定与图 4.5、4.6 一致；去「当……时」 |
| supernatural-p980（出处） | 「SN 47.10 / S v 155-6」→「SN 47.10 / S v 155-156」 | 全书出处页码写全 |

---

## 六、交付与自检

1. 文件名、子目录不变。
2. 交付清单（放在 `_uploads/buddhadhamma/images/MANIFEST.md`）：每张图的文件名、像素尺寸、dpi、来源方式（矢量渲染／放大）、图表 SVG 新高度。
3. 自检：
   - 按第三至五节逐条核对文字，一处不漏；
   - 用字体检查工具确认图中只出现 Noto Serif SC、Noto Sans SC、Noto Serif（Light/Light Italic/Regular）三种字体族；
   - 满版图内容外框与版心框对齐（误差 ≤ 2 px@600dpi）；
   - 600dpi 文件与原图同目录、文件名为 `name_600dpi.jpg`，不另建子目录；
   - 图表文字颜色只剩 #000000 与 #4b535d 两种（另有白字 #fff、符号灰 #8a96a3）；
   - 图表 SVG 通过 IMG4 验收（xmllint、禁用元素扫描、SVG 与 JPG 逐像素对比）。
4. 完成后发 `/_upload/buddhadhamma`文件压缩包，由审校方复核。

---

## 附：书稿已同步的改动（审校方已完成，供对照）

- 图 2.2、2.3 图题与 alt：「觉知过程」→「认知过程」；第十五章对图 2.2 的引称同步。
- 图 2.1 alt：「意之思」→「意思」（与图中、SN 12.25 引文一致）。
- 图 4.2 图题与正文引称：「烦恼、业和果」→「烦恼、业和果报」。
- 表 4.1 图题、alt、正文引称：「爱、慢与见」→「渴爱、我慢与见解」；正文「图中」→「表中」。
- 图 16.1 alt：「如实观照」→「如实观察」。
- 图 19.1 alt：「来世利益」→「后世利益」。
- 图 16.2 alt：「出离思惟表现为舍与平等的行为」→「出离思惟表现为舍与同事」（P-111 A）；12-22 复核再改末句为「……落实为正业；……二者落实为正语与正业」（与图一致，图不用改）。
- 表 4.1 alt 与正文：「我就是这个」→「我是这个」（经典三句全书统一）。
- 封面 alt：「巴育陀尊者」→「尊者巴育陀」。
