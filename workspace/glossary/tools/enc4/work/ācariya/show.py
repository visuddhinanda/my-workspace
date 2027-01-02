import json,re,sys
d=json.load(open(sys.argv[1]))
rows=d if isinstance(d,list) else d.get('rows',d.get('data',d))
from collections import OrderedDict
o=OrderedDict()
for r in rows:
    o.setdefault(f"{r['book']}-{r['paragraph']}",[]).append(re.sub('<[^>]+>','',r.get('content','')))
db={}
try: db=json.load(open('texts.json'))
except: pass
for k,v in o.items():
    db[k]=' '.join(v); print('##',k); print(db[k][:int(sys.argv[2]) if len(sys.argv)>2 else 3000]); print()
json.dump(db,open('texts.json','w'),ensure_ascii=False)
