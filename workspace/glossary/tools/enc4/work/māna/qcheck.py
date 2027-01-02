import json,re,sys
raw=json.load(open('enc4/work/māna/get.json'))
rows=raw if isinstance(raw,list) else (raw.get('rows') or raw.get('data'))
def norm(s):
    s=re.sub('<[^>]+>','',s); s=re.sub(r'\[[^\]]*\]','',s)
    s=re.sub(r'(?<=[a-zāīūṃṅñṭḍṇḷ])[A-Z]\d*\.\d+','',s)
    s=re.sub(r'\s*[’]+\s*(?=ti[\s,.;])','',s)
    s=re.sub(r'[‘’"“”]','',s); s=re.sub(r'\s+([,.;?!:])',r'\1',s); s=re.sub(r'\s+',' ',s)
    return s.strip().lower()
txt={}
for r in rows:
    k=f"{r['book']}-{r['paragraph']}"; txt[k]=txt.get(k,'')+' '+r['content']
txt={k:norm(v) for k,v in txt.items()}
body=open('../encyclopedia/māna.md').read().split('\n---\n',1)[1]
n=0
for para in body.split('\n'):
    cites=re.findall(r'id=(\d+-\d+)',para)
    for q in re.findall(r'\*([^*]+)\*',para):
        n+=1
        if not [c for c in cites if norm(q).rstrip('.') in txt.get(c,'')]: print('MISS',cites,q[:80])
print('checked',n)
