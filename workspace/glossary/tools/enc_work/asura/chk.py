import json,re,sys,unicodedata
t=json.load(open('text.json'))
def n(s):
    s=unicodedata.normalize('NFC',s)
    s=re.sub(r'[MVPT]\d+\.\d+','',s); s=re.sub(r'\([^)]*\)','',s); s=re.sub(r'\[[^\]]*\]','',s)
    s=s.lower(); s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+',' ',s); return ' '.join(s.split())
md=open(sys.argv[1]).read()
body=md
bad=0
for m in re.finditer(r'“\*(.+?)\*”|"\*(.+?)\*"',body):
    q=m.group(1) or m.group(2)
    after=body[m.end():]
    mm=re.search(r'\{\{para\|id=(\d+-\d+)',after)
    pid=mm.group(1)
    src=n(t.get(pid,''))
    for seg in re.split(r'…|\.\.\.',q):
        s=n(seg)
        if s and s not in src: bad+=1;print('MISS',pid,'|',seg[:100])
print('bad',bad)
