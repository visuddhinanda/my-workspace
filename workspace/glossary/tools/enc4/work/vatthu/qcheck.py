import json,re,sys,unicodedata
T=json.load(open(sys.argv[1]))
def norm(s):
    s=unicodedata.normalize('NFC',s)
    s=re.sub(r'[A-Z]\d+\.\d+','',s)
    s=re.sub(r'\([^)]*\)','',s)
    s=s.lower()
    s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+',' ',s)
    return ' '.join(s.split())
bad=0
for f in sys.argv[2:]:
    t=open(f).read()
    for m in re.finditer(r'\*([^*]+)\*(.*?)\{\{para\|id=(\d+-\d+)',t,re.S):
        q,pid=m.group(1),m.group(3)
        # ensure template is the first after quote
        src=norm(T.get(pid,''))
        for seg in re.split(r'…|\.\.\.',q):
            n=norm(seg)
            if n and n not in src: print('MISS',f,pid,seg[:80]); bad+=1
print('bad',bad)
