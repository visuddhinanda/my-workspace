import json,re,sys
P=json.load(open(sys.argv[1]))
def norm(s):
    s=re.sub(r'[A-Z]\d+\.\d+','',s)
    s=re.sub(r'\([^)]*\)|\[[^\]]*\]','',s)
    s=s.lower()
    s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+',' ',s)
    return ' '.join(s.split())
bad=0
for f in sys.argv[2:]:
    t=open(f).read()
    # split into paragraphs; for each quote find the nearest following citations
    for para in t.split('\n'):
        for m in re.finditer(r'\*([^*]+)\*',para):
            q=m.group(1)
            rest=para[m.end():]
            ids=re.findall(r'id=(\d+-\d+)',rest)
            ok=False
            for i in ids[:4]:
                src=norm(P.get(i,''))
                if all(norm(seg) in src for seg in re.split(r'…|\.\.\.',q) if norm(seg)):
                    ok=True;break
            if not ok:
                bad+=1;print('FAIL',f.split('/')[-1],ids[:2],q[:90])
print('bad',bad)
