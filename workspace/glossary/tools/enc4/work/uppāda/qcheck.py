import json,re,sys
T=json.load(open(sys.argv[1]))
def N(s):
    s=re.sub(r'[MVPT]\d+\.\d+','',s)
    s=re.sub(r'\s+',' ',s)
    s=re.sub(r' ([,.;?!:’”])',r'\1',s)
    s=re.sub(r'([‘“]) ',r'\1',s)
    return s
T={k:N(v) for k,v in T.items()}
md=open(sys.argv[2]).read()
bad=0
for para in re.split(r'\n\s*\n|\n- ',md):
    ids=re.findall(r'para\|id=([\d-]+)',para)
    for q in re.findall(r'\*([^*]+)\*',para):
        ok=[i for i in ids if i in T and N(q) in T[i]]
        if not ok: print('MISS',ids,q[:90]); bad+=1
print('bad',bad)
