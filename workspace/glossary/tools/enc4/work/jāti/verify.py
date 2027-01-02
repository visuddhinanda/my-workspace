import json,re,sys,glob,unicodedata
W='/mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/tools/enc4/work/jāti/'
txt={}
for f in glob.glob(W+'g*.json'):
    d=json.load(open(f)); rows=d if isinstance(d,list) else d.get('rows',d)
    for r in rows:
        k=f"{r['book']}-{r['paragraph']}"; txt[k]=txt.get(k,'')+' '+re.sub('<[^>]+>','',r['content'])
def N(t):
    t=unicodedata.normalize('NFC',t)
    t=re.sub(r'[MVPT]\d+\.\d+','',t)
    t=re.sub(r'\([^)]*\)','',t); t=re.sub(r'\[[^\]]*\]','',t)
    t=t.lower(); t=re.sub(r'[^\w]+|\d|_',' ',t)
    return ' '+' '.join(t.split())+' '
s=open(sys.argv[1]).read().split('---',2)[2]
bad=0;n=0
tpl=[(m.start(),m.group(1)) for m in re.finditer(r'\{\{para\|id=([\d-]+)',s)]
for m in re.finditer(r'\*([^*\n]+)\*',s):
    q=m.group(1); k=next(t for p,t in tpl if p>m.end())
    for seg in q.split('…'):
        if not seg.strip(): continue
        n+=1
        if N(seg) not in N(txt.get(k,'')): bad+=1; print('MISS',k,seg[:80])
print('checked',n,'bad',bad)
