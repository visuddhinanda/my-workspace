import json,re,sys,glob
src={}
for f in glob.glob('get*.json'):
    d=json.load(open(f)); rows=d if isinstance(d,list) else d.get('rows',d.get('data',d))
    for r in rows:
        k=f"{r['book']}-{r['paragraph']}"; src[k]=src.get(k,'')+' '+re.sub('<[^>]+>','',r['content'])
def norm(s):
    s=re.sub(r'[A-Z]\d+\.\d+','',s); s=re.sub(r'\[[^\]]*\]','',s); s=re.sub(r'\([^)]*\)','',s)
    s=s.lower(); s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+',' ',s); return ' '.join(s.split())
for fn in sys.argv[1:]:
    t=open(fn).read()
    # split into paragraphs; quotes with following cites
    for para in t.split('\n'):
        cites=re.findall(r'id=(\d+-\d+)',para)
        for q in re.findall(r'\*([^*]+)\*',para):
            segs=[norm(x) for x in re.split(r'…pe…|…|\.\.\.',q) if norm(x)]
            ok=all(any(s in norm(src.get(c,'')) for c in cites) for s in segs)
            if not ok: print('FAIL',fn,cites,q[:80])
print('done')
