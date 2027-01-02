import json,re,glob,sys,unicodedata
W='enc4/work/nāga/'
paras={}
for f in glob.glob(W+'get*.json'):
    for r in json.load(open(f)):
        k=f"{r['book']}-{r['paragraph']}"
        paras.setdefault(k,[]).append(re.sub('<[^>]+>','',r['content']))
def norm(s):
    s=re.sub(r'[A-Z]\d\.\d+','',s)
    s=re.sub(r'\[[^\]]*\]','',s)
    s=re.sub(r'\([^)]*\)','',s)
    s=s.lower()
    s=re.sub(r"[^a-zāīūṅñṭḍṇḷṃ]+",' ',s)
    return ' '.join(s.split())
P={k:norm(' '.join(v)) for k,v in paras.items()}
bad=0
for f in sys.argv[1:]:
    s=open(f).read()
    for m in re.finditer(r'\*([^*]+)\*',s):
        q=m.group(1)
        if not re.search('[āīūṃṅñṭḍṇḷa-z]',q) or re.search('[\u4e00-\u9fff]',q): continue
        rest=s[m.end():]
        ids=re.findall(r'\{\{para\|id=(\d+-\d+)',rest)[:3]
        segs=[norm(x) for x in re.split(r'…|\.\.\.',q) if norm(x)]
        ok=any(all(sg in P.get(i,'') for sg in segs) for i in ids[:2])
        if not ok:
            bad+=1; print('FAIL',f,ids[:2],q[:90], [i for i in ids if i not in P])
print('bad',bad)
