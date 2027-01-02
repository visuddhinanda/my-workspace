import json,re,sys,unicodedata
src=json.load(open(sys.argv[2]))
def norm(t):
    t=re.sub(r'[VMPT]\d+\.\d+','',t)
    t=re.sub(r'\[[^\]]*\]','',t); t=re.sub(r'\([^)]*\)','',t)
    t=unicodedata.normalize('NFC',t).lower()
    return ' '.join(re.sub(r'[^\w]+',' ',t).split())
md=open(sys.argv[1]).read()
bad=0
for para in md.split('\n'):
    cites=re.findall(r'id=(\d+-\d+)',para)
    for q in re.findall(r'\*([^*]+)\*',para):
        parts=[norm(x) for x in re.split(r'…|\.\.\.|…pe…',q) if norm(x)]
        ok=all(any(pt in norm(src.get(c,'')) for c in cites) for pt in parts)
        if not ok: bad+=1; print('FAIL',cites,q[:120])
print('bad',bad)
