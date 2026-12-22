import sys,json,glob,importlib,subprocess,os,collections
D='/workspace/reader-work/m-review-reader-B08'; sys.path.insert(0,D)
R='/workspace/true-dhamma'; BASE='d8f0d00'
texts={}
def get(f):
    if f not in texts:
        texts[f]=subprocess.run(['git','-C',R,'show',f'{BASE}:_buddhadhamma/{f}'],capture_output=True,text=True).stdout
    return texts[f]
log=[];bad=0
files=sorted(glob.glob(D+'/p_*.py'),key=lambda p: p.split('/')[-1])
for n in files:
    mod=os.path.basename(n)[:-3]
    if mod in sys.modules: del sys.modules[mod]
    m=importlib.import_module(mod)
    for e in m.P:
        f,cat,old,new,why=e[:5]; cnt=e[5] if len(e)>5 else 1
        t=get(f)
        k=t.count(old)
        if k!=cnt:
            print('BAD',mod,f,cat,k,'expected',cnt)
            print(' OLD:',old[:200].replace('\n','/'))
            bad+=1; continue
        line=t[:t.index(old)].count('\n')+1
        if f=='awakened-beings.md' and line<1146:
            print('OUT OF RANGE',mod,line,old[:80]); bad+=1; continue
        if old.count('\n')!=new.count('\n'):
            print('NL',mod,f,old[:40]); bad+=1; continue
        texts[f]=t.replace(old,new,cnt)
        log.append({'id':f'B08-{len(log)+1:04d}','pass':'B08-p1','file':f,'cat':cat,'line':line,'old':old,'new':new,'why':why,'count':cnt})
if bad: sys.exit(1)
if '--write' in sys.argv:
    for f,t in texts.items():
        open(f'{R}/_buddhadhamma/{f}','w').write(t)
json.dump(log,open(D+'/applied.json','w'),ensure_ascii=False,indent=1)
print(len(log),'ok',dict(collections.Counter(e['cat'] for e in log)))
print('lines', [e['line'] for e in log])
print('unique lines', len({e['line'] for e in log}))
