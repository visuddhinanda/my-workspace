import json,re,sys,glob
txt={}
for f in glob.glob('g*.json'):
    d=json.load(open(f)); rows=d if isinstance(d,list) else d.get('rows',d.get('data',d))
    for r in rows:
        k=f"{r['book']}-{r.get('paragraph')}"
        txt[k]=txt.get(k,'')+' '+re.sub('<[^>]+>','',r['content'])
def norm(s):
    s=re.sub(r'[A-Z]\d+\.\d+','',s); s=re.sub(r'\([^)]*\)','',s); s=re.sub(r'\[[^\]]*\]','',s)
    return re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]','',s.lower())
bad=0
for fn in sys.argv[1:]:
    md=open(fn).read()
    for m in re.finditer(r'\*([^*]+)\*(.*?)(\{\{para\|id=(\d+-\d+))',md,re.S):
        q,coord=m.group(1),m.group(4)
        # ensure no other para between
        if '{{para' in m.group(2): coord=re.search(r'\{\{para\|id=(\d+-\d+)',m.group(2)).group(1)
        src=norm(txt.get(coord,''))
        if not src: print('NOSRC',coord,q[:50]); bad+=1; continue
        for seg in re.split(r'…',q):
            s=norm(seg)
            if s and s not in src: print('MISS',coord,seg[:80]); bad+=1
print('bad',bad)
