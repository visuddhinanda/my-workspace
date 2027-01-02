import json,re,sys,unicodedata
T=json.load(open(sys.argv[2]))
def norm(x):
    x=re.sub(r'[A-Z]\d+\.\d+','',x)
    x=re.sub(r'\[[^\]]*\]','',x); x=re.sub(r'\([^)]*\)','',x)
    x=x.lower(); x=re.sub(r'[^a-zāīūṅñṭḍṇḷṃ]+',' ',x); return ' '.join(x.split())
s=open(sys.argv[1]).read()
bad=0
# each quote followed (eventually) by next para id
for m in re.finditer(r'“\*(.+?)\*”',s):
    q=m.group(1); rest=s[m.end():]
    ids=re.search(r'id=(\d+-\d+)',rest).group(1)
    src=norm(T.get(ids,''))
    for seg in re.split(r'…|\.\.\.|\bpe\b',q):
        n=norm(seg)
        if n and n not in src: print('MISS',ids,'|',seg[:80]); bad+=1
print('bad',bad)
