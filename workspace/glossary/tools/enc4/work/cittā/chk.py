import json,re,sys,glob
T={}
for f in glob.glob('g*.json'):
    for r in json.load(open(f)):
        k=f"{r['book']}-{r['paragraph']}"
        T[k]=T.get(k,'')+' '+re.sub('<[^>]+>','',r.get('content',''))
def N(s):
    s=re.sub(r'(?<=\w)[MVPT]\d+\.\d+','',s)
    s=s.replace('‘‘','').replace('’’','').replace('‘','').replace('’','')
    s=re.sub(r'\s+([,;.?!])',r'\1',s); s=re.sub(r'\s+',' ',s)
    return s
T={k:N(v) for k,v in T.items()}
for p in sys.argv[1:]:
    s=open(p).read()
    for m in re.finditer(r'\*([^*]+)\*(.*?)(\{\{para\|id=([\d-]+))',s,re.S):
        q=N(m.group(1)); pid=m.group(4)
        ok = q in T.get(pid,'')
        other=[k for k,v in T.items() if q in v]
        print('OK ' if ok else 'BAD', pid, q[:70], '' if ok else other)
