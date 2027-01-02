import json,re,sys
o=json.load(open('paras.json'))
def N(s):
    s=re.sub(r'[A-Z]\d+\.\d+','',s)
    s=re.sub(r'\[[^\]]*\]','',s)
    s=re.sub(r'\([^)]*\)','',s)
    s=s.lower()
    s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+',' ',s)
    return ' '.join(s.split())
bad=0
for f in sys.argv[1:]:
    s=open(f).read()
    body=s
    toks=re.finditer(r'\*([^*]+)\*|\{\{para\|id=(\d+-\d+)',body)
    pend=[]
    for m in toks:
        if m.group(1): pend.append(m.group(1))
        else:
            k=m.group(2)
            if k not in o: print('MISSING para',k); bad+=1; pend=[]; continue
            P=N(o[k])
            for q in pend:
                for seg in re.split(r'…|\.\.\.',q):
                    if N(seg) and N(seg) not in P:
                        print(f,k,'NOT FOUND:',seg); bad+=1
            pend=[]
print('bad',bad)
