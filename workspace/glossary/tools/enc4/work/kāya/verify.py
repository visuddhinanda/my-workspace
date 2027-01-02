import re,json,sys
T=json.load(open('tools/enc4/work/kāya/text.json'))
def norm(s):
    s=re.sub(r'[A-Z]\d+\.\d+','',s)
    s=re.sub(r'\[[^\]]*\]','',s); s=re.sub(r'\([^)]*\)','',s)
    s=s.lower(); s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+',' ',s); return ' '.join(s.split())
bad=0;n=0
for f in sys.argv[1:]:
    s=open(f).read()
    # paragraphs: each quote attaches to next para cites
    for m in re.finditer(r'\*([^*]+)\*',s):
        q=m.group(1); rest=s[m.end():]
        ids=re.findall(r'\{\{para\|id=(\d+-\d+)',rest)[:3]
        segs=[x for x in re.split(r'…|\.\.\.',q) if norm(x)]
        ok=all(any(norm(seg) in norm(T.get(i,'')) for i in ids) for seg in segs)
        n+=1
        if not ok: bad+=1; print('BAD',f,ids,q[:120])
print(n,'quotes',bad,'bad')
