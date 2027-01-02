import json,re,sys,glob
src={}
for fn in glob.glob('tools/enc4/work/āsava/get*.json'):
    d=json.load(open(fn)); rows=d if isinstance(d,list) else d.get('rows',d.get('data',d))
    for r in rows:
        k=f"{r['book']}-{r['paragraph']}"
        src[k]=src.get(k,'')+' '+re.sub('<[^>]+>','',r['content'])
def norm(t):
    t=re.sub(r'\[[^\]]*\]','',t)
    t=re.sub(r'(?<=[a-zāīūṃṅñṭḍṇḷ])[VMPT]\d+\.\d+','',t)
    t=re.sub(r'\(\s*[a-zāīūṃṅñṭḍṇḷ\. ]+[\d\.]+\)','',t)
    return re.sub(r"[\s‘’'\"“”]",'',t)
md=open(sys.argv[1]).read()
bad=0
for m in re.finditer(r'\*([^*]+)\*(.*?)(?=\*|$)',md,re.S):
    q=m.group(1); rest=md[m.end(1):]
    ids=re.findall(r'para\|id=([\d-]+)',rest)[:6]
    ok=[i for i in ids if norm(q) in norm(src.get(i,''))]
    if not ok: bad+=1; print('FAIL',q[:80],ids[:3])
print('bad',bad)
