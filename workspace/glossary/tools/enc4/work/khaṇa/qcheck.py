import json,re,sys
T=json.load(open(sys.argv[1]))
def norm(x):
    x=re.sub(r'[A-Z]\d+\.\d+','',x)
    x=re.sub(r'\([^)]*\)','',x); x=re.sub(r'\[[^\]]*\]','',x)
    x=x.lower(); x=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+',' ',x)
    return ' '.join(x.split())
bad=n=0
for f in sys.argv[2:]:
    body=open(f).read().split('\n---\n',1)[1]
    for para in body.split('\n'):
        ids=re.findall(r'id=(\d+-\d+)',para)
        for q in re.findall(r'\*([^*]+)\*',para):
            n+=1
            segs=[norm(x) for x in q.split('…') if norm(x)]
            if not any(all(sg in norm(T.get(i,'')) for sg in segs) for i in ids):
                bad+=1; print('FAIL',f.split('/')[-1],ids,q[:90])
print('quotes',n,'bad',bad)
