import json,re,sys
from collections import OrderedDict
d=json.load(open(sys.argv[1]))
paras=OrderedDict()
for r in d:
    k=f"{r.get('book')}-{r.get('paragraph')}"
    t=re.sub('<[^>]+>','',r.get('content',''))
    paras.setdefault(k,[]).append(t)
for k,v in paras.items(): print('==',k); print(' '.join(v)); print()
