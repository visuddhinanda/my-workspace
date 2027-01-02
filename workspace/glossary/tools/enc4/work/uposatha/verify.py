import json,re,sys,glob,unicodedata
src={}
for f in glob.glob('get*.json'):
    for r in json.load(open(f)):
        k=f"{r['book']}-{r['paragraph']}"
        src.setdefault(k,{})[r['id']]=re.sub('<[^>]+>','',r.get('content',''))
def norm(s):
    s=unicodedata.normalize('NFC',s)
    s=re.sub(r'\([^()]*\)','',s); s=re.sub(r'\[[^\[\]]*\]','',s)
    s=re.sub(r'[A-Z]\d+\.\d+','',s)
    s=s.lower(); s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]','',s)
    return s
S={k:norm(' '.join(v.values())) for k,v in src.items()}
bad=0
for f in sys.argv[1:]:
    t=open(f).read()
    for para in t.split('\n'):
        quotes=re.findall(r'“\*(.+?)\*”',para)
        ids=re.findall(r'id=(\d+-\d+)',para)
        for q in quotes:
            segs=[x for x in re.split(r'…|\.\.\.',q) if norm(x)]
            ok=all(any(norm(sg) in S.get(i,'') for i in ids) for sg in segs)
            if not ok:
                bad+=1; print('FAIL',f,ids,q[:90])
print('bad',bad)
