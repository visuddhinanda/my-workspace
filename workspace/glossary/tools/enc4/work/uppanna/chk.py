import re,json,sys,unicodedata
T=json.load(open('tools/enc4/work/uppanna/text.json'))
s=open('encyclopedia/uppanna.md').read()
def norm(t):
    t=re.sub(r'[MVPT]\d+\.\d+','',t)
    t=re.sub(r'\[[^\]]*\]','',t); t=re.sub(r'\([^)]*\)','',t)
    t=t.lower(); t=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+',' ',t)
    return ' '.join(t.split())
bad=0
for m in re.finditer(r'\*([^*]+)\*',s):
    rest=s[m.end():]; mm=re.search(r'para\|id=([\d-]+)',rest)
    pid=mm.group(1); src=norm(T[pid])
    for seg in re.split(r'…|\.\.\.',m.group(1)):
        n=norm(seg)
        if n and n not in src: bad+=1; print('MISS',pid,'|',seg[:100])
print('bad',bad)
