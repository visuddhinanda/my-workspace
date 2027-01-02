import json,re,glob,unicodedata
W='enc4/work/cīvara/'
P={}
for f in glob.glob(W+'g*.json'):
  for r in json.load(open(f)):
    k=f"{r['book']}-{r['paragraph']}"; P[k]=P.get(k,'')+' '+re.sub('<[^>]+>','',r['content'])
def norm(s):
  s=re.sub(r'[A-Z]\d\.\d+','',s); s=re.sub(r'\[[^\]]*\]|\([^)]*\)','',s)
  s=s.lower(); s=re.sub(r'[^a-zāīūṅñṭḍṇḷṃ]+',' ',s); return ' '.join(s.split())
md=open('../encyclopedia/cīvara.md').read()
body=md.split('---',2)[2]
bad=0
for para in body.split('\n'):
  quotes=re.findall(r'\*([^*]+)\*',para); cites=re.findall(r'id=(\d+-\d+)',para)
  for q in quotes:
    ok=[c for c in cites if c in P and norm(q) in norm(P[c])]
    missing=[c for c in cites if c not in P]
    if not ok: bad+=1; print('FAIL',cites,missing,q[:80])
print('bad',bad)
