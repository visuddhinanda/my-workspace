import json,re,sys,unicodedata
txt={}
for f in ['get1.json','get2.json']:
    d=json.load(open('enc4/work/gāthā/'+f))
    rows=d if isinstance(d,list) else d.get('rows',d.get('data',[]))
    for r in rows:
        k=f"{r['book']}-{r['paragraph']}"
        txt[k]=txt.get(k,'')+' '+re.sub(r'<[^>]+>','',r.get('content',''))
def norm(s):
    s=re.sub(r'[MVPT]\d+\.\d+','',s); s=re.sub(r'\([^)]*\)','',s)
    s=unicodedata.normalize('NFC',s.lower()); s=re.sub(r'[^\w]+',' ',s); return ' '.join(s.split())
md=open('../encyclopedia/gāthā.md').read()
body=md.split('---',2)[2]
for para in re.split(r'\n',body):
    ids=re.findall(r'id=(\d+-\d+)',para)
    for q in re.findall(r'“\*(.+?)\*”',para):
        segs=[s for s in re.split(r'…pe…|…',q) if s.strip()]
        ok=all(any(norm(s) in norm(txt.get(i,'')) for i in ids) for s in segs)
        print('OK ' if ok else 'BAD',ids,q[:60])
