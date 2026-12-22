#!/usr/bin/env python3
import sys, subprocess, html, json, collections, os
sys.path.insert(0, '/workspace/bd-audit/tools')
from render_review_diff import render_pair, CSS, strip_generated
REPO='/workspace/true-dhamma'; BASE='224e24a'; P1='f81ef25'
OUT=sys.argv[1]; HEAD=sys.argv[2]
esc=html.escape
A=json.load(open('/workspace/reader-work/m-review-reader-B02/applied.json'))
PROMPT=open('/workspace/reader-work/m-review-reader-B02/pt12u.txt',encoding='utf-8').read()
def git_show(rev,path): return subprocess.run(['git','-C',REPO,'show',f'{rev}:{path}'],capture_output=True,text=True).stdout
def para(lines,k):
    a=k
    while a>0 and lines[a-1].strip(): a-=1
    b=k
    while b<len(lines)-1 and lines[b+1].strip(): b+=1
    return a,b
def cats(c): return '、'.join(f'{k} {v}' for k,v in c.most_common())
def table(title,rows,heads,intro=''):
    body=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)
    return f'<section><h2>{esc(title)}</h2>{intro}<table><tr>{"".join(f"<th>{esc(h)}</th>" for h in heads)}</tr>{body}</table></section>'
p1=[e for e in A if e['pass']=='p1']; p2=[e for e in A if e['pass']=='p2']
c1=collections.Counter(e['cat'] for e in p1); c2=collections.Counter(e['cat'] for e in p2)
def byfile(L,f): return collections.Counter(e['cat'] for e in L if e['file']==f)
FA='five-aggregates.md'; SI='six-sense-spheres.md'
# p2 line numbers mapped to final text
def arts(L,base,newrev):
    out=[]
    for fn in sorted({e['file'] for e in L}):
        path=f'_buddhadhamma/{fn}'
        old=git_show(base,path).split('\n'); new=git_show(newrev,path).split('\n')
        assert len(old)==len(new)
        groups=collections.OrderedDict()
        for e in sorted(L,key=lambda e:e['line']):
            if e['file']==fn: groups.setdefault(para(new,e['line']-1),[]).append(e)
        for (a,b),es in groups.items():
            B='\n'.join(old[a:b+1]); Af='\n'.join(new[a:b+1])
            x,y,meta=render_pair(B,Af)
            assert strip_generated(x)==B and strip_generated(y)==Af
            items=''.join(f'<li><b>{esc(e["id"])} · {"第一遍" if e["pass"]=="p1" else "第二遍复读"} · {esc(e["cat"])}</b>：<span class="o">{esc(e["old"])}</span> → <span class="n">{esc(e["new"])}</span><br><i>理由：</i>{esc(e["why"])}</li>' for e in es)
            out.append(f'<article><h3>{esc(fn)}　第 {a+1}–{b+1} 行 · {len(es)} 条</h3><ul>{items}</ul><div class="pair"><div><b>改前（{base}）</b><div class="text">{x}</div></div><div><b>改后（{newrev}）</b><div class="text">{y}</div></div></div></article>')
    return out
summary=f'''<h1>《佛法》读者润色 · B02（第一章 五蕴、第二章 六处）</h1>
<section><p>分支 m-review-reader-B02：<code>{BASE}</code> → 第一遍 <code>{P1}</code> → 第二遍 <code>{HEAD}</code>。全部本地提交，未推送。没有开始 B03。</p>
<p><b>第一遍 {len(p1)} 条</b>（{cats(c1)}）：five-aggregates {sum(byfile(p1,FA).values())}（{cats(byfile(p1,FA))}）；six-sense-spheres {sum(byfile(p1,SI).values())}（{cats(byfile(p1,SI))}）。</p>
<p><b>第二遍复读 {len(p2)} 条</b>（{cats(c2)}）：five-aggregates {sum(byfile(p2,FA).values())}（{cats(byfile(p2,FA))}）；six-sense-spheres {sum(byfile(p2,SI).values())}（{cats(byfile(p2,SI))}）。第二遍把第一遍改过的 349 行（五蕴 147、六处 202）逐行重读：约 80 处批量括注外移（“（巴利），即中文”）、20 处并列引号去顿号（gen_q 自动生成）逐条核过；即链改写 21 处、二次翻译腔 8 处，另补改两处漏网的中文括注（五蕴第 85、458 行）。合计净改动 {len(A)} 条。</p>
<p>校验（第二遍后）：Kramdown 0 警告；脚注 2120/2120；AIPali 3300；内链 4325；硬换行 1540；列表项 2485；逐行拉丁词 0 违规（白名单无新增）；两个文件 DOM 骨架 md5 与基线相同；标题、图片未动；wenyan_scan 候选逐条判断（均为现代用法：即、属于、之后、其中、两者、见于）。</p>
<p>计数（{BASE} → 本批）：五蕴 佛教 1→0、佛法 7→9；六处 佛教 6→6、佛法 15→15；“哲学”两章均 0；“例如”五蕴 43→42（第 166 行，见不改表 U6）、六处 42→42。</p></section>
<details><summary>用户原始 prompt（本批没有新的用户 prompt；项目总要求见 pt12u，点开查看）</summary><pre class="prompt">{esc(PROMPT)}</pre></details>'''
quotes=f'''<section><h2>一、照录用户要求与本批落实</h2>
<div class="rej"><div class="q">全程一批一批做，不要着急，细致认真的做，做的细，比做得快重要！像二次校对（二次翻译腔等问题）那些都很重要</div>
<p><b>落实</b>：第一遍后停下汇报，第二遍逐行重读第一遍的全部改动行；“二次翻译腔”单独计数（8 处），批量括注外移造成的“即”链另列“括注复查（即链）”（21 处），例：六处第 49 行“眼识即看，耳识即听，……意识即对法所缘的觉知”（一句六个“即”）→“眼识、耳识、鼻识、舌识、身识和意识，分别是看、听、嗅、尝、触，以及对法所缘的觉知”。</p></div>
<div class="rej"><div class="q">待决事项和规范每批都发（pt12u 要点，原文见收起的 prompt）</div>
<p><b>落实</b>：本批规范变更见第三节，待决 4 项及 B01 待决在本批的出现位置见第四节。</p></div>
<div class="rej"><div class="q">原始资料不齐就和我说。不需要到网上自己解决。应当用之前已经做好的包</div>
<p><b>落实</b>：只用 bd-package 的泰文、英文和 reader-kit；本批资料齐全，没有上网。</p></div></section>'''
bu_rows=[]
for i,(f,l,d,r) in enumerate([
 (FA,'19','<b>保留</b>','R13-1：泰文两处 พุทธธรรม，“佛陀的教法”“佛教教义”作“佛法”；只换词，不增内容。'),
 (FA,'81、345','<b>保留</b>','“无论如何”是 however 的误译，改“不过”。'),
 (SI,'460','<b>保留</b>','同上，“无论如何”误译。'),
 (FA,'471（注 3）','<b>保留</b>','法义更正：原译“将心法分为心、心所和色三部分”把色归入心法；英文是 citta、cetasika、rūpa 三分法。'),
 (FA+'、'+SI,'五蕴 129；六处 256、258、337、注 24、注 26','<b>保留</b>','概念统一：bhāvetabba／pariññeyya／pahātabba-dhamma 作应修习法／应遍知法／应断除法，与四圣谛章、词表 manual 条一致；只换译名。'),
 (SI,'696','<b>保留</b>','词表：“思想者”改“思考者”（PROJECT-PLAN B02 所列）。'),
 (FA,'438','<b>保留</b>','R12-6：原括号里的中文说明（无嗔即慈、中舍性亦称舍、身轻安指心所组成的轻安）移到句后，内容是原有的，不是补入。'),
 (SI,'418','<b>保留</b>','原括号“（泰语 อารยธรรม，字源为 ariya-dhamma）”移到分句，内容是原有的。'),
 ('两章','—','<b>结论</b>','第二遍逐条核对所有带“泰文／英文／原文／误译”理由的改动（15 条）和所有新文本明显变长的改动：没有依泰文／英文补入内容的情况，无需回退。'),
]): bu_rows.append((esc(f),esc(l),d,esc(r)))
butable=table('二、补译复核（RB01-1：只有误译、法义偏差或中文缺陷才依泰文／英文改）',bu_rows,('文件','行','决定','理由'))
keep_rows=[
 ('U1','经文引文（六处第 551–609 行等）','只修破折号、语序','保留原有文白，如“所受者，彼想”“皆缺乏灭尽之智”；尺度见待决 3。'),
 ('U2','中英混合括注：“diṭṭhi（梵语：dṛishṭi）”、注 55“（正精进 sammā-vāyāma……）”、经文列表“色（可见物）”','不改','前者是语种标注，后两者在经文或经文列表里；见待决 4。'),
 ('U3','五蕴第 325、330 行经文引文内“（sāsava；伴随着诸漏的）”“（chanda-rāga；……）”，第 256–264 行流程示意引文','不改','经文引文与示意块，按 U1 的尺度不动括注。'),
 ('U4','六处第 418 行“佛教由此兴起”、第 667 行“南传佛教”、注 41“指的就是佛教”及书名','不改','R13-1：泰文 พระพุทธศาสนา、宗派名、书名。'),
 ('U5','六处第 634 行“培育心的舍，即中舍”','不改','英文只说 equanimity，“中舍”是中译依泰文的既有说法；改动会碰法义，不属润色。'),
 ('U6','五蕴第 166 行删去一个“例如”','第一遍已报，维持','原句是不完整的“例如……”片段，改作“以……为例”的完整句；这是正文用语，不是出处体例（R14-2 不涉及）。第二遍改写句子时其余“例如”一律保留（五蕴第 345 行）。'),
 ('U7','“尊者作者”（五蕴第 238 行；六处第 457 行、注 4）','暂不改','B01 待决 2（作者称号）未定，见第四节。'),
 ('U8','并列“即”（五蕴 103、458，六处 281 两个分组、343、345 等）','不改','每句不超过两处，或属并列定义，读来自然。'),
 ('U9','六处标题第 117 行的并列引号顿号','不改','标题冻结。'),
]
keep=table('不改／暂不改（缘由与依据）',keep_rows,('编号','位置','决定','缘由'))
rules='''<section><h2>三、规范变更（本次交付）</h2><ul>
<li><b>RB02-1 括注外移不造“即”链</b>（新增，reader-style-guide）：一句里“即／也就是”不超过两个；超过时改列表同位、冒号定义、“指／意思是”或拆句；同位插入语不隔开主谓。</li>
<li><b>RB02-2 第二遍复读的重点</b>（新增）：第一遍新句子的翻译腔（“当……时”、主语被拆开、同一信息说两遍）单独登记“二次翻译腔”；改句子时保留原有“例如”。</li>
<li><b>应修习法／应遍知法／应断除法</b>：第一、二章统一，与四圣谛章一致（revision-guide B02 第 1 条）；是否定为全书硬性标准见待决 1。</li>
<li>reader-workflow 自查清单加一条（RB02-1）；revision-guide、reader-notes 增 B02 节；PROJECT-PLAN 状态改为“B01、B02 已交付，下一批 B03 等主 Agent 指令”。</li>
<li>词表本批不新增行：bhāvetabba-dhamma、pariññeyya-dhamma 的 manual 条已写“应修习法”“应遍知法”；“思考者”已在词表。</li></ul></section>'''
pend_rows=[
 ('1','bhāvetabba／pariññeyya／pahātabba-dhamma 译名','第一、二章已统一为应修习法／应遍知法／应断除法（与四圣谛章一致）；词表 manual 条目前写“依句法可作应培育之法／应修习的法”，留了弹性','A 定为全书硬性标准，后续各批照改；B 保留词表弹性','建议 A'),
 ('2','samāpannassa-paññā 两种译法','六处附注 2.2（第 392 行）作“成就者的智慧”，附录一（第 686 行）作“入定者的智慧”','A 统一为“入定者的智慧”；B 统一为“成就者的智慧”；C 保留（两处语境不同：前者引阿毗达摩定义，后者讲字面义）','建议 A 或 C，请用户定'),
 ('3','经文引文的处理尺度','本批只修破折号和语序，原有文白（“所受者，彼想”“皆缺乏灭尽之智”）未动','A 维持这个尺度；B 引文也改白话（RB01-2 方式）','建议 A'),
 ('4','中英混合括注','“diṭṭhi（梵语：dṛishṭi）”、注 55“（正精进 sammā-vāyāma……）”、经文列表“色（可见物）”','A 保留；B 按 R12-6 移出中文','建议 A'),
]
b01_rows=[
 ('B01-1 游行','—','本批没有出现'),
 ('B01-2 作者称号','五蕴第 238 行（附注 1.1 译者注）；六处第 457 行（附注 2.3 译者注）、第 757 行（注 4）','“尊者作者”3 处，未改，待 B01 待决 2 定后一并处理'),
 ('B01-3～8','—','本批没有出现（中文译者前言、花括号页码、attributes 偈、成立年份、第三章“例如→如”、intro-MW 第 83／86 行均不在本批文件）'),
]
pend=table('四、本批待决事项（B02）',pend_rows,('#','事项','说明','选项','建议'))+table('B01 待决事项在本批的出现位置（B01 待决 8 项仍未定）',b01_rows,('B01 待决','本批位置','处理'))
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
p2a=arts(p2,P1,HEAD); ab=arts(A,BASE,HEAD)
doc=(f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>m-review-reader-B02 润色对照</title><style>{style}</style></head><body>'
 +summary+quotes+butable+keep+rules+pend
 +f'<section><h2>五、第二遍复读改动单独对照（{P1} → {HEAD}，{len(p2a)} 段，{len(p2)} 条）</h2></section>'+''.join(p2a)
 +f'<section><h2>六、B02 全部逐段对照（{BASE} → {HEAD}，{len(ab)} 段；两遍合并）</h2></section>'+''.join(ab)+'</body></html>')
open(OUT,'w',encoding='utf-8').write(doc)
print('ok',len(p2a),len(ab),os.path.getsize(OUT))
