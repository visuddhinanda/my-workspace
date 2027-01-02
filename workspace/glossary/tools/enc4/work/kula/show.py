import json,re,sys
d=json.load(open(sys.argv[1]))
rows=d if isinstance(d,list) else d.get('rows',d.get('data',d))
out={}
for r in rows:
    k=f"{r['book']}-{r['paragraph']}"
    t=re.sub('<[^>]+>','',r.get('content',''))
    out.setdefault(k,[]).append(t)
for k,v in out.items():
    print('##',k,' '.join(v)[:int(sys.argv[2]) if len(sys.argv)>2 else 1500]);print()
