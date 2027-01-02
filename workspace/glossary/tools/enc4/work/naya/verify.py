import json,re,sys,unicodedata
def N(s):
    s=unicodedata.normalize('NFC',s)
    s=re.sub(r'<[^>]+>','',s)
    s=re.sub(r'[A-Z]\d+\.\d+','',s)
    s=re.sub(r'\([^)]*\)','',s)
    s=s.lower()
    s=re.sub(r'[^\w]+',' ',s); s=re.sub(r'[\d_]+',' ',s)
    return ' '.join(s.split())
txt={}
for f in ['get1.json','get2.json']:
    for r in json.load(open(f)):
        k=f"{r['book']}-{r['paragraph']}"; txt[k]=txt.get(k,'')+' '+r.get('content','')
txt={k:N(v) for k,v in txt.items()}
md=open(sys.argv[1]).read().split('\n---\n',1)[1]
bad=0
for para in md.split('\n'):
    for m in re.finditer(r'\*([^*]+)\*',para):
        q=m.group(1); rest=para[m.end():]
        c=re.search(r'\{\{para\|id=([\d-]+)',rest)
        if not c: print('NOCITE',q[:50]); bad+=1; continue
        k=c.group(1)
        for seg in re.split(r'…',q):
            s=N(seg)
            if s and s not in txt.get(k,''):
                print('MISS',k,'|',seg[:90]); bad+=1
print('bad',bad)
