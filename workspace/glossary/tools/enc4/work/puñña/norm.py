import json,re,sys
def norm(rows):
    out={}
    for r in rows:
        t=re.sub('<[^>]+>','',r['content'])
        k=f"{r['book']}-{r['paragraph']}"
        out.setdefault(k,[]).append(t)
    res={}
    for k,v in out.items():
        t=' '.join(v)
        t=re.sub(r'(?<=[^\s\d])[MPTV]\d+\.\d+','',t)
        t=re.sub(r'\s+',' ',t)
        t=re.sub(r' ([,.;:!?])',r'\1',t)
        t=t.replace('‘‘ ','‘‘').replace(' ’’','’’').replace('( ','(')
        t=re.sub(r'’’ (ti|nti|tiādīsu|tiādi|ti\.)',r'’’\1',t)
        t=re.sub(r'n ti\b','nti',t)
        res[k]=t.strip()
    return res
allt={}
for f in sys.argv[1:]:
    d=json.load(open(f)); rows=d if isinstance(d,list) else d.get('rows',d.get('data',[]))
    allt.update(norm(rows))
json.dump(allt,open('clean.json','w'),ensure_ascii=False,indent=0)
