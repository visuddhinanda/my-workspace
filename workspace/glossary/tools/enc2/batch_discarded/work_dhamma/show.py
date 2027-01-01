import json,re,sys
# usage: show.py file [maxchars]
d=json.load(open(sys.argv[1])); w=int(sys.argv[2]) if len(sys.argv)>2 else 260
rows=d['rows'] if isinstance(d,dict) else d
print('count',d.get('count') if isinstance(d,dict) else len(d),'rows',len(rows))
for r in rows:
    h=re.sub(r'<[^>]+>','',r.get('highlight') or r.get('content') or '')
    h=' '.join(h.split())
    print(f"{r['book']}-{r['paragraph']} [{r['path'][0]['title'] if r.get('path') else ''}|{r.get('paliTitle','')[:30]}] {h[:w]}")
