import json,re,sys,unicodedata
W='/mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/tools/enc4/work/paññā/'
txt=json.load(open(W+'txt.json'))
def norm(s):
    s=unicodedata.normalize('NFC',s)
    s=re.sub(r'[MVPT]\d+\.\d+','',s)
    s=re.sub(r'\[[^\]]*\]','',s)
    return re.sub(r'[\s‘’“”"\'.,;:!?–—\-…()]','',s).lower()
md=open(sys.argv[1]).read()
bad=0
for para in md.split('\n'):
    ids=re.findall(r'para\|id=(\d+-\d+)',para)
    for q in re.findall(r'\*([^*]+)\*',para):
        parts=[norm(p) for p in q.split('…') if norm(p)]
        ok=any(all(p in norm(txt.get(i,'')) for p in parts) for i in ids)
        if not ok: bad+=1; print('NOTFOUND',ids,q[:80])
print('bad',bad)
