import json,re,unicodedata,sys
t=json.load(open('enc4/work/ṭhiti/texts.json'))
s=open('../encyclopedia/ṭhiti.md').read()
def norm(x):
    x=unicodedata.normalize('NFC',x)
    x=re.sub(r'[MVPT]\d+\.\d+','',x)
    x=re.sub(r'\([^)]*\)','',x)
    x=x.lower()
    x=re.sub(r'[^a-zāīūṅñṭḍṇḷṃ]+',' ',x)
    return ' '.join(x.split())
bad=0
for m in re.finditer(r'\*([^*]+)\*',s):
    q=m.group(1)
    seg=s[m.end():s.find('\n',m.end())]
    cand=re.findall(r'para\|id=(\d+-\d+)',seg)
    ok=any(c in t and all(norm(p) in norm(t[c]) for p in re.split(r'…',q) if norm(p)) for c in cand)
    if not ok: bad+=1;print('BAD',cand,repr(norm(q)[:60]), [norm(t[c])[:0] for c in cand])
print('bad',bad)
