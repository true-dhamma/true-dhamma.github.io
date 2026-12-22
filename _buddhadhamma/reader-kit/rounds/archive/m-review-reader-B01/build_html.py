#!/usr/bin/env python3
import sys, subprocess, html, json, collections, os
sys.path.insert(0, '/workspace/bd-audit/tools')
from render_review_diff import render_pair, CSS, strip_generated
REPO='/workspace/true-dhamma'
OUT=sys.argv[1]; HEAD=sys.argv[2]
esc=html.escape
B01=json.load(open('/workspace/reader-work/m-review-reader-B01/applied.json'))
R14=json.load(open('/workspace/reader-work/m-review-reader-14/applied.json'))
PROMPT=open('/workspace/reader-work/m-review-reader-B01/pt12u.txt',encoding='utf-8').read()
PT10=open('/workspace/reader-work/m-review-reader-B01/pt10u.txt',encoding='utf-8').read()
def git_show(rev,path): return subprocess.run(['git','-C',REPO,'show',f'{rev}:{path}'],capture_output=True,text=True).stdout
def para(lines,k):
    a=k
    while a>0 and lines[a-1].strip(): a-=1
    b=k
    while b<len(lines)-1 and lines[b+1].strip(): b+=1
    return a,b
def cats(c): return '、'.join(f'{k} {v}' for k,v in c.most_common())
def arts(L,base,newrev):
    out=[]
    for fn in sorted({e['file'] for e in L}):
        path=f'_buddhadhamma/{fn}'
        old=git_show(base,path).split('\n'); new=git_show(newrev,path).split('\n')
        assert len(old)==len(new)
        groups=collections.OrderedDict()
        for e in L:
            if e['file']==fn: groups.setdefault(para(new,e['line']-1),[]).append(e)
        for (a,b),es in groups.items():
            B='\n'.join(old[a:b+1]); A='\n'.join(new[a:b+1])
            x,y,meta=render_pair(B,A)
            assert strip_generated(x)==B and strip_generated(y)==A
            items=''.join(f'<li><b>{esc(e["id"])} · {"第一遍" if e["pass"]=="p1" else "第二遍复读"} · {esc(e["cat"])}</b>：<span class="o">{esc(e["old"])}</span> → <span class="n">{esc(e["new"])}</span><br><i>理由：</i>{esc(e["why"])}</li>' for e in es)
            out.append(f'<article><h3>{esc(fn)}　第 {a+1}–{b+1} 行 · {len(es)} 条</h3><ul>{items}</ul><div class="pair"><div><b>改前（{base}）</b><div class="text">{x}</div></div><div><b>改后（{newrev}）</b><div class="text">{y}</div></div></div></article>')
    return out
def table(title,rows,heads):
    body=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)
    return f'<section><h2>{esc(title)}</h2><table><tr>{"".join(f"<th>{esc(h)}</th>" for h in heads)}</tr>{body}</table></section>'
p1=[e for e in B01 if e['pass']=='p1']; p2=[e for e in B01 if e['pass']=='p2']
c1=collections.Counter(e['cat'] for e in p1); c2=collections.Counter(e['cat'] for e in p2)
cr=collections.Counter(e['cat'] for e in R14)
summary=f'''<h1>《佛法》读者润色 · m-review-reader-14 修正轮 ＋ B01（前置与各部篇首）</h1>
<section><p>修正轮：<code>1ffe137</code> → <code>0cb11ce</code>（分支 m-review-reader-14）。B01：<code>0cb11ce</code> → 第一遍 <code>1a1a7f6</code> → 第二遍 <code>{HEAD}</code>（分支 m-review-reader-B01）。全部本地提交，未推送。</p>
<p><b>修正轮 {len(R14)} 条</b>（{cats(cr)}）。</p>
<p><b>B01 第一遍 {len(p1)} 条</b>（{cats(c1)}）。<b>第二遍复读 {len(p2)} 条</b>（{cats(c2)}；英文译者前言第 35 行另有一处二次翻译腔并在补译回退条目 B01 中）。最终 B01 净改动见下方逐段对照（改后栏已含第二遍结果）。</p>
<p>校验（第二遍后）：Kramdown 0 警告；脚注 2120/2120；AIPali 3300；内链 4325；硬换行 1540；列表项 2485；逐行拉丁词 0 违规（白名单只有修正轮 K04 一条，B01 无新增）；B01 改动的 11 个文件 DOM 骨架不变；图片未动；wenyan_scan 候选逐条判断。</p>
<p>计数（基线 0cb11ce → 本轮）：导论 佛教 21→12、佛法 25→32、哲学 8→8；随喜文 佛教 3→1；阿姜查雅萨罗前言 佛教 2→3（“南传上座部佛教的教法”，英文 Theravada Buddhism）；基金会主席前言 佛教 2→1。全书“哲学”46→34（修正轮）。</p></section>
<details><summary>用户原始 prompt（pt12u，点开查看）</summary><pre class="prompt">{esc(PROMPT)}</pre></details>
<details><summary>用户原始 prompt（pt10u，首次发送后用户说“stop”，随后扩充重发为 pt12u；点开查看）</summary><pre class="prompt">{esc(PT10)}</pre></details>'''
fix=f'''<section><h2>一、m-review-reader-14 修正轮（并入本次交付）</h2>
<div class="rej"><div class="q">K4、R039的哲学，全部解冻。你全书排查一遍，看看是否需要用哲学，不需要用可去掉。因为EN读者不理解不是哲学是什么，而CN读者可以理解不是哲学是什么的问题。</div>
<p><b>采纳</b>：全书逐处对照泰文 ปรัชญา，46→34。第三章 11→2（泰文 นักปราชญ์／เจ้าลัทธิ／เจ้าทฤษฎี，改“思想家”“一流的理论家”等；保留第 712 行笛卡尔“法国哲学家”和第 1855 行）；六处 1→0；缘起 4→3（第 996 行“顺世派婆罗门”）；涅槃 5→4（第 797 行“主义或意识形态”）；其余 32 处泰文有 ปรัชญา 或为书名、学位，保留。frozen_check 不再强制。规则 R14-1。</p></div>
<div class="rej"><div class="q">`如上述《大苦蕴经》《小苦蕴经》〔Mahā- 和 Cūḷadukkhakkhandha〕中的例子）`这个`《X经》（pali）和《X经》（pali）`，不用那么奇怪的巴利语写法</div>
<p><b>采纳</b>：第三章第 527 行改为“如上述《大苦蕴经》（Mahādukkhakkhandha Sutta）和《小苦蕴经》（Cūḷadukkhakkhandha Sutta）中的例子；”。外层括号改为分句加分号，避免括号嵌套。拉丁改动已登记 latin-allow.json（批准：用户 pt12u），冻结恢复。</p></div>
<div class="rej"><div class="q">--之前“例如：”这些在指南中有明确规范约定，那些属于全书根据EN统一的地方，不能随便改“例如：”这种<br>--传本讹误，又是二次修改出来的没必要的文言文，原来说 误印 没问题</div>
<p><b>采纳</b>：注 53 改为“\\[53\\] 例如：Vism. 531；VbhA. 145, 149；泰文字母版《小义释》有几处，例如 Nd. II. 7，作 saṁsāra-dukkha，这是误印，应作 saṅkhāra-dukkha。”只保留误印位置的更正。审计 reader-11～13：出处体例只有注 53 被改（源头在 reader-11）；新引入的文言 13 处（便告终结、可资佐证、自他、住于……缠缚之中×4、可恃、为作者所拟、应说为×2、述及、之理）已改回白话。规则 R14-2、R14-3 写入指南和交付前自查清单。</p>
<p>审计中未改、请用户定夺：第三章正文 r11 把英文 e.g. 的“例如”改成“如”共 6 处（第 448、845、935、1312、1822、1955 行）。这些是正文用语，不是出处体例，暂未回改（见待决 7）。“另参见”全书统一 10 处，保留。</p></div></section>'''
bu_reverted=[(esc(e['file']),e['line'],'<b>回退</b>',esc(e['why'])) for e in p2 if e['cat']=='补译回退']
bu_kept=[
 ('introduction.md',47,'<b>保留</b>','原译“没有机会繁荣，并受到绝望的虐待和压迫”是误译（绝望不能虐待人），改“在绝望中受人欺凌压迫”。'),
 ('introduction.md',39,'<b>保留</b>','“辩证法”是误译（dialectics 在此指论辩技巧），改“论辩术”。'),
 ('introduction.md',118,'<b>保留</b>','“精神术语”不是通顺中文，改“宗教术语”（泰文 ถ้อยคำทางศาสนา 也如此）；不增内容。'),
 ('introduction.md','11、13、55、70、87、110、112','<b>保留</b>','R13-1 佛法／佛教按泰文核定（用户规则），只换词，不增内容。'),
 ('introduction.md','注 18','<b>保留</b>','“作者注”指不到本书任何章节；本书对应标题是“作者后记”，属交叉引用错误。'),
 ('anumodana.md',21,'<b>保留</b>','until erelong 原译“直到不久之后，两本译著出版”是误译，改“不久便”。'),
 ('foreword-by-translator.md',29,'<b>保留</b>','“林木线延伸至……山谷”误读 gives out to，改“林木线之外是……山谷”。'),
 ('foreword-by-translator.md',39,'<b>保留</b>','“插值”是数学用语，中文读者读不懂，改“加入自己的话”。'),
 ('foreword-by-translator.md',55,'<b>保留</b>','四圣谛职责“理解苦”改通行法义名相“遍知苦”（pariññā），属佛法概念，不增内容。'),
 ('goal-of-life.md',7,'<b>保留</b>','原译“胜过……胜过……莫若……”比较方向说反了，属法义偏差。'),
 ('a-worthy-life.md',8,'<b>保留</b>','原译“认识到如何拔除那穿透的箭”主语不明、句子不完整，改“我亲自了知它能拔除利箭”。'),
 ('nature-of-human-life.md','7、9','<b>保留（只去文言）</b>','“可如何存在”“若有……则有……”只换白话说法，“世间施设”“所识法”等词不变。'),
]
butable=table('二、B01 补译复核（RB01-1：只有误译、法义偏差或中文缺陷才依泰文／英文改）',bu_reverted+bu_kept,('文件','行','决定','理由'))
keep_rows=[
 ('U1','attributes-of-life 篇首两偈','不改','修订指南 G3/G4 已定的标准偈，与第三章一致（见待决 5）。'),
 ('U2','a-noble-life 篇首偈','不改','白话通顺，无翻译腔。'),
 ('U3','middle-teaching、middle-way','不改','只有标题和图片。'),
 ('U4','中文译者前言（智宁居士）','不改','译者本人的文字，不润色（见待决 3）。'),
 ('U5','导论注 1–17 的“参见，例如：”“例如：”“参见：”、注 19“另请参见”','不改','R14-2 出处体例。'),
 ('U6','基金会前言第 15 行“例如：教育；社会；……”','不改','R14-2，列举体例照 EN。'),
 ('U7','导论第 72 行“（brahmacariya = 佛教）”与注 7“deva = 神；天人”','不改“=”','全书沿用写法，不属本批范围。'),
 ('U8','“你们要游行”（导论第 67 行、基金会前言第 11 行）','暂不改','跨章用语，见待决 1。'),
 ('U9','缩写表其余条目、两段中文译者说明','不改','体例一致，无错；中文译者说明是译者本人文字。'),
 ('U10','导论第 130 行“（kamma，梵语：“karma”）”','不改','括注体例照全书。'),
 ('U11','R14-2 自查：本批“例如”净变化','说明','导论第 124 行“这方面的例子包括”改“例如”（正文用语）；第 37 行第一遍的“例如断食”已在第二遍回到原文“如”。出处体例 0 处改动。'),
]
rules='''<section><h2>三、规范变更（本次交付）</h2><ul>
<li><b>R14-1 “哲学”</b>（修正轮）：只在泰文有 ปรัชญา、确指哲学学科、哲学家、书名、学位时用。</li>
<li><b>R14-2 出处体例不改</b>、<b>R14-3 不制造新文言</b>（修正轮），附 <code>tools/wenyan_scan.py</code>。</li>
<li><b>RB01-1 不补译</b>（新增）：泰文、英文只作防歪曲参照；原中文无误时不依泰文／英文补入内容；第二遍逐条复核所有“依泰文／依英文”的改动，HTML 列出保留或回退。已写入 reader-style-guide、revision-guide、reader-workflow 自查清单、KICKOFF-PROMPT。</li>
<li><b>RB01-2 篇首偈去文言不改意思</b>（新增）：如“彼即是我，彼即是世间”→“那就是我，那就是世间”，不改为英文式说法；标准偈照指南。</li>
<li><b>RB01-3 前言与随喜文</b>（新增）：保留第一人称口吻；不同前言的同一英文说法，原译都通顺时不强行统一；单行本书名中译照译、彼此一致；中文译者前言不润色。</li>
<li>词表新增 3 行：ItA.《如是语经义注》；《三法印：佛陀教导中的无常、苦与无我》；《善、恶与超越：佛陀教导中的业》。</li>
<li>reader-workflow 第九节：每批第一遍后停下发消息（主 Agent 转告后立即续做），第二遍后交付并停下等待。PROJECT-PLAN 状态更新为“B01 已交付，B02 待指令”。</li></ul></section>'''
pend_rows=[
 ('1','“你们要游行”（bahujanahitāya 训诫；导论、基金会前言、happiness、introduction-to-the-middle-way 等）','现代汉语“游行”多指示威游行','A 全书改“游化”；B 改“四处游方”；C 保留','建议 A，跨章一次性统一'),
 ('2','作者称号：阿姜查雅萨罗前言作“颂德·帕·菩陀构萨迦利雅”，英文原文为 Phra Brahmagunabhorn；随喜文签名已改“帕·婆罗摩衮纳蓬”','前言写于 2016 年，当时的称号是后者','A 各前言按英文原文用当时称号；B 全书统一用现称号','建议 A'),
 ('3','中文译者前言（智宁居士）','“美国译者罗宾·摩尔”与英文前言中在英国出家、任住持的经历似不一致；括号内 ASCII 逗号（Somdet Phra Buddhaghosacariya, P. A. Payutto）','由用户决定是否修改','—'),
 ('4','英文译者前言第 37 行“我已在正文中用花括号插入泰文版页码”','中文版正文没有这些页码','A 加〔中文版未保留泰文版页码〕；B 不加','建议 A'),
 ('5','attributes-of-life 篇首偈（“其止息是究竟之乐”“当不放逸以成道业”）','修订指南已定标准偈，较文言','A 维持；B 连同第三章、指南一起改白话','建议 A，除非用户想重开'),
 ('6','基金会成立年份：随喜文 1985 年底，主席前言 1987 年','原文本身不一致','不改，仅告知','—'),
 ('7','第三章 r11 把正文 e.g. 的“例如”改成“如”6 处（第 448、845、935、1312、1822、1955 行）','不是出处体例，但属 EN 统一用语的改动','A 改回“例如”；B 维持','请用户定'),
 ('8','introduction-to-the-middle-way 第 83、86 行','与 path-factors 篇首偈同一套语','到该章批次（B02 之后）统一','建议按批处理'),
]
pend=table('四、本批待决事项',pend_rows,('#','事项','说明','选项','建议'))
style=('body{background:#0f1115;color:#e6e6e6;font:15px/1.75 "Noto Sans CJK SC","PingFang SC",sans-serif;margin:0 auto;max-width:1400px;padding:24px}'
 'h1,h2,h3{color:#9cdcfe}h2{font-size:18px}h3{font-size:16px}'
 'article,section{border:1px solid #2d3340;border-radius:8px;margin:18px 0;padding:12px 16px;background:#161a22}'
 '.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}'
 '.text{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:10px}'
 'ul{padding-left:20px}li{margin:6px 0}.o{color:#ff9aa8}.n{color:#8fe3b5}'
 'table{border-collapse:collapse;width:100%}td,th{border:1px solid #2d3340;padding:6px;vertical-align:top}th{background:#1d2330}'
 'code{color:#ce9178}details{border:1px solid #2d3340;border-radius:8px;padding:8px 16px;margin:18px 0;background:#161a22}'
 'summary{cursor:pointer;color:#9cdcfe;font-weight:600}'
 'pre.prompt{white-space:pre-wrap;background:#0b0d12;border:1px solid #2a2f3a;border-radius:6px;padding:12px;color:#c8c8c8}'
 '.rej{border-top:1px solid #2d3340;padding-top:8px;margin-top:12px}.q{background:#0b0d12;border-left:3px solid #ce9178;padding:8px 12px}'+CSS)
a14=arts(R14,'1ffe137','0cb11ce'); ab=arts(B01,'0cb11ce',HEAD)
doc=(f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>m-review-reader-B01 润色对照</title><style>{style}</style></head><body>'
 +summary+fix+butable+table('不改／暂不改（缘由与依据）',keep_rows,('编号','位置','决定','缘由'))+rules+pend
 +f'<section><h2>五、修正轮逐段对照（1ffe137 → 0cb11ce，{len(a14)} 段）</h2></section>'+''.join(a14)
 +f'<section><h2>六、B01 逐段对照（0cb11ce → {HEAD}，{len(ab)} 段；第二遍已并入改后栏）</h2></section>'+''.join(ab)+'</body></html>')
open(OUT,'w',encoding='utf-8').write(doc)
print('ok',len(a14),len(ab),os.path.getsize(OUT))
