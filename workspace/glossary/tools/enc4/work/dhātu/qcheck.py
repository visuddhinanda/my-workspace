import json,re,sys,unicodedata
T=json.load(open('tools/enc4/work/dhātu/texts.json'))
def norm(s):
    s=re.sub(r'[A-Z]\d+\.\d+','',s); s=re.sub(r'\([^)]*\)','',s)
    s=unicodedata.normalize('NFC',s.lower())
    s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+',' ',s)
    return ' '.join(s.split())
bad=0
for f in sys.argv[1:]:
    txt=open(f).read()
    paras=re.split(r'\n',txt)
    for para in paras:
        cites=re.findall(r'\{\{para\|id=(\d+-\d+)',para)
        quotes=re.findall(r'“\*(.+?)\*”',para)
        for q in quotes:
            segs=[x for x in re.split(r'…',q) if norm(x)]
            ok=False
            for c in cites:
                src=norm(T.get(c,''))
                if all(norm(s) in src for s in segs): ok=True;break
            if not ok: bad+=1; print('BAD',f,cites,q[:100])
print('bad',bad)
