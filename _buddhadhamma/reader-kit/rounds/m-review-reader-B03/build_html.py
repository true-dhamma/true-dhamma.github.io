#!/usr/bin/env python3
import sys, subprocess, html, json, collections, os
sys.path.insert(0, '/workspace/bd-audit/tools')
from render_review_diff import render_pair, CSS, strip_generated
REPO='/workspace/true-dhamma'; BASE='530a954'; P1='5c054c2'
OUT=sys.argv[1]; HEAD=sys.argv[2]
esc=html.escape
A=json.load(open('/workspace/reader-work/m-review-reader-B03/applied.json'))
PROMPT=open('/workspace/reader-work/m-review-reader-B03/pt12u.txt',encoding='utf-8').read()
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
def occ(L):
    d=collections.Counter()
    for e in L: d[e['cat']]+=e.get('count',1) or 1
    return d,sum(d.values())
o1,n1=occ(p1); o2,n2=occ(p2)
def arts(L,base,newrev):
    out=[]
    for fn in sorted({e['file'] for e in L}):
        path=f'_buddhadhamma/{fn}'
        old=git_show(base,path).split('\n'); new=git_show(newrev,path).split('\n')
        assert len(old)==len(new),(fn,len(old),len(new))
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
summary=f'''<h1>《佛法》读者润色 · B03（第四章 缘起）</h1>
<section><p>分支 m-review-reader-B03：<code>{BASE}</code> → 第一遍 <code>{P1}</code> → 第二遍 <code>{HEAD}</code>。全部本地提交，未推送。没有开始 B04。</p>
<p><b>第一遍 {len(p1)} 条、{n1} 处</b>（条数：{cats(c1)}；处数与条数不同处：括注（R12-6）141 条／145 处，经文字句 52 条／57 处）。</p>
<p><b>第二遍复读 {len(p2)} 条、{n2} 处</b>（条数：{cats(c2)}；处数与条数不同处：经文字句 2 条／6 处，因“一种被束缚的感受”“一种解脱的感受”各出现三次）。第二遍把第一遍改过的 524 行逐行重读：即链改写 14 处、二次翻译腔 11 处、经文字句 2 条 6 处、标点 2 处、措辞 1 处。合计净改动 {len(A)} 条、{n1+n2} 处。</p>
<p>校验（第二遍后）：Kramdown 0 警告；脚注 2120/2120；AIPali 3300；内链 4325；硬换行 1540；列表项 2485；逐行拉丁词 0 违规（白名单无新增）；DOM 骨架 md5 与基线相同；标题、图片未动；wenyan_scan 候选逐条判断（均为现代用法：即、则、若、之中、之后、之所以、之处）。“例如”“参见”“另参见”“对照”净变化为 0；“佛教”15→13、“佛法”34→34、“哲学”3→3。</p></section>
<details><summary>用户原始 prompt（本批没有新的用户 prompt；项目总要求见 pt12u，点开查看）</summary><pre class="prompt">{esc(PROMPT)}</pre></details>'''
quotes=f'''<section><h2>一、照录用户要求与本批落实</h2>
<div class="rej"><div class="q">全程一批一批做，不要着急，细致认真的做，做的细，比做得快重要！像二次校对（二次翻译腔等问题）那些都很重要</div>
<p><b>落实</b>：第一遍后停下汇报，第二遍只重读第一遍改过的 524 行及其上下文，不批量机械替换。“二次翻译腔”单独计数（11 处），批量括注外移造成的“即”链另列“括注复查（即链）”（14 处）。例如第 692 行“全部行为，即业有，是主动的过程；……生命状况，即生有，是被动的过程”→“全部行为是主动的过程，称为业有；……生命状况是被动的过程，称为生有”。第 154、707、867 行是去掉“当”后留下悬挂的“时”，已改成完整分句。</p></div>
<div class="rej"><div class="q">待决事项和规范每批都发（pt12u 要点，原文见收起的 prompt）</div>
<p><b>落实</b>：本批规范变更见第三节；B03 新待决 5 项，以及仍未定的 B01、B02 待决在本批的出现位置，见第四节。没有把待决事项汇总掉。</p></div>
<div class="rej"><div class="q">原始资料不齐就和我说。不需要到网上自己解决。应当用之前已经做好的包</div>
<p><b>落实</b>：只用 bd-package 的泰文、英文和 reader-kit；没有上网。从“中道教法与中道的关系”起的附录大部分不在泰文第 4 章（泰文在第 12 章），这部分主要靠英文核对，已列入本批待决 4。</p></div>
<div class="rej"><div class="q">是润色，不是补译。</div>
<p><b>落实</b>：见第二节补译复核。依泰文／英文改动的条目都属误译、否定读反或用词对齐，没有补入原文没有的内容。</p></div>
<p>本批没有否定或部分否定的用户条目。</p></section>'''
bu_rows=[]
for i,(l,d,r) in enumerate([
 ('600、605','<b>保留</b>','语义更正：原译“以至于人们可以说”把经义的否定读反；经文是最初边际不可知，故作“人们无法说”。只改关联词。'),
 ('1699','<b>保留</b>','语义更正：泰文 โดยไม่ต้องออกชื่อครบ，是“不必把三者一一列出”，不是“分别指称”；同段复注并列依 แต่ก็ไม่มากแห่ง 作“不过这种情形也不多见”。'),
 ('1059、1088','<b>保留</b>','依泰文 อย่างที่ผู้ถูกเวทนาทิ่มแทงรู้สึก 作“像被感受刺痛的人那样”；只改比喻用语。'),
 ('314','<b>保留</b>','R13-1：泰文 ตามหลักพุทธธรรม，原“佛教教义”改“按照佛法”。'),
 ('230','<b>保留</b>','R13-1：泰文 ผู้เริ่มศึกษา，“佛教新手”改“初学者”。'),
 ('1822','<b>保留</b>','R12-10：原文“爱这一类的执取”与同段“爱、慢、见三类执着”不一致，改“执着”；不是补译。'),
 ('—','<b>结论</b>','第二遍复核所有带“泰文／英文／原文／误译”理由的改动，以及明显变长的新文本：没有依泰文／英文补入内容的情况，无需回退。'),
]): bu_rows.append((esc(l),d,esc(r)))
butable=table('二、补译复核（RB01-1：只有误译、法义偏差或中文缺陷才依泰文／英文改）',bu_rows,('行','决定','理由'))
keep_rows=[
 ('U1','经文引文（第 132 行“漏之生起，无明随之生起”等）','只按规则 37 作轻改（破折号、当……时、冠词）','原有文白不动；尺度见 B02 待决 3。'),
 ('U2','经文、公式、术语表里的中英混合括注：第 192 行“苦依”；第 1325 行“轻安（passaddhi，“放松”）”；第 1627 行 tathatā 释义；第 1644 行“（samudaya；苦的因）”“（nidāna；‘源头’）”；第 1805 行术语表；第 1854–1865 行阿毗达摩公式（如“名（nāma）（心）”）；第 1428–1436、1487–1495 行图示（= …）；注 32、33 的“=”定义','不改','与 B02 待决 4 同类，待用户定后再处理。'),
 ('U3','全书“=”记法','不改','B01 U7，未解冻。'),
 ('U4','“哲学”3 处','不改','R14-1：解冻后仍逐处判断，这 3 处语境合适，保留。'),
 ('U5','其余“佛教”13 处（第 1396、1629、1676、1707、1755 行及注 21、64、111 等）','不改','R13-1：对照泰文／英文，这些是佛教圈子、佛教学习者、佛教目标等，不宜改成“佛法”。'),
 ('U6','注 20“压力、冲突、逼迫”','暂不改','可能是在罗列英文 pressure、conflict、oppression；是否套用规则 27（压力→逼迫）见本批待决 3。'),
 ('U7','注 65“对五蕴中一个或多个的执着”','不改','属一般执着，不是 upādāna。'),
 ('U8','尊者、游方／游方者／游方僧','暂不改','B01 待决，见第四节。注 124、133 经名链接里的“游方者”在冻结 URL 中，本来就不能改。'),
 ('U9','拉丁拼写 dhammāniyāmatā（第 1554 行、注 120）与他处 dhammaniyāmatā','暂不改','拉丁属冻结项，见本批待决 1。'),
 ('U10','第 1911 行正文“不善根”与第 1895 行公式“善根”','不改内容','可能对不上，见本批待决 2。'),
 ('U11','注 53','不改','用户先前谈过“注 53”；本章此注原样未动，见本批待决 5。'),
]
keep=table('不改／暂不改（缘由与依据）',keep_rows,('编号','位置','决定','缘由'))
rules='''<section><h2>三、规范变更（本次交付）</h2><ul>
<li>本批没有新增独立规则编号。沿用 RB02-1（一句里“即／也就是”不超过两个，同位语不隔开主谓）、RB02-2（第二遍登记“二次翻译腔”）、R12-6／7、R13-1、R14-1／2／3、R12-10、RB01-1。</li>
<li><b>RB02-2 补记</b>（reader-style-guide）：去掉“当……时”的“当”后，不要留下悬挂的“时”；第一遍改完后仍在的“进行造作／进行认知”“加以解读／加以扩展／加以总结”，第二遍删去“进行／加以”。reader-workflow 自查清单已补上这两点。</li>
<li>revision-guide、reader-notes 增 B03 节；PROJECT-PLAN 状态改为“B01、B02、B03 已交付，下一批 B04 等主 Agent 指令”。</li>
<li>词表本批不新增行。执取／执着按既有 R12-10 逐处核对，不改词表定义。</li></ul></section>'''
pend_rows=[
 ('1','dhammāniyāmatā 与 dhammaniyāmatā','第 1554 行和注 120 写作 dhammāniyāmatā，同章他处（第 1564、1568、1572、1576、1623、1672、1721 行等）写作 dhammaniyāmatā。拉丁属冻结项，未改。','A 统一为 dhammaniyāmatā（与三藏拼法一致），登记 latin-allow.json；B 保留两形，视作原书已有的不同转写','建议 A，请用户定'),
 ('2','第 1911 行“不善根”与第 1895 行公式“善根”','“异熟心与唯作心”一节，公式第一行是“善根（kusala-mūla）缘行”；正文说这部分“也可以从不善根作为行的条件开始；若是后者，则只发生在七种不善异熟心中”。内容未改。','A 核对泰文／英文本节公式是否缺“不善根”一行，再决定是否改正文或公式；B 维持现状，视作正文在补充说明公式未写出的情况','请用户或主 Agent 对照原书定'),
 ('3','注 20“压力、冲突、逼迫”','行苦的三个方面写成“压力、冲突、逼迫、不安、不圆满”，像是在罗列英文 pressure、conflict、oppression 等，故未套用规则 27（压力→逼迫）。','A 视为术语枚举，维持；B 按规则 27 改掉“压力”','建议 A，请用户定'),
 ('4','附录的泰文出处','从“中道教法与中道的关系”起的附录，大部分不在泰文第 4 章（泰文在第 12 章）；章末术语附录泰文有（约 TH L2612–2617）。本批这部分主要靠英文核对，没有另去取第 12 章泰文（按“不自行到网上解决、用已做好的包”）。','A 下一批或本批补核时改用包裹里第 12 章泰文复核附录；B 维持以英文为准','建议 A'),
 ('5','注 53 未动','本章注 53 是译者注，解释“通过眼睛所知”与“通过意门”。用户先前谈过“注 53”（reader-14 恢复“例如：”体例和“误印”），为避免越界，本章此注原样未动。','A 确认本章注 53 与先前那条不是同一条，可按普通脚注在以后批次润色；B 继续保持不动','建议 A，请用户确认'),
]
b02_rows=[
 ('B02-1 应修习法／应遍知法／应断除法是否全书硬性统一','本批未出现这些译名','无对应改动，待决仍未定'),
 ('B02-2 samāpannassa-paññā 两种译法','本批未出现','无对应改动，待决仍未定'),
 ('B02-3 经文引文的处理尺度','第 132 行“漏之生起，无明随之生起；诸漏灭，则无明灭”等，只按规则 37 轻改，原有文白未动','维持 B02 建议 A 的尺度，待用户定'),
 ('B02-4 中英混合括注','见上表 U2：第 192、1325、1627、1644、1805、1854–1865、1428–1436、1487–1495 行及注 32、33','未改，待用户定'),
]
b01_rows=[
 ('B01-1 游行／游方','第 1148、1163 行“游方者”；第 1723 行“游方僧（paribbājaka）”；注 124、133 经名链接含“须深游方者经”（URL 冻结，不能改）。本章没有“游行”。','未改，待 B01 待决 1 定后一并处理'),
 ('B01-2 作者称号／尊者','作者：第 1507、1511、1513、1520、1522、1539 行及注 113“尊者觉音”。弟子称谓：第 183 行尊者阿难、第 746、1697 行尊者舍利弗、第 1711 行尊者谶摩长老尼、第 1723 行尊者须深、注 148 尊者阿那律。经文呼语：第 659 行“尊者”。','未改，待 B01 待决 2 定后一并处理'),
 ('B01-3 中文译者前言','—','本批没有出现'),
 ('B01-4 花括号页码','—','本批没有出现'),
 ('B01-5 attributes 偈','—','本批没有出现'),
 ('B01-6 成立年份','—','本批没有出现'),
 ('B01-7 第三章 6 处“例如→如”','—','本批没有出现'),
 ('B01-8 intro-MW 第 83／86 行','—','本批没有出现'),
]
pend=table('四、本批待决事项（B03）',pend_rows,('#','事项','说明','选项','建议'))+table('B02 待决事项在本批的出现位置（B02 待决 4 项仍未定）',b02_rows,('B02 待决','本批位置','处理'))+table('B01 待决事项在本批的出现位置（B01 待决 8 项仍未定）',b01_rows,('B01 待决','本批位置','处理'))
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
print('building arts...', flush=True)
p2a=arts(p2,P1,HEAD); ab=arts(A,BASE,HEAD)
doc=(f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>m-review-reader-B03 润色对照</title><style>{style}</style></head><body>'
 +summary+quotes+butable+keep+rules+pend
 +f'<section><h2>五、第二遍复读改动单独对照（{P1} → {HEAD}，{len(p2a)} 段，{len(p2)} 条）</h2></section>'+''.join(p2a)
 +f'<section><h2>六、B03 全部逐段对照（{BASE} → {HEAD}，{len(ab)} 段；两遍合并）</h2></section>'+''.join(ab)+'</body></html>')
open(OUT,'w',encoding='utf-8').write(doc)
print('ok',len(p2a),len(ab),os.path.getsize(OUT))
