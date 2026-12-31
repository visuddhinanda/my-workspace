import json,sys,re
w=sys.argv[1]
g=json.load(open(f'{w}/get.json'))
paras={}
for s in g:
    paras.setdefault((s['book'],s['paragraph']),[]).append(s)
def clean(h):
    t=re.sub(r'<[^>]+>','',h)
    t=re.sub(r'[A-Z]\d+\.\d+','',t)
    t=re.sub(r'\s+',' ',t).strip()
    return t
out={}
for k,ss in paras.items():
    ss.sort(key=lambda s:s['word_start'])
    out[f'{k[0]}-{k[1]}']=' '.join(clean(s['content']) for s in ss)
json.dump(out,open(f'{w}/paras.json','w'),ensure_ascii=False,indent=0)
# meta
meta={}
for f in ['bold','search']:
    for r in json.load(open(f'{w}/{f}.json'))['rows']:
        k=f"{r['book']}-{r['paragraph']}"
        m=meta.setdefault(k,{'bold':False,'rank':r.get('rank'),'doc':r['path'][0]['title'] if isinstance(r['path'][0],dict) else r['path'][0],'chapter':r['paliTitle'],'path':[p['title'] if isinstance(p,dict) else p for p in r['path']]})
        if f=='bold': m['bold']=True
json.dump(meta,open(f'{w}/meta.json','w'),ensure_ascii=False,indent=0)
print(len(out),len(meta))
