import json,re,sys
from collections import OrderedDict
out=OrderedDict()
for f in sys.argv[1:]:
  d=json.load(open(f)); rows=d if isinstance(d,list) else d.get('rows',d)
  for r in rows:
    c=re.sub(r'<[^>]+>','',r['content'])
    c=re.sub(r'[VMPT]\d+\.\d+','',c); c=re.sub(r'\[[^\]]*\]','',c); c=re.sub(r'\([^)]*\)','',c)
    c=c.replace('‘‘','“').replace('’’','”')
    c=re.sub(r'\s+([,.;?!:’”–])',r'\1',c); c=re.sub(r'([‘“])\s+',r'\1',c); c=re.sub(r'\s+',' ',c).strip()
    out.setdefault(f"{r['book']}-{r['paragraph']}",[]).append(c)
res={k:' '.join(v) for k,v in out.items()}
old={}
try: old=json.load(open('enc4/work/dhana/paras.json'))
except: pass
old.update(res); json.dump(old,open('enc4/work/dhana/paras.json','w'),ensure_ascii=False,indent=0)
for k,v in res.items(): print('##',k,v);print()
