import sys,importlib,glob,subprocess
D='/workspace/reader-work/m-review-reader-B02'; sys.path.insert(0,D)
R='/workspace/true-dhamma'; BASE='224e24a'
texts={}
def get(f):
    if f not in texts: texts[f]=subprocess.run(['git','-C',R,'show',f'{BASE}:_buddhadhamma/{f}'],capture_output=True,text=True).stdout
    return texts[f]
files=sorted([p for p in glob.glob(D+'/p1_*.py') if not p.endswith('p1_99.py')],key=lambda p:int(p.split('_')[-1][:-3]))
for n in files:
    m=importlib.import_module(n.split('/')[-1][:-3])
    for e in m.P:
        f,old,new=e[0],e[2],e[3]; t=get(f); texts[f]=t.replace(old,new)
out=[]
for f in ['five-aggregates.md','six-sense-spheres.md']:
    for i,l in enumerate(get(f).split('\n'),1):
        if '”、“' in l:
            print(f,i,l[:160].replace('\n',''))
            out.append((f,l))
import json; json.dump(out,open(D+'/qlines.json','w'),ensure_ascii=False)
