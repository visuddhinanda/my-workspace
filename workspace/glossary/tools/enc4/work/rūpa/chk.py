import json,re,sys,glob,unicodedata
txt={}
for f in glob.glob('g*.json'):
    for r in json.load(open(f)):
        k=f"{r['book']}-{r['paragraph']}"; txt[k]=txt.get(k,'')+' '+re.sub(r'<[^>]+>','',r.get('content',''))
def norm(s):
    s=unicodedata.normalize('NFC',s)
    s=re.sub(r'\[[^\]]*\]','',s)          # variant notes
    s=re.sub(r'\([^)]*\)','',s)
    s=re.sub(r'[A-Z]\d+\.\d+','',s)       # page markers
    s=s.lower()
    s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]','',s)
    return s
bad=0
for f in sys.argv[1:]:
    s=open(f).read()
    s=s.split('---',2)[2]
    for m in re.finditer(r'“\*(.+?)\*”',s):
        q=m.group(1); rest=s[m.end():]
        ids=[]
        for mm in re.finditer(r'\{\{para\|id=([\d-]+)',rest):
            ids.append(mm.group(1))
            # consume consecutive templates
            nxt=rest[mm.end():]
            if not re.match(r'\|style=reference\}\}\{\{para',nxt): break
        ok=False
        for i in ids:
            if i not in txt: print('NOTXT',i); continue
            T=norm(txt[i])
            if all(norm(p) in T for p in re.split(r'…|\.\.\.',q) if norm(p)): ok=True
        if not ok: bad+=1; print('FAIL',f,ids,q[:90])
print('bad',bad)
