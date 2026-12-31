import glob,collections
for d in ['abhi','bud','pn']:
    files=sorted(glob.glob(f'out/{d}/*.tsv'))
    rows=collections.OrderedDict(); order=[]
    data={f:[l.rstrip('\n').split('\t') for l in open(f,encoding='utf-8')] for f in files}
    allr=collections.defaultdict(list)
    for f in files:
        for p in data[f]: allr[p[0]].append(p)
    fix={}
    for w,R in allr.items():
        nt=[r for r in R if r[2]=='非术语']; tm=[r for r in R if r[2]!='非术语']
        # dedupe identical-tag term rows
        seen={};T=[]
        for r in tm:
            k=r[2]
            if k in seen:
                a=seen[k]; better=r if (not r[4].startswith('见') and len(r[4])>len(a[4])) else a
                T[T.index(a)]=better; seen[k]=better
            else: seen[k]=r; T.append(r)
        N=nt[:1]
        if not T: c='0'
        elif len(T)==1: c='3' if N else '1'
        else: c='4' if N else '2'
        if c=='1': T[0][2]=''
        new=[[r[0],c]+r[2:] for r in T+N]
        if new!=R: fix[w]=new
    for f in files:
        out=[];done=set();ch=False
        for p in data[f]:
            if p[0] in fix:
                ch=True
                if p[0] not in done: out+=fix[p[0]]; done.add(p[0])
                continue
            out.append(p)
        if ch: open(f,'w',encoding='utf-8').write(''.join('\t'.join(x)+'\n' for x in out))
    print(d,'normalized',len(fix))
