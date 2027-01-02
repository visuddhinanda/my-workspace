import json,re,glob,sys,unicodedata
C={}
for f in glob.glob('g*.json'):
    for r in json.load(open(f)):
        k=f"{r['book']}-{r['paragraph']}"
        C[k]=C.get(k,'')+' '+re.sub('<[^>]+>','',r['content'])
def norm(s):
    s=unicodedata.normalize('NFC',s)
    s=re.sub(r'[A-Z]\d+\.\d+','',s)
    s=re.sub(r'\([^)]*\)','',s); s=re.sub(r'\[[^\]]*\]','',s)
    s=s.lower(); s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+',' ',s)
    return ' '+' '.join(s.split())+' '
bad=0
for f in sys.argv[1:]:
    txt=open(f).read().split('---',2)[2]
    for para in txt.split('\n'):
        ids=re.findall(r'id=(\d+-\d+)',para)
        if not ids: continue
        # split into sentences by citation groups: quotes before each citation group
        segs=re.split(r'(\(\{\{para[^)]*\}\}\))',para)
        pend=[]
        for s in segs:
            if s.startswith('({{para'):
                cid=re.findall(r'id=(\d+-\d+)',s); src=''.join(norm(C.get(i,'')) for i in cid)
                for q in pend:
                    for part in q.split('…'):
                        p=norm(part)
                        if p.strip() and p not in src:
                            print('MISS',cid,part[:80]); bad+=1
                for i in cid:
                    if i not in C: print('NOSRC',i)
                pend=[]
            else:
                pend+=re.findall(r'\*([^*]+)\*',s)
        if pend: print('UNCITED',pend)
print('bad',bad)
