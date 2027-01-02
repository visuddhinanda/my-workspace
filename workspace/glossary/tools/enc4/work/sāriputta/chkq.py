import json,re,sys,glob
def norm(s):
    s=re.sub(r'<[^>]+>','',s)
    s=re.sub(r'[MVPT]\d+\.\d+','',s)
    s=s.replace('‘‘','“').replace('’’','”').replace('‘','\'').replace('’','\'').replace('“','"').replace('”','"').replace('\'','')
    s=s.replace('"','')
    s=re.sub(r'\s+([,.;:?!–])',r'\1',s)
    s=re.sub(r'\s+',' ',s)
    return s.strip().lower()
texts={}
for f in glob.glob(sys.argv[1]+'/g_*.json'):
    for r in json.load(open(f)):
        k=f"{r['book']}-{r['paragraph']}"
        texts[k]=texts.get(k,'')+' '+r['content']
full={k:norm(v) for k,v in texts.items()}
allt=' '.join(full.values())
bad=0
for md in sys.argv[2:]:
    t=open(md).read()
    for q in re.findall(r'\*([^*\n]+)\*',t):
        parts=[p.strip() for p in re.split(r'…',q) if p.strip()]
        for p in parts:
            if norm(p) not in allt:
                bad+=1; print('MISSING',md.split('/')[-1],':',p[:100])
print('bad',bad)
