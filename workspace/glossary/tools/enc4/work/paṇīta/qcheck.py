import json,re,sys,unicodedata
def norm(t):
    t=re.sub('<[^>]+>','',t); t=re.sub(r'[MVPT]\d+\.\d+','',t); t=re.sub(r'\([^)]*\)','',t); t=re.sub(r'\[[^\]]*\]','',t)
    t=t.lower(); t=re.sub(r"[^a-zāīūṅñṭḍṇḷṃ]+",' ',t); return ' '.join(t.split())
src={}
for f in ['get.json','get2.json']:
    for r in json.load(open(f)): src.setdefault(f"{r['book']}-{r['paragraph']}",[]).append(r['content'])
src={k:norm(' '.join(v)) for k,v in src.items()}
s=open(sys.argv[1]).read()
bad=0
for para in s.split('\n'):
    ids=re.findall(r'para\|id=([\d-]+)',para)
    for q in re.findall(r'\*([^*]+)\*',para):
        for seg in re.split(r'…|\.\.\.',q):
            n=norm(seg)
            if not n: continue
            if not any(n in src.get(i,'') for i in ids): bad+=1; print('MISS',ids,seg[:80])
print('bad',bad)
