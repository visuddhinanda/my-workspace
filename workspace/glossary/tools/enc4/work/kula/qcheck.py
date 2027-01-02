import json,re,glob,sys
src={}
for f in glob.glob('g*.json'):
    d=json.load(open(f)); rows=d if isinstance(d,list) else d.get('rows',d)
    for r in rows:
        k=f"{r['book']}-{r['paragraph']}"
        src[k]=src.get(k,'')+' '+re.sub('<[^>]+>','',r.get('content',''))
def norm(t):
    t=re.sub(r'[A-Z]\d\.\d+','',t)
    t=re.sub(r'\[[^\]]*\]','',t); t=re.sub(r'\([^)]*\)','',t)
    t=re.sub(r"[‘’“”'\"–\-…]",'',t)
    return re.sub(r'\s+','',t).lower()
md=open(sys.argv[1]).read()
body=md
# split paragraphs; for each quote find cites after it
cites_all=set(re.findall(r'id=(\d+-\d+)',md))
print('missing src:',[c for c in cites_all if c not in src])
for m in re.finditer(r'\*([^*]+)\*',md):
    q=m.group(1); after=md[m.end():m.end()+3000]
    ids=re.findall(r'id=(\d+-\d+)',after)[:6]
    ok=any(norm(q) in norm(src.get(i,'')) for i in ids)
    if not ok: print('FAIL',q[:80],ids[:3])
print('done')
