import json,re,sys,glob,unicodedata
T={}
for f in glob.glob('g*.json')+['sam.json']:
  for r in json.load(open(f)):
    k=f"{r['book']}-{r['paragraph']}"; T[k]=T.get(k,'')+' '+re.sub('<[^>]+>','',r['content'])
def N(s):
  s=re.sub(r'[A-Z]\d\.\d+','',s)
  s=re.sub(r'\([^)]*\)|\[[^\]]*\]','',s)
  s=s.lower()
  s=re.sub(r"[^a-zāīūṭḍṇñṅḷṃ]+",' ',s)
  return ' '.join(s.split())
bad=0
for f in sys.argv[1:]:
  txt=open(f).read()
  for para in txt.split('\n'):
    cites=re.findall(r'para\|id=(\d+-\d+)',para)
    for q in re.findall(r'\*([^*]+)\*',para):
      src=' '.join(N(T.get(c,'')) for c in cites)
      for seg in re.split(r'…|\.\.\.',q):
        if N(seg) and N(seg) not in src:
          print('BAD',f.split('/')[-1],cites,seg[:90]); bad+=1
      miss=[c for c in cites if c not in T]
      if miss: print('nofetch',miss)
print('bad',bad)
