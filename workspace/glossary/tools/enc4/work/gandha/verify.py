import json,re,sys
T=json.load(open('texts.json'))
def n(s):
    s=s.lower(); s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+',' ',s); return ' '.join(s.split())
md=open(sys.argv[1]).read()
bad=0
for m in re.finditer(r'“\*(.+?)\*”(.*?)(?=“\*|$)',md,re.S):
    q=m.group(1); rest=m.group(2)
    ids=re.findall(r'id=(\d+-\d+)',md[m.end(1):m.end(1)+1500])
    segs=[x for x in re.split('…|\.\.\.',q) if n(x)]
    ok=False
    for cid in ids[:3]:
        t=n(T.get(cid,''))
        if all(n(x) in t for x in segs): ok=True;break
    if not ok: bad+=1; print('FAIL',ids[:3],q[:100])
print('bad',bad)
