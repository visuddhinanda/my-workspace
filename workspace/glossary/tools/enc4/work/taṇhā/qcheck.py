import json,re,sys,glob,os
W=os.path.dirname(os.path.abspath(__file__))
def norm(t):
    t=re.sub(r'<code>.*?</code>','',t); t=re.sub(r'<[^>]+>','',t)
    t=re.sub(r'\[[^\]]*\]','',t); t=re.sub(r'\(\s*[^()]*\d[^()]*\)','',t)
    t=re.sub(r'[‘’“”\'"]','',t)
    return re.sub(r'\s+','',t)
src={}
for fn in glob.glob(W+'/*.json'):
    s=open(fn).read(); s=s[s.index('['):]
    for r in json.loads(s):
        if 'content' in r: src.setdefault(f"{r['book']}-{r['paragraph']}",[]).append(r['content'])
        else:
            bk=None
            for x in r['sentences']:
                k='-'.join(x['id'].split('-')[:2]); src.setdefault(k,[]).append(x['text'])
S={k:norm(' '.join(v)) for k,v in src.items()}
for f in sys.argv[1:]:
    body=open(f).read()
    # split into paragraphs; find quotes and citations following in same paragraph
    for para in body.split('\n'):
        quotes=re.findall(r'\*([^*\n]+)\*',para)
        cites=re.findall(r'id=(\d+-\d+)',para)
        for q in quotes:
            nq=norm(q)
            ok=[c for c in cites if c in S and nq in S[c]]
            if not ok:
                anyk=[k for k,v in S.items() if nq in v]
                print('MISS',f.split('/')[-1],q[:70],'| cites',cites,'| found in',anyk[:3])
print("checked")
