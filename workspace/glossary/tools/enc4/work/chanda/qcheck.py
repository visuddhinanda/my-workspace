import json,re,sys,glob
def norm(t):
    t=re.sub(r'<[^>]+>','',t)
    t=re.sub(r'[MVPT]\d\.\d+','',t)
    t=re.sub(r'\[[^\]]*\]','',t)
    t=re.sub(r'\([^()]*\d[^()]*\)','',t)
    t=t.replace('‘‘','"').replace('’’','"').replace('“','"').replace('”','"')
    t=re.sub(r'\s+',' ',t)
    t=re.sub(r' ([,.;?!"’])',r'\1',t); t=re.sub(r'(["‘]) ',r'\1',t)
    t=re.sub(r'\s+',' ',t)
    return t.replace('" ','"').strip()
src={}
for f in glob.glob('enc4/work/chanda/g*.json'):
    for r in json.load(open(f)):
        k='%s-%s'%(r['book'],r['paragraph']); src[k]=src.get(k,'')+' '+r.get('content','')
src={k:norm(v).replace(' ','') for k,v in src.items()}
bad=0
for p in sys.argv[1:]:
    s=open(p).read()
    for m in re.finditer(r'\*([^*\n]+)\*',s):
        q=norm(m.group(1)).replace(' ','')
        # find citation after
        after=s[m.end():m.end()+3000]; c=re.search(r'para\|id=(\d+-\d+)',after)
        ok=(c is not None and q.rstrip(".") in src.get(c.group(1),""))
        if not ok: bad+=1; print('MISSING',p,c.group(1) if c else None,m.group(1)[:100])
print('bad',bad)
