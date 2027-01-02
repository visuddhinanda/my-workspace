import json,re,sys,os
from collections import defaultdict
paras=defaultdict(list)
for f in sys.argv[1:]:
  for s in json.load(open(f)):
    paras[(s['book'],s['paragraph'])].append((s['word_start'],s['content']))
store=json.load(open('paras.json')) if os.path.exists('paras.json') else {}
def clean(t):
  t=re.sub('<[^>]+>','',t); t=re.sub(r'\s+',' ',t).strip(); return t
for k in paras:
  txt=' '.join(clean(c) for _,c in sorted(paras[k]))
  store[f'{k[0]}-{k[1]}']=txt
  print(f'## {k[0]}-{k[1]}\n{txt}\n')
json.dump(store,open('paras.json','w'),ensure_ascii=False,indent=0)
