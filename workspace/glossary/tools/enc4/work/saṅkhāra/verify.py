import json,re,sys,unicodedata
P=json.load(open(sys.argv[1]))
def norm(t):
    t=re.sub(r'[A-Z]\d+\.\d+','',t)            # page markers
    t=re.sub(r'\[[^\]]*\]','',t); t=re.sub(r'\([^)]*\)','',t)
    t=t.lower(); t=re.sub(r'[^a-zāīūṅñṭḍṇḷṃ]+',' ',t); return ' '.join(t.split())
NP={k:norm(v) for k,v in P.items()}
bad=0
for f in sys.argv[2:]:
    s=open(f).read()
    for m in re.finditer(r'\*([^*]+)\*',s):
        q=m.group(1); rest=s[m.end():]
        c=re.search(r'\{\{para\|id=(\d+-\d+)',rest); cid=c.group(1)
        if cid not in NP: print('NOPARA',f,cid,q[:40]); bad+=1; continue
        for seg in re.split(r'…|\.\.\.',q):
            n=norm(seg)
            if n and n not in NP[cid]:
                print('MISS',f,cid,'|',seg[:90]); bad+=1
print('bad',bad)
