import json,re,sys
t=json.load(open('text.json'))
def norm(x):
    x=re.sub(r'\[[^\]]*\]','',x)
    x=re.sub(r'[A-Z]\d\.\d+','',x)
    x=x.replace('‘‘','"').replace('’’','"').replace('“','"').replace('”','"').replace("‘","'").replace("’","'")
    x=x.replace('…',' … ')
    x=re.sub(r'\s+',' ',x)
    x=re.sub(r' ?([,.;:?!()\'"–…]) ?',r'\1',x)
    return x.strip()
s=open(sys.argv[1]).read()
bad=0
for para in s.split('\n'):
    cites=re.findall(r'para\|id=(\d+-\d+)',para)
    for q in re.findall(r'\*([^*]+)\*',para):
        nq=norm(q)
        ok=[c for c in set(cites) if c in t and nq in norm(t[c])]
        if not ok: bad+=1; print('MISS',cites,q[:120])
print('bad',bad)
