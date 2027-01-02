import json,re,sys,unicodedata
d=json.load(open(sys.argv[1]));rows=d if isinstance(d,list) else d.get('rows',d)
T={}
for r in rows:
    k=f"{r['book']}-{r['paragraph']}"; T[k]=T.get(k,'')+' '+re.sub('<[^>]+>','',r['content'])
def norm(s):
    s=re.sub(r'[A-Z]\d+\.\d+','',s); s=re.sub(r'\[[^\]]*\]','',s); s=re.sub(r'\([^)]*\)','',s)
    s=s.lower(); s=re.sub(r"[^a-zāīūṅñṭḍṇḷṃ]+",' ',s); return ' '.join(s.split())
bad=0
for f in sys.argv[2:]:
    txt=open(f).read()
    for para in txt.split('\n'):
        cites=re.findall(r'id=(\d+-\d+)',para)
        for q in re.findall(r'“\*(.+?)\*”',para):
            segs=[norm(x) for x in re.split(r'…|\.\.\.|…pe…',q) if norm(x)]
            ok=any(all(sg in norm(T.get(c,'')) for sg in segs) for c in cites)
            if not ok: bad+=1; print('BAD',f,cites,q[:90])
print('bad',bad)
