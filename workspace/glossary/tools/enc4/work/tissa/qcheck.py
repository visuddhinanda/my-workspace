import re,json,sys,unicodedata
db=json.load(open('enc4/work/tissa/texts.json'))
def norm(s):
  s=unicodedata.normalize('NFC',s)
  s=re.sub(r'[A-Z]\d+\.\d+','',s); s=re.sub(r'\[[^\]]*\]','',s); s=re.sub(r'\([^)]*\)','',s)
  s=s.lower(); s=re.sub(r'[^a-zāīūṅñṭḍṇḷṃ]+',' ',s); return ' '.join(s.split())
bad=0
for f in sys.argv[1:]:
  t=open(f).read()
  # split into segments: each quote followed (later) by nearest para ids in same paragraph
  for para in t.split('\n'):
    ids=re.findall(r'para\|id=(\d+-\d+)',para)
    for q in re.findall(r'“\*(.+?)\*”',para):
      src=' '.join(norm(db.get(i,'')) for i in ids)
      for seg in re.split(r'…|\.\.\.',q):
        n=norm(seg)
        if n and n not in src:
          print(f,'| NOT FOUND:',seg[:90],ids); bad+=1
print('bad',bad)
