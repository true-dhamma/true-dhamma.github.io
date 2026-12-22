#!/usr/bin/env python3
"""Reader 批次冻结项校验：比较 base(git rev) 与工作区 43MD。只读。
用法: frozen_check.py <repo> <base-rev> [--allow latin-allow.json] [--frozen-allow frozen-allow.json]
（Reader-E：基线换成 D 结束提交，用 --allow tools/latin-allow-e.json --frozen-allow tools/frozen-allow-e.json；不给 --frozen-allow 时读同目录 frozen-allow.json）
R027（佛法/佛教计数）自 m-review-reader-13、R039/K4（哲学计数）自 m-review-reader-14 起均不再强制，只报告。
拉丁词冻结仍强制；经用户批准的拉丁词改动登记在 latin-allow.json：
  [{"file":"x.md","line":N,"before":[...sorted tokens],"after":[...],"round":"...","why":"..."}]
2026-12-11（Reader-D 辅Agent）增补，均为额外检查，原有检查不变：
  - refs：逐行比对「拉丁缩写＋数字」经号／页码记号（如 MN 24、M i 149-150、SN 12.15、Vism. 517-586），
    补上纯数字改动（MN 24→MN 25）拉丁检查抓不到的缺口；链接目标另由 urls 检查。
  - 经 User 批准的标题解冻、经号改动、有序列表重新编号（kind=list_renumber）与整行删除（kind=line_delete，按基线行号与原文核对）登记在同目录 frozen-allow.json（总是自动读取）：
    {"kind":"headings","file":"x.md","before":"## 旧","after":"## 新","round":"...","approved_by":"...","why":"..."}
    {"kind":"refs","file":"x.md","line":N,"before":[...sorted],"after":[...],"round":"...","approved_by":"...","why":"..."}
    {"kind":"line_insert","file":"x.md","line":N(现稿行号),"text":"整行原文","round":"...","approved_by":"...","why":"..."}
    {"kind":"frontmatter","file":"x.md","before":"基线 front matter 整段","after":"现稿整段","round":"...","approved_by":"...","why":"..."}"""
import re,subprocess,sys,collections,json,os
repo,base=sys.argv[1],sys.argv[2]
ALLOW=[]
if '--allow' in sys.argv: ALLOW=json.load(open(sys.argv[sys.argv.index('--allow')+1]))
NONENF={'r027_r039'}
_fa=sys.argv[sys.argv.index('--frozen-allow')+1] if '--frozen-allow' in sys.argv else os.path.join(os.path.dirname(os.path.abspath(__file__)),'frozen-allow.json')  # Reader-E：--frozen-allow tools/frozen-allow-e.json
FALLOW=json.load(open(_fa,encoding='utf-8')) if os.path.exists(_fa) else []
REF=re.compile(r"(?<![A-Za-zÀ-ɏḀ-ỿ])[A-Za-zÀ-ɏḀ-ỿ][A-Za-zÀ-ɏḀ-ỿ.]*\.?\s?(?:[ivxlIVXL]{1,5}\.?\s?)?\d+(?:\s?[.:\-–,]\s?\d+)*")
STRIP=re.compile(r'\]\([^)]*\)|\{:[^}]*\}')
def git_show(p):return subprocess.run(['git','-C',repo,'show',f'{base}:{p}'],capture_output=True,text=True).stdout
files=sorted(f for f in os.listdir(f'{repo}/_buddhadhamma') if f.endswith('.md'))
LAT=re.compile(r"[A-Za-zÀ-ɏḀ-ỿ][A-Za-zÀ-ɏḀ-ỿ\u0300-\u036f'’\-]*")
def metrics(t):
    L=t.split('\n')
    m=collections.OrderedDict()
    m['lines']=len(L)
    m['fn_ref']=len(re.findall(r'id="fr-fn\d+"',t)); m['fn_def']=len(re.findall(r'id="fn-fn\d+"',t))
    m['aipali']=len(re.findall(r'\]\(https://aipali\.true-dhamma\.com',t))
    m['internal_links']=len(re.findall(r'\]\((?:#|\./|\.\./|/)[^)]*\)',t))
    m['urls']=sorted(re.findall(r'\]\(([^)]*)\)',t))
    m['ids']=sorted(re.findall(r'\{:[^}]*\}',t))
    m['hard_breaks']=[i for i,l in enumerate(L) if l.endswith('  ') and l.strip()]
    m['list_items']=[i for i,l in enumerate(L) if re.match(r'\s*(?:[*+-]|\d+\.)\s+',l)]
    m['list_markers']=[re.match(r'(?:\s*>)*\s*(?:[*+-]|\d+\.)\s*',l).group(0) for l in L if re.match(r'(?:\s*>)*\s*(?:[*+-]|\d+\.)\s+',l)]  # D11 起含引用块内列表
    m['headings']=[l for l in L if re.match(r'#{1,6} ',l)]
    m['quote_lines']=[i for i,l in enumerate(L) if l.lstrip().startswith('>')]
    m['blank_lines']=[i for i,l in enumerate(L) if not l.strip()]
    m['images']=[l for l in L if '![' in l]
    m['latin_per_line']=[sorted(LAT.findall(re.sub(r'\]\([^)]*\)|\{:[^}]*\}','',l))) for l in L]
    m['refs']=[sorted(REF.findall(STRIP.sub('',l))) for l in L]
    m['speaker']=sorted(re.findall(r'〔[^〕]{1,8}：〕',t))
    m['r027_r039']={k:t.count(k) for k in ['佛教','佛法','哲学']}
    m['frontmatter']=t.split('\n---\n')[0] if t.startswith('---') else ''
    return m
bad=[];tot=collections.Counter();changed=[];r027={};allowed=[];spk_added={};f_allowed=[]
for f in files:
    p=f'_buddhadhamma/{f}'; b=git_show(p); w=open(f'{repo}/{p}').read()
    # User 特批删除整行（frozen-allow kind=line_delete）：按基线行号与原文逐字核对后，从基线中去掉该行再比较
    for a in sorted((a for a in FALLOW if a.get('kind')=='line_delete' and a['file']==f),key=lambda a:-a['line']):
        BL=b.split('\n'); WL=w.split('\n')
        if len(WL)==len(BL) and WL[a['line']-1:a['line']]==[a['text']]: continue  # 尚未删除（如旧检出），不放行也不报
        if 0<a['line']<=len(BL) and BL[a['line']-1]==a['text']:
            del BL[a['line']-1]; b='\n'.join(BL); f_allowed.append((f,'line_delete',a['line']))
        else: bad.append((f,'line_delete',f"base line {a['line']} mismatch"))
    # User 特批新增整行（frozen-allow kind=line_insert，line 为现稿行号）：现稿该行与登记文字逐字相同时，先从现稿去掉再比较（按行号从大到小）
    for a in sorted((a for a in FALLOW if a.get('kind')=='line_insert' and a['file']==f),key=lambda a:-a['line']):
        WL=w.split('\n')
        if 0<a['line']<=len(WL) and WL[a['line']-1]==a['text']:
            del WL[a['line']-1]; w='\n'.join(WL); f_allowed.append((f,'line_insert',a['line']))
        elif len(WL)==len(b.split('\n')): continue  # 尚未插入，不放行也不报
        else: bad.append((f,'line_insert',f"now line {a['line']} mismatch"))
    mb,mw=metrics(b),metrics(w)
    for k in ['fn_ref','fn_def','aipali','internal_links']: tot[k]+=mw[k]
    tot['hard_breaks']+=len(mw['hard_breaks']); tot['list_items']+=len(mw['list_items'])
    if b!=w: changed.append(f)
    if mb['r027_r039']!=mw['r027_r039']: r027[f]={'base':mb['r027_r039'],'now':mw['r027_r039']}
    for k in mb:
        if k in NONENF: continue
        if mb[k]!=mw[k]:
            if k=='latin_per_line':
                d=[]
                for i,(x,y) in enumerate(zip(mb[k],mw[k])):
                    if x==y: continue
                    ok=any(a['file']==f and a['line']==i+1 and sorted(a['before'])==x and sorted(a['after'])==y for a in ALLOW)
                    if ok: allowed.append((f,i+1))
                    else: d.append(i+1)
                if d: bad.append((f,k,d[:10]))
            elif k=='refs':
                d=[]
                for i,(x,y) in enumerate(zip(mb[k],mw[k])):
                    if x==y: continue
                    ok=any(a.get('kind')=='refs' and a['file']==f and a['line']==i+1 and sorted(a['before'])==x and sorted(a['after'])==y for a in FALLOW)
                    if ok: f_allowed.append((f,'refs',i+1))
                    else: d.append(i+1)
                if d: bad.append((f,k,d[:10]))
            elif k=='frontmatter' and any(a.get('kind')=='frontmatter' and a['file']==f and a['before']==mb[k] and a['after']==mw[k] for a in FALLOW):
                # User 特批改页面 front matter（frozen-allow kind=frontmatter，按基线与现稿整段核对；如 2026-12-19 附录标题去巴利）
                f_allowed.append((f,'frontmatter',1))
            elif k=='headings' and len(mb[k])==len(mw[k]):
                d=[]
                for x,y in zip(mb[k],mw[k]):
                    if x==y: continue
                    ok=any(a.get('kind')=='headings' and a['file']==f and a['before']==x and a['after']==y for a in FALLOW)
                    if ok: f_allowed.append((f,'headings',y))
                    else: d.append(f'{x} -> {y}')
                if d: bad.append((f,k,d[:10]))
            elif k=='images' and len(mb[k])==len(mw[k]):
                # User 特批改图片替代文字（frozen-allow kind=image_alt，按 file+before+after 整行核对；如 2026-12-20 P-096 离欲→离贪）
                d=[]
                for x,y in zip(mb[k],mw[k]):
                    if x==y: continue
                    ok=any(a.get('kind')=='image_alt' and a['file']==f and a['before']==x and a['after']==y for a in FALLOW)
                    if ok: f_allowed.append((f,'image_alt',y[:60]))
                    else: d.append(f'{x[:60]} -> {y[:60]}')
                if d: bad.append((f,k,d[:10]))
            elif k=='ids' and len(mb[k])==len(mw[k]):
                # 图表重绘后 SVG 尺寸同步（frozen-allow kind=image_size，按 file+before+after 逐条核对；只许 width/height 数值变，如 2026-12-22 img02）
                gone=collections.Counter(mb[k])-collections.Counter(mw[k]); new=collections.Counter(mw[k])-collections.Counter(mb[k])
                norm=lambda s: re.sub(r'(width|height)="\d+"',r'\1="N"',s)
                d=[]
                for x in gone.elements():
                    a=[a for a in FALLOW if a.get('kind')=='image_size' and a['file']==f and a['before']==x and new[a['after']]>0 and norm(x)==norm(a['after'])]
                    if a: new[a[0]['after']]-=1; f_allowed.append((f,'image_size',a[0]['after'][:60]))
                    else: d.append(x[:60])
                if d or +new: bad.append((f,k,d[:10] or 'unmatched new attr'))
            elif k=='urls' and len(mb[k])==len(mw[k]):
                # User 特批改链接目标（frozen-allow kind=url_change，按 file+before+after 逐条核对；如 2026-12-14 AIPali 标题改动后的新锚点）
                gone=collections.Counter(mb[k])-collections.Counter(mw[k]); new=collections.Counter(mw[k])-collections.Counter(mb[k])
                d=[]
                for x in gone.elements():
                    a=[a for a in FALLOW if a.get('kind')=='url_change' and a['file']==f and a['before']==x and new[a['after']]>0]
                    if a: new[a[0]['after']]-=1; f_allowed.append((f,'url_change',a[0]['after'][-60:]))
                    else: d.append(x[-60:])
                if d or +new: bad.append((f,k,d[:10] or 'unmatched new url'))
            elif k=='list_markers' and len(mb[k])==len(mw[k]):
                # 有序列表重新编号（User 特批，frozen-allow kind=list_renumber）：只许数字变，前缀与总宽度不变
                d=[]
                for x,y in zip(mb[k],mw[k]):
                    if x==y: continue
                    ok=(re.sub(r'\d+','N',x).rstrip()==re.sub(r'\d+','N',y).rstrip() and len(x)==len(y)
                        and any(a.get('kind')=='list_renumber' and a['file'] in (f,'*') for a in FALLOW))
                    if ok: f_allowed.append((f,'list_renumber',y.strip()))
                    else: d.append(f'{x!r} -> {y!r}')
                if d: bad.append((f,k,d[:10]))
            elif k=='hard_breaks' and any(a.get('kind')=='hard_breaks' and a['file']==f and a['before']==mb[k] and a['after']==mw[k] for a in FALLOW):
                # User 特批调整硬换行位置（frozen-allow kind=hard_breaks，按基线与现稿的硬换行行号列表整体核对）
                f_allowed.append((f,'hard_breaks',sorted(set(mb[k])^set(mw[k]))))
            elif k=='speaker':
                # S5（T40-10）起允许新增 〔X：〕 说话人标签；基线已有的标签不得减少或改动
                # 2026-12-12 User 批准说话人标签解冻（frozen-allow kind=speaker_unfreeze）：标签文字可改，总数不得减少
                unf=any(a.get('kind')=='speaker_unfreeze' and a['file'] in (f,'*') for a in FALLOW)
                if unf:
                    if len(mw[k])<len(mb[k]): bad.append((f,k,'speaker label removed'))
                    else:
                        spk_added[f]=len(mw[k])-len(mb[k])
                        gone=collections.Counter(mb[k])-collections.Counter(mw[k])
                        if gone: f_allowed.append((f,'speaker_unfreeze',sorted(gone.elements())))
                elif collections.Counter(mb[k])-collections.Counter(mw[k]): bad.append((f,k,'baseline label removed or altered'))
                else: spk_added[f]=len(mw[k])-len(mb[k])
            else: bad.append((f,k,str(mb[k])[:80] if not isinstance(mb[k],list) else f'len {len(mb[k])}->{len(mw[k])}'))
print(json.dumps({'base':base,'files':len(files),'changed':changed,'totals':tot,'violations':bad,'latin_allowed':allowed,'frozen_allowed':f_allowed,'speaker_labels_added':spk_added,'r027_r039_report_only':r027},ensure_ascii=False,indent=1))
sys.exit(1 if bad else 0)
