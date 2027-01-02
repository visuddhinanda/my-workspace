import json,re,sys
from collections import defaultdict
out=defaultdict(list)
for f in sys.argv[1:]:
    for r in json.load(open(f)):
        out[f"{r['book']}-{r['paragraph']}"].append((r['word_start'],re.sub(r'<[^>]+>','',r['content'])))
res={}
try: res=json.load(open('enc4/work/arūpa/texts.json'))
except: pass
for k,v in out.items(): res[k]=' '.join(t for _,t in sorted(v))
json.dump(res,open('enc4/work/arūpa/texts.json','w'),ensure_ascii=False,indent=0)
for k in out: print('##',k,res[k][:2500],'\n')
