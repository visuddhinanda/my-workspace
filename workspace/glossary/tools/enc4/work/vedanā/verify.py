import json,re,sys,unicodedata
P=json.load(open(sys.argv[2]))
def norm(t):
    t=unicodedata.normalize('NFC',t)
    t=re.sub(r'[VMPTX]\d+\.\d+','',t)
    t=re.sub(r'\[[^\]]*\]|\([^)]*\)','',t)
    t=t.lower(); t=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+',' ',t); return ' '.join(t.split())
s=open(sys.argv[1]).read().split('---',2)[2]
bad=0;last=0
for m in re.finditer(r'\{\{para\|id=(\d+-\d+)\|style=reference\}\}',s):
    seg=s[last:m.start()]; last=m.end()
    src=norm(P.get(m.group(1),''))
    if not src: print('NO SRC',m.group(1)); bad+=1; continue
    for q in re.findall(r'\*([^*]+)\*',seg):
        for part in re.split(r'…|\.\.\.',q):
            n=norm(part)
            if n and n not in src: print('MISS',m.group(1),'|',part); bad+=1
print('bad',bad)
