import json,re,sys,glob
def norm(t):
    t=re.sub(r'<[^>]+>','',t)
    t=re.sub(r'[MVPT]\d+\.\d+','',t)
    t=re.sub(r'\[[^\]]*\]','',t)
    t=re.sub(r'\s*\([^()]*\)','',t)
    t=t.replace('‘‘','“').replace('’’','”')
    t=re.sub(r'\s+',' ',t)
    t=re.sub(r'\s*…\s*','…',t)
    t=re.sub(r' ([,.;:?!”’)])',r'\1',t)
    t=re.sub(r'([“‘(]) ',r'\1',t)
    t=re.sub(r'([”’]) (?=t[iy])',r'\1',t)
    return t
P={}
for f in glob.glob('tools/enc4/work/hetupaccaya/get*.json'):
    for r in json.load(open(f)):
        k=f"{r['book']}-{r['paragraph']}"; P[k]=P.get(k,'')+' '+r['content']
P={k:norm(v) for k,v in P.items()}
s=open(sys.argv[1]).read().split('---',2)[2]
bad=0
for m in re.finditer(r'\*([^*]+)\*',s):
    q=m.group(1); ids=re.findall(r'\{\{para\|id=([\d-]+)',s[m.end():])[:1]
    # cite after quote (first para id following)
    ok=[i for i in ids if q in P.get(i,'')]
    if not ok:
        bad+=1; print('MISS',ids,q[:90]); 
print('bad',bad)
