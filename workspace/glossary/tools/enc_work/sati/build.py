import json,re,glob
P={}
for f in sorted(glob.glob('g*.json')):
    d=json.load(open(f))
    for r in sorted(d,key=lambda r:(r['book'],r['paragraph'],r['word_start'])):
        t=re.sub(r'<[^>]+>','',r['content'])
        k=f"{r['book']}-{r['paragraph']}"
        P.setdefault(k,[])
        if t not in P[k]: P[k].append(t)
P={k:' '.join(v) for k,v in P.items()}
json.dump(P,open('paras.json','w'),ensure_ascii=False,indent=0)
