"""E00 review HTML：基线 reader-e-s1，逐行紧凑 diff，标注专家7意见编号与处置。
用法（在仓库根）：python3 true-dhamma.github.io/_buddhadhamma/reader-kit/rounds/reader-e/stage-2/e00/build_html.py"""
import subprocess,re,json,sys,collections,difflib,os,glob
from html import escape
R='/home/claude/bdcn/'; BK=R+'true-dhamma.github.io/_buddhadhamma/'
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,BK+'reader-kit/tools'); from render_review_diff import render_pair,CSS
REC=[json.loads(l) for l in open(HERE+'/applied.jsonl')]
DISP={}
for l in open(HERE+'/dispositions.tsv').read().split('\n')[1:]:
    if l.strip(): p=l.split('\t'); DISP[p[0]]=(p[1],p[2])
SPEC=[json.loads(l) for l in open(HERE+'/spec-changes.jsonl')]
byline=collections.defaultdict(list)
for r in REC: byline[(r['file'],r['line'])].append(r)
def chno(f):
    for r in REC:
        if r['file']==f:
            m=re.search(r'sp7-(ch(\d+)|intr|post|p7e\d)',r['ids'][0])
            if m and m.group(2): return int(m.group(2))
            return {'intr':0}.get(m.group(1),99) if m else 99
    return 99
files=[os.path.basename(f) for f in sorted(glob.glob(BK+'*.md'))]
def simp(s): return re.sub(r'\]\(https?://[^)]*\)(\{:[^}]*\})?',']',s)
def windows(a,b,C=36):
    seq=[]
    for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if op=='equal': seq.append(('e',a[i:j]))
        else:
            if j>i: seq.append(('d',a[i:j]))
            if l>k: seq.append(('i',b[k:l]))
    out=[]
    for idx,(t,x) in enumerate(seq):
        if t=='e':
            first=idx==0; last=idx==len(seq)-1
            if len(x)<=2*C+6 and not first and not last: out.append(escape(x))
            elif first: out.append(('…' if len(x)>C else '')+escape(x[-C:]))
            elif last: out.append(escape(x[:C])+('…' if len(x)>C else ''))
            else: out.append(escape(x[:C])+'<span class="gap"> … </span>'+escape(x[-C:]))
        elif t=='d': out.append('<span class="diff-del">'+escape(x)+'</span>')
        else: out.append('<span class="diff-ins">'+escape(x)+'</span>')
    return ''.join(out)
chap=[];total=0;cnt=collections.Counter()
for fn in files:
    old=subprocess.run(['git','-C',R+'true-dhamma.github.io','show','reader-e-s1:_buddhadhamma/'+fn],capture_output=True,text=True).stdout.split('\n')
    new=open(BK+fn).read().split('\n')
    if old==new or len(old)<2: continue
    m=re.search(r'^title:\s*"?(.*?)"?\s*$',open(BK+fn).read(),re.M); title=m.group(1).split("|")[0].strip() if m else fn
    rows=[]
    for i,(a,b) in enumerate(zip(old,new),1):
        if a==b: continue
        rs=byline.get((fn,i),[])
        ids=[];notes=[]
        for r in rs:
            for x in r['ids']:
                if x not in ids: ids.append(x)
            if r['reason'] not in notes: notes.append(r['reason'])
        tags=[]
        for x in ids:
            d=DISP.get(x,('',''))[0] or DISP.get(x.split('#')[0],('',''))[0]
            tags.append((x,'p' if d=='部分认同并改' else ''))
        if a.lstrip().startswith('\\[') or a.lstrip().startswith('> \\['): tags.append(('脚注','t'))
        if any('N 遍' in n for n in notes): tags.append(('通读修正','t'))
        L,Rr,_=render_pair(simp(a),simp(b))
        rows.append((i,tags,windows(simp(a),simp(b)),L,Rr,notes))
    total+=len(rows); chap.append((chno(fn),fn,title,rows))
chap.sort(key=lambda x:(x[0],x[1]))
nd=collections.Counter(v[0] for v in DISP.values())
h=['<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Reader-E E00 专家7 巴利意见 review</title><style>',
'body{background:#0f1419;color:#e7ecf1;font:15px/1.7 system-ui,"PingFang SC","Noto Sans CJK SC",sans-serif;margin:0;padding:20px;max-width:1100px}h1{font-size:1.35rem}h2{font-size:1.1rem;margin-top:2rem;border-bottom:1px solid #2a3440;padding-bottom:.3rem}.muted{color:#9aa7b5}a{color:#8cc4ff}',
'.row{border:1px solid #2a3440;border-radius:8px;margin:.6rem 0;padding:.5rem .8rem;background:#121820}.ln{color:#7aa2d4;font:12px ui-monospace,monospace;margin-right:.5rem}.tag{display:inline-block;background:#1e3a2f;color:#9fdfb8;padding:0 7px;border-radius:999px;font-size:12px;margin-right:4px}.tag.t{background:#3a2f1e;color:#f0c890}.tag.p{background:#2f2a46;color:#c8bdf5}.gap{color:#6b7785}',
'.w{margin-top:.25rem}details{margin-top:.3rem}summary{cursor:pointer;color:#9aa7b5;font-size:13px}.full{display:grid;grid-template-columns:1fr 1fr;gap:10px;font-size:13.5px}.full div{background:#0b1015;padding:6px 8px;border-radius:6px}.note{color:#b8c4d0;font-size:13px;margin-top:.2rem}.toc{columns:2;font-size:14px}table{border-collapse:collapse;font-size:13.5px}td,th{border:1px solid #2a3440;padding:3px 8px;vertical-align:top}',CSS,'</style></head><body>']
h.append('<h1>Reader-E E00：专家7 全书巴利意见 review</h1>')
h.append(f'<p class="muted">基线：reader-e-s1（阶段一提交 fc87e1f）。{len(chap)} 个文件、{total} 行改动，书稿行数不变。意见 {sum(nd.values())} 条：认同并改 {nd["认同并改"]}、部分认同并改 {nd["部分认同并改"]}、否决 {nd["否决"]}（全表见 dispositions.tsv）。每行先给紧凑 diff（红删绿增，“…”为省略的不变文字），下面一行灰字是改动理由，点“整段对照”看全段。绿色标签是意见编号，紫色＝部分认同，橙色＝脚注或通读时补的修正。</p>')
h.append('<h2>否决的 8 条</h2><table><tr><th>编号</th><th>理由</th></tr>'+''.join(f'<tr><td>{escape(k)}</td><td>{escape(v[1])}</td></tr>' for k,v in DISP.items() if v[0]=='否决')+'</table>')
h.append('<h2>规范与词表改动</h2><table><tr><th>编号</th><th>文件</th><th>改动</th></tr>'+''.join(f'<tr><td>{escape("、".join(s["ids"]))}</td><td>{escape(s["file"])} L{s["line"]}</td><td>{escape(s["reason"])}<br><del>{escape(s["old"])}</del><br><ins>{escape(s["new"])}</ins></td></tr>' for s in SPEC)+'</table>')
h.append('<h2>目录</h2><div class="toc">'+''.join(f'<div><a href="#{escape(fn)}">{escape(t)}</a> <span class="muted">{len(r)}</span></div>' for _,fn,t,r in chap)+'</div>')
for _,fn,t,rows in chap:
    h.append(f'<h2 id="{escape(fn)}">{escape(t)} <span class="muted">（{escape(fn)}，{len(rows)} 行）</span></h2>')
    for i,tags,w,L,Rr,notes in rows:
        tg=''.join(f'<span class="tag{" "+c if c else ""}">{escape(x)}</span>' for x,c in tags)
        nt='<div class="note">'+escape('；'.join(notes))+'</div>' if notes else ''
        h.append(f'<div class="row" id="{escape(fn)}-{i}"><span class="ln">{i}</span>{tg}<div class="w">{w}</div>{nt}<details><summary>整段对照</summary><div class="full"><div>{L}</div><div>{Rr}</div></div></details></div>')
h.append('</body></html>')
out=HERE+'/review-e00.html'
open(out,'w').write('\n'.join(h)); print(out,len(chap),total,sum(1 for c in chap for r in c[3] if not r[5]),'rows without record')
