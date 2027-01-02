import json,re
W='tools/enc4/work/pavatti/'
paras={}
for f in ['get.json','get2.json']:
    for r in json.load(open(W+f)):
        k=f"{r['book']}-{r['paragraph']}"
        paras[k]=paras.get(k,'')+' '+re.sub(r'<[^>]+>','',r['content'])
def N(s):
    s=re.sub(r'[MVPT]\d+\.\d+','',s)
    s=re.sub(r'\([^)]*\d[^)]*\)','',s)
    s=s.lower()
    s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+',' ',s)
    return ' '.join(s.split())
txt=open('encyclopedia/pavatti@转起.md').read()
body=txt.split('\n---\n',1)[1]
bad=0
for para in body.split('\n\n'):
    for m in re.finditer(r'\*([^*]+)\*',para):
        q=m.group(1)
        cites=re.findall(r'id=(\d+-\d+)',para[m.end():])[:3]
        segs=[N(x) for x in re.split(r'…|\.\.\.',q) if N(x)]
        ok=any(all(s in N(paras.get(c,'')) for s in segs) for c in cites)
        if not ok: bad+=1; print('BAD', cites[:1], q[:80])
print('bad',bad)
