import json,re,sys
from collections import OrderedDict
out=OrderedDict()
for f in sys.argv[1:]:
    for r in json.load(open(f)):
        k=f"{r['book']}-{r['paragraph']}"
        out.setdefault(k,[]).append(re.sub('<[^>]+>','',r.get('content','')))
for k,v in out.items(): print(k,' '.join(v)); print()
