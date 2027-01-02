import re,sys,unicodedata
s=open(sys.argv[1]).read().split('---',2)[2]
def norm(t):
    t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'[A-Z]\d+\.\d+','',t); t=re.sub(r'\[[^\]]*\]','',t)
    t=unicodedata.normalize('NFC',t).lower()
    t=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+',' ',t); return ' '+re.sub(r'\s+',' ',t).strip()+' '
bad=0
for m in re.finditer(r'\*([^*]+)\*',s):
    q=m.group(1); n=re.search(r'\{\{para\|id=(\d+-\d+)',s[m.end():])
    pid=n.group(1); src=norm(open(f'para_cache/{pid}.txt').read())
    for seg in re.split(r'…|\.\.\.',q):
        if not seg.strip(): continue
        if norm(seg) not in src: bad+=1; print('FAIL',pid,seg[:100])
print('bad',bad)
