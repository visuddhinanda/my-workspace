import json,re,sys,glob,unicodedata
paras={}
for f in glob.glob('g_*.json'):
    for r in json.load(open(f)):
        k=f"{r['book']}-{r['paragraph']}"
        paras[k]=paras.get(k,'')+' '+re.sub('<[^>]+>','',r['content'])
def norm(s):
    s=re.sub(r'[MVPT]\d+\.\d+','',s)
    s=re.sub(r'\([^)]*\)','',s); s=re.sub(r'\[[^\]]*\]','',s)
    s=s.lower()
    s=re.sub(r"[^a-zāīūṅñṭḍṇḷṃ]+",' ',s)
    return ''.join(s.split())
for md in sys.argv[1:]:
    t=open(md).read()
    # split into paragraphs; for each quote find coords in same line
    for line in t.split('\n'):
        coords=re.findall(r'id=(\d+-\d+)',line)
        for q in re.findall(r'\*([^*]+)\*',line):
            ok=False
            for seg in re.split(r'…|\.\.\.',q):
                n=norm(seg)
                if not n: continue
                if n not in norm(' '.join(paras.get(c,'') for c in coords)):
                    print('FAIL',md.split('/')[-1],coords,'|',seg[:80]); break
