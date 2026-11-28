P = [
# a) revert added clause in English translator preface; supersede D-B01-4
("foreword-by-translator.md","preface",
"英文版正文里用花括号标出了泰文版页码，方便对照英文与原文，中文版则没有保留这些页码。不过我相信，",
"英文版正文里用花括号标出了泰文版页码，方便对照英文与原文。不过我相信，",
"D-B01-4 已由用户废止：勿在英文译者前言中加入中文版说明"),

# b) 僧团 sentence — user's exact wording
("path-factors-of-virtuous-conduct.md","sanga",
"佛陀希望在家居士把比丘当作僧团来支持和交往，而不是凭私人关系去支持个别比丘，而应把他们视为僧团的代表。",
"佛陀希望在家居士把比丘当作僧团来支持和交往，并把他们视为僧团的代表，而不是凭个人关系去支持个别比丘。",
"采用用户改写，消除而…而，并改私人关系为个人关系"),

# e) 或者…或者 → 要么…要么 (keep FN60/FN61 intact; include them so the two 或者 belong to this sentence only)
("dependent-origination.md","huozhe",
"或者把事物看作实有、具有恒常不变的核心或自我",
"要么把事物看作实有、具有恒常不变的核心或自我",
"并列选择改为要么…要么（前半）"),
("dependent-origination.md","huozhe",
"或者把事物看作只在一段时间内稳定、实有地存在着，然后消散。",
"要么把事物看作只在一段时间内稳定、实有地存在着，然后消散。",
"并列选择改为要么…要么（后半）；脚注标记保持不动"),

# f) 三种善行 → 三善行 与 三恶行 对举（该列表两处）
("dependent-origination.md","sucarita",
"四念住有它们的滋养：三种善行。",
"四念住有它们的滋养：三善行。",
"与上文三恶行对举，改为三善行"),
("dependent-origination.md","sucarita",
"三种善行有它们的滋养：根律仪。",
"三善行有它们的滋养：根律仪。",
"同一列表内名称与上一句一致"),

# g) 无为法：不为「造成」；因素而非缘起支；理顺分号
("dependent-origination.md","asankhata",
"除了有为法，还有无为法。无为法超越此缘性，不是由缘起支造成的；它是常（nicca）、无苦的，即是苦灭（dukkha-nirodha）。这对应于第三圣谛苦灭圣谛（nirodha-ariyasacca），即涅槃。",
"除了有为法，还有无为法。无为法超越此缘性，不被因缘所造作，因此是常（nicca）、无苦的，也就是苦灭（dukkha-nirodha）。这对应于第三圣谛苦灭圣谛（nirodha-ariyasacca），即涅槃。",
"泰文ไม่ถูกปัจจัยปรุงแต่ง、英文 not created by conditioning factors，非十二支；避免「造成」；分号改为因此顺接"),

# i) 足够的满足 → 真正的满足
("nibbana-supreme-peace.md","manzu",
"也无法给人足够的满足",
"也无法给人真正的满足",
"避免足…足叠用，改为真正的满足"),

# l) 四颠倒列表用语（仅此一处完整公式；保留第四项脚注；不改列表计数）
("six-sense-spheres.md","vipallasa",
"将无常视为常的想、心和见的颠倒。",
"将无常视为常，这是想颠倒、心颠倒、见颠倒。",
"采用用户四颠倒条目用语"),
("six-sense-spheres.md","vipallasa",
"将苦视为乐的想、心和见的颠倒。",
"将苦视为乐，这是想颠倒、心颠倒、见颠倒。",
"采用用户四颠倒条目用语"),
("six-sense-spheres.md","vipallasa",
"将无我视为我的想、心和见的颠倒。",
"将无我视为我，这是想颠倒、心颠倒、见颠倒。",
"采用用户四颠倒条目用语"),
("six-sense-spheres.md","vipallasa",
"将不净视为美的想、心和见的颠倒。",
"将不净视为净，这是想颠倒、心颠倒、见颠倒。",
"采用用户用语：不净→净，而非美"),

# m) 证悟真理 个案（不一律替换）
("six-sense-spheres.md","jianfa",
"智（ñāṇa）生起，证悟真理，这时道（magga）产生果（phala）",
"智（ñāṇa）生起，见法，这时道（magga）产生果（phala）",
"泰文ประจักษ์แจ้งความจริง、英文 realize the truth，修道证果语境作见法"),
# n) 摩诃善见王 → 大善见王（全书正文仅此一处；括注 Mahāsudassana 不动）
("three-characteristics.md","name",
"那时我是摩诃善见王（Mahāsudassana）",
"那时我是大善见王（Mahāsudassana）",
"全书统作大善见王；拉丁括注保持不变"),

# m continued — exact strings
("six-sense-spheres.md","jianfa",
"最终仍会成为障碍，使人无法证悟真理。",
"最终仍会成为障碍，使人无法见法。",
"见解障碍见法（SSS 243）"),
("six-sense-spheres.md","jianfa",
"是证悟真理的助缘。",
"是见法的助缘。",
"辅助因素为见法的助缘（SSS 859），非西方「证悟真理」"),
("three-characteristics.md","jianfa",
"证悟真理的人，摆脱了一切关于“我”的信念",
"见法的人，摆脱了一切关于“我”的信念",
"无我/涅槃语境的证悟真理改为见法；保留同段作为主题的「真理」"),
("three-characteristics.md","jianfa",
"它是直接证悟真理和心完全解脱的必要阶段。",
"它是直接见法和心完全解脱的必要阶段。",
"行舍智是直接见法与心解脱的必要阶段"),
("dependent-origination.md","jianfa",
"过一种具足智慧、亲身证悟真理的生活",
"过一种具足智慧、亲见实相的生活",
"生活方式语境，非修道证果当下，用亲见实相而不用见法"),
("dependent-origination.md","jianfa",
"并没有明确说出他所证悟真理的名称",
"并没有明确说出他所见的那个法的名称",
"所指即其所见的那个法（缘起与涅槃的同义词）；偈颂中的「真理」保留不改"),
]
