import json,re,glob,sys
T={}
for f in glob.glob('g*.json'):
    for r in json.load(open(f)):
        k=f"{r['book']}-{r['paragraph']}"; T.setdefault(k,[]).append(r['content'])
def N(t):
    t=re.sub('<[^>]+>','',t)
    t=re.sub(r'[MVPT]\d+\.\d+','',t)
    t=re.sub(r'\[[^\]]*\]','',t)
    t=t.replace('‘‘','“').replace('’’','”').replace('“','').replace('”','').replace('‘','').replace('’','').replace("'",'')
    t=re.sub(r'\s+([,.;?!:–])',r'\1',t); t=re.sub(r'\s+',' ',t)
    return re.sub(r'\s+','',t).lower()
TT={k:N(' '.join(v)) for k,v in T.items()}
s=open(sys.argv[1]).read()
bad=0
for para in s.split('\n\n'):
    ids=re.findall(r'\{\{para\|id=(\d+-\d+)',para)
    for q in re.findall(r'\*([^*]+)\*',para):
        nq=N(q)
        hit=[i for i in ids if i in TT and nq in TT[i]] or ([1] if nq in ''.join(TT.get(i,'') for i in dict.fromkeys(ids)) else [])
        miss=[i for i in ids if i not in TT]
        if not hit: bad+=1; print('MISS',ids,miss,'|',q[:90])
print('quotes bad',bad)
allids=set(re.findall(r'\{\{para\|id=(\d+-\d+)',s)); print('unfetched', allids-set(TT))
