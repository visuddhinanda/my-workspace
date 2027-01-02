import json,re,sys,unicodedata
T=json.load(open(sys.argv[1]))
def N(s):
    s=re.sub(r'[MVPT]\d+\.\d+','',s); s=re.sub(r'\([^)]*\)','',s)
    s=unicodedata.normalize('NFC',s.lower()); s=re.sub(r'[^\w]+',' ',s); return ''.join(s.split())
bad=0
for f in sys.argv[2:]:
    txt=open(f).read()
    body=txt.split('\n---\n',1)[1]
    for para in body.split('\n'):
        ids=re.findall(r'id=(\d+-\d+)',para)
        for q in re.findall(r'\*([^*]+)\*',para):
            segs=[x for x in re.split(r'…|\.\.\.',q) if x.strip()]
            ok=all(any(N(sg) in N(T.get(i,'')) for i in ids) for sg in segs)
            if not ok: bad+=1; print('FAIL',f,ids,q[:80])
print('bad',bad)
