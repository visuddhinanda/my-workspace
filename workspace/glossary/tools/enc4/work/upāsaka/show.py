import json,re,sys
d=json.load(open(sys.argv[1]))
rows=d if isinstance(d,list) else d.get('rows',d.get('data',d))
cur=None
for r in rows:
  k=(r.get('book'),r.get('paragraph'))
  if k!=cur: print('\n##',*k); cur=k
  print(re.sub(r'<[^>]+>','',r.get('content','')))
