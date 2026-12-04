import re,glob,os,collections,json
book='/workspace/true-dhamma/_buddhadhamma'; pkg='/workspace/bd-package'
leaders=['另参见','另参照','参见','参阅','参照','对照','比较','参考']
en_terms=[('vide',r'\bvide\b'),('see also',r'\b[Ss]ee also\b'),('cf.',r'\b[Cc]f\.'),('compare',r'\b[Cc]ompare\b'),('see',r'\b[Ss]ee\b'),('e.g.',r'\be\.g\.'),('refer',r'\b[Rr]efer')]
pairs=collections.Counter(); examples=collections.defaultdict(list)
for en in sorted(glob.glob(pkg+'/al_*.txt')):
    ch=os.path.basename(en)[3:-4]; md=f'{book}/{ch}.md'
    if not os.path.exists(md): continue
    enfn={}
    for line in open(en,encoding='utf-8'):
        m=re.match(r'E\d+<FN(\d+)>\s*(.*)',line)
        if m: enfn[int(m.group(1))]=m.group(2)
    for line in open(md,encoding='utf-8'):
        m=re.match(r'\\\[(\d+)\\\]\s*(.*)',line)
        if not m: continue
        n=int(m.group(1)); cn=m.group(2); e=enfn.get(n,'')
        # strip link targets
        cn2=re.sub(r'\]\([^)]*\)(\{[^}]*\})?',']',cn)
        found=[]
        s=cn2
        for L in leaders:
            for mm in re.finditer(L,s):
                found.append((mm.start(),L))
            s=s.replace(L,'\0'*len(L))
        ets=[t for t,p in en_terms if re.search(p,e)]
        for pos,L in found:
            key=(L,'+'.join(ets) or '-')
            pairs[key]+=1
            if len(examples[key])<4: examples[key].append(f'{ch} fn{n}: CN={cn2[:110]} || EN={e[:110]}')
for k,v in sorted(pairs.items(),key=lambda x:(x[0][0],-x[1])):
    print(v,k)
json.dump({' | '.join(k):v for k,v in examples.items()},open('/workspace/reader-work/S1/leader_examples.json','w'),ensure_ascii=False,indent=1)
