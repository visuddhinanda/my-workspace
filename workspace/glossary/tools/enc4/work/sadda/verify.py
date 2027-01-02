import json,re,sys,unicodedata
T=json.load(open(sys.argv[1]))
def norm(s):
    s=unicodedata.normalize('NFC',s)
    s=re.sub(r'[MVPT]\d+\.\d+','',s)
    s=re.sub(r'\[[^\]]*\]','',s); s=re.sub(r'\([^)]*\)','',s)
    s=s.lower(); s=re.sub(r'[^\w]+|_|\d',' ',s); return ' '.join(s.split())
for f in sys.argv[2:]:
    s=open(f).read(); bad=0
    for para in re.split(r'\n',s):
        ids=re.findall(r'para\|id=(\d+-\d+)',para)
        for m in re.finditer(r'\*([^*]+)\*',para):
            q=m.group(1); after=para[m.end():]
            nid=re.search(r'para\|id=(\d+-\d+)',after)
            k=nid.group(1) if nid else None
            src=norm(T.get(k,''))
            for seg in re.split(r'…|\.\.\.',q):
                n=norm(seg)
                if n and n not in src: print('MISS',f,k,'|',seg); bad+=1
    print(f,'bad',bad)
