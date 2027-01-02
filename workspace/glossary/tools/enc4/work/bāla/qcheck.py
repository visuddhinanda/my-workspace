import json,re,sys
T=json.load(open(sys.argv[1]))
def norm(s):
    s=re.sub(r'(?<=\w)[MVPT]\d+\.\d+','',s)
    s=re.sub(r'\[[^\]]*\]','',s)
    s=s.replace('‘‘','“').replace('’’','”')
    s=re.sub(r'\s+([,.;:?!’”–])',r'\1',s)
    s=re.sub(r'([‘“])\s+',r'\1',s)
    s=re.sub(r'\s+',' ',s)
    s=re.sub(r'([’”]) (ti|nti|tveva)\b',r'\1\2',s)
    return s.strip().lower()
NT={k:norm(v) for k,v in T.items()}
md=open(sys.argv[2]).read()
bad=0
# each paragraph: quotes *...* and citations in it
for para in re.split(r'\n\s*\n',md):
    ids=re.findall(r'id=(\d+-\d+)',para)
    for q in re.findall(r'\*([^*]+)\*',para):
        nq=norm(q)
        parts=[p.strip(' ,.;') for p in re.split(r'…pe…|…',nq) if p.strip(' ,.;')]
        ok=any(all(p in NT.get(i,'') for p in parts) for i in ids)
        if not ok: bad+=1; print('NOT FOUND:',q[:100],ids)
print('quotes bad',bad)
