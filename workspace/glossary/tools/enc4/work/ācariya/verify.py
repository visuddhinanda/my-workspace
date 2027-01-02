import json,re,sys,unicodedata
db=json.load(open('texts.json'))
def norm(s):
    s=re.sub(r'[A-Z]\d+\.\d+','',s)
    s=re.sub(r'\([^)]*\)|\[[^\]]*\]','',s)
    s=s.lower()
    s=''.join(c if (c.isalpha() or unicodedata.category(c).startswith('M')) else ' ' for c in s)
    return ' '.join(s.split())
bad=0
for f in sys.argv[1:]:
    body=open(f).read().split('---',2)[2]
    for para in body.split('\n\n'):
        ids=re.findall(r'id=(\d+-\d+)',para)
        for q in re.findall(r'\*([^*]+)\*',para):
            parts=[norm(p) for p in re.split(r'…|\.\.\.',q) if norm(p)]
            ok=all(any(p in norm(db.get(i,'')) for i in ids) for p in parts)
            missing=[i for i in ids if i not in db]
            if not ok: bad+=1; print('FAIL',f.split('/')[-1],ids,missing,q[:80])
print('bad',bad)
