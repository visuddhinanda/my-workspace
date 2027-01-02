import json,re,sys,unicodedata
txt={}
for f in ['g1','g2','g3','g4','g5']:
    d=json.load(open(f'enc4/work/bhikkhunī/{f}.json'))
    rows=d if isinstance(d,list) else d.get('rows',d)
    for r in rows:
        k=f"{r['book']}-{r['paragraph']}"
        txt[k]=txt.get(k,'')+' '+re.sub('<[^>]+>','',r['content'])
def norm(s):
    s=re.sub(r'\[[^\]]*\]',' ',s)
    s=re.sub(r'\([^)]*\)',' ',s)
    s=re.sub(r'[A-Z]\d+\.\d+',' ',s)
    s=s.lower()
    s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+',' ',s)
    return ' '.join(s.split())
md=open(sys.argv[1]).read().split('---',2)[2]
bad=0
for para in md.split('\n'):
    cites=re.findall(r'id=(\d+-\d+)',para)
    for q in re.findall(r'\*([^*]+)\*',para):
        segs=[s for s in re.split(r'…|\.\.\.',q) if s.strip()]
        ok=all(any(norm(s) in norm(txt.get(c,'')) for c in cites) for s in segs)
        if not ok: bad+=1; print('FAIL',cites,q[:80])
print('bad',bad)
