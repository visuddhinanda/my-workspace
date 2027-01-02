import json,re,sys,unicodedata
T=json.load(open(sys.argv[2]))
def norm(s):
    s=re.sub(r'[A-Z]\d+\.\d+','',s); s=re.sub(r'\[[^\]]*\]','',s); s=re.sub(r'\([^)]*\)','',s)
    s=s.lower(); s=re.sub(r"[^a-zāīūṃṅñṭḍṇḷ]+",' ',s); return ' '.join(s.split())
md=open(sys.argv[1]).read()
# split into paragraphs; each quote is checked against the cited ids following it in the same paragraph (or whole set)
for para in md.split('\n'):
    ids=re.findall(r'id=(\d+-\d+)',para)
    for q in re.findall(r'\*([^*]+)\*',para):
        src=' '.join(norm(T[i]) for i in ids if i in T)
        for seg in re.split(r'…pe…|…',q):
            n=norm(seg)
            if n and n not in src: print('MISS',ids,'|',seg[:100])
    for i in ids:
        if i not in T: print('NOTEXT',i)
print('done')
