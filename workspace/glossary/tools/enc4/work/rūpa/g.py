import json,sys,re
d=json.load(open(sys.argv[1]))
rows=d if isinstance(d,list) else d.get('rows',d.get('data',d))
import collections
out=collections.OrderedDict()
for r in rows:
  k=f"{r.get('book')}-{r.get('paragraph')}"
  out.setdefault(k,[]).append(r.get('content',''))
for k,v in out.items():
  t=re.sub(r'<[^>]+>','',' '.join(v))
  print('##',k); print(t[:int(sys.argv[2]) if len(sys.argv)>2 else 3000]); print()
