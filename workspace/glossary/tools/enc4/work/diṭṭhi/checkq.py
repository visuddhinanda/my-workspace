import json,re,sys,unicodedata
t=json.load(open('/mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/tools/enc4/work/diṭṭhi/texts.json'))
def n(s):
    s=re.sub(r'[A-Z]\d+\.\d+','',s); s=s.lower()
    s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+',' ',s)
    return ' '.join(s.split())
bad=0
for f in sys.argv[1:]:
    for ln,line in enumerate(open(f),1):
        ids=re.findall(r'id=(\d+-\d+)',line)
        for q in re.findall(r'\*([^*]+)\*',line):
            ok=False
            for seg in re.split(r'…pe…|…',q):
                if not n(seg): continue
                if not any(n(seg) in n(t.get(i,'')) for i in ids): print('BAD',f,ln,seg[:80],ids); bad+=1
print('bad',bad)
