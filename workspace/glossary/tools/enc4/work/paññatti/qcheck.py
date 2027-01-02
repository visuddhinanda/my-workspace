import json,re,sys,unicodedata
txt={}
for f in ['g1.json','g2.json','g3.json']:
    d=json.load(open(f)); rows=d if isinstance(d,list) else d.get('rows',d.get('data',d))
    for r in rows:
        k=f"{r['book']}-{r['paragraph']}"; txt[k]=txt.get(k,'')+' '+re.sub('<[^>]+>','',r.get('content',''))
def norm(s):
    s=re.sub(r'[A-Z]\d+\.\d+','',s); s=re.sub(r'\([^)]*\)','',s)
    s=s.lower(); s=re.sub(r'[^\w]+',' ',s); s=re.sub(r'\d+',' ',s); return ' '.join(s.split())
bad=0
for p in sys.argv[1:]:
    body=open(p).read()
    # split into paragraphs; each quote checked against cites in same paragraph/list block
    blocks=re.split(r'\n\s*\n',body)
    for b in blocks:
        ids=re.findall(r'id=(\d+-\d+)',b)
        for q in re.findall(r'\*([^*]+)\*',b):
            src=' '.join(txt.get(i,'') for i in ids)
            ok=all(norm(seg) in norm(src) for seg in re.split(r'…|\.\.\.',q) if norm(seg))
            if not ok: bad+=1; print('BAD',p,ids,q[:90])
print('bad',bad)
