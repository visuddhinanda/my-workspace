import json,re,sys,unicodedata
p=json.load(open('enc_work/bimbisāra/paras.json'))
s=re.sub(r'\*\*','',open(sys.argv[1]).read().split('---',2)[2])
def N(t):
    t=unicodedata.normalize('NFC',t)
    t=re.sub(r'[MVPT]\d+\.\d+','',t)
    t=re.sub(r'\[[^\]]*\]|\([^)]*\)','',t)
    t=t.lower()
    t=re.sub(r'[^a-zāīūṅñṭḍṇḷṃ]+',' ',t)
    return ' '.join(t.split())
bad=0
for m in re.finditer(r'\*([^*]+)\*',s):
    q=m.group(1)
    ids=re.findall(r'\{\{para\|id=(\d+-\d+)',s[m.end():])
    if not ids: print('NOID',q);bad+=1;continue
    src=N(p.get(ids[0],''))
    for seg in re.split(r'…|\.\.\.',q):
        if N(seg) and N(seg) not in src: print('MISS',ids[0],seg[:80]);bad+=1
print('bad',bad)
missing=[i for i in set(re.findall(r'id=(\d+-\d+)',s)) if i not in p]
print('not fetched',missing)
