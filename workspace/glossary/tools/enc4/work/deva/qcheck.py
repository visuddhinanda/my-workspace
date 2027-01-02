import json,re,sys,unicodedata
T=json.load(open('enc4/work/deva/text.json'))
def norm(s):
    s=unicodedata.normalize('NFC',s)
    s=re.sub(r'[A-Z]\d+\.\d+','',s)
    s=re.sub(r'\[[^\]]*\]','',s); s=re.sub(r'\([^)]*\)','',s)
    s=s.lower(); s=re.sub(r'[^\w]+',' ',s); s=re.sub(r'[\d_]+',' ',s)
    return ' '.join(s.split())
for f in sys.argv[1:]:
    txt=open(f).read()
    # split into segments: each paragraph; quotes are *...*; citations following in same paragraph
    for para in txt.split('\n'):
        qs=re.findall(r'\*([^*]+)\*',para); ids=re.findall(r'para\|id=([\d-]+)',para)
        for q in qs:
            ok=False
            for seg in re.split(r'…|\.\.\.',q):
                pass
            nq=norm(q)
            for i in ids:
                if i in T and nq in norm(T[i]): ok=True;break
            if not ok: print('MISS',f,'|',q[:80],ids)
print('done')
