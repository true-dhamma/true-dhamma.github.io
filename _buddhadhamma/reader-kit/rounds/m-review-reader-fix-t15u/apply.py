import sys,json,glob,importlib,subprocess,os,collections
D='/workspace/reader-work/m-review-reader-fix-t15u'; sys.path.insert(0,D)
R='/workspace/true-dhamma'; BASE='781f59a'
texts={}
def get(f):
    if f not in texts:
        texts[f]=subprocess.run(['git','-C',R,'show',f'{BASE}:_buddhadhamma/{f}'],capture_output=True,text=True).stdout
        if not texts[f] and os.path.exists(f'{R}/_buddhadhamma/{f}'):
            # file might be same
            texts[f]=open(f'{R}/_buddhadhamma/{f}').read()
    return texts[f]
log=[];bad=0
files=sorted(glob.glob(D+'/p_*.py'),key=lambda p: p.split('/')[-1])
for n in files:
    mod=os.path.basename(n)[:-3]
    if mod in sys.modules: del sys.modules[mod]
    m=importlib.import_module(mod)
    for e in m.P:
        f,cat,old,new,why=e[:5]; cnt=e[5] if len(e)>5 else 1
        t=get(f); k=t.count(old)
        if k!=cnt:
            print('BAD',mod,f,cat,k,'expected',cnt,old[:60].replace('\n','/'))
            bad+=1; continue
        line=t[:t.index(old)].count('\n')+1
        if old.count('\n')!=new.count('\n'):
            print('NL',mod,old[:40]); bad+=1; continue
        texts[f]=t.replace(old,new)
        log.append({'id':f'T15-{len(log)+1:04d}','pass':'t15u','file':f,'cat':cat,'line':line,'old':old,'new':new,'why':why,'count':cnt})
if bad: sys.exit(1)
if '--write' in sys.argv:
    for f,t in texts.items():
        open(f'{R}/_buddhadhamma/{f}','w').write(t)
json.dump(log,open(D+'/applied.json','w'),ensure_ascii=False,indent=1)
print(len(log),'ok',dict(collections.Counter((e['cat'],e['file']) for e in log)))
print('cats',dict(collections.Counter(e['cat'] for e in log)))
