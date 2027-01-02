import json,re,sys,subprocess,time
def norm(s):
    s=re.sub('<[^>]+>','',s)
    s=re.sub(r'[A-Z]\d+\.\d+','',s)
    s=re.sub(r'\([^)]*\)|\[[^\]]*\]','',s)
    s=s.lower()
    s=re.sub(r"[^a-zāīūṃṅñṭḍṇḷ]+",' ',s)
    return ' '.join(s.split())
allids=set(); files=sys.argv[1:]
for f in files: allids|=set(re.findall(r'id=(\d+-\d+)',open(f).read()))
coords=[i.replace('-',':') for i in sorted(allids)]
out=subprocess.run(['wikipali','get',*coords,'--json'],capture_output=True,text=True).stdout
d=json.load(open('/dev/stdin')) if False else json.loads(out)
txt={}
for r in d: txt.setdefault(f"{r['book']}-{r['paragraph']}",[]).append(r['content'])
missing=[i for i in allids if i not in txt]
print('missing paras:',missing)
alln={k:norm(' '.join(v)) for k,v in txt.items()}
bad=0
for f in files:
    s=open(f).read()
    for para in s.split('\n'):
        ids=re.findall(r'id=(\d+-\d+)',para)
        pool=' '.join(alln.get(i,'') for i in ids)
        for q in re.findall(r'\*([^*]+)\*',para):
            for seg in re.split(r'…|\.\.\.',q):
                n=norm(seg)
                if n and n not in pool:
                    bad+=1; print('BAD',f,'|',seg[:100])
print('bad',bad)
