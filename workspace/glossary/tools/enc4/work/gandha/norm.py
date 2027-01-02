import json,re,glob
def clean(t):
    t=re.sub('<[^>]+>','',t)
    t=re.sub(r'[MVPT]\d+\.\d+','',t)
    t=re.sub(r'\[[^\]]*\]','',t)
    return t
out={}
for f in sorted(glob.glob('get*.json')):
    for r in json.load(open(f)):
        k=f"{r['book']}-{r['paragraph']}"
        out.setdefault(k,[]).append(clean(r['content']))
out={k:' '.join(v) for k,v in out.items()}
json.dump(out,open('texts.json','w'),ensure_ascii=False,indent=0)
