import json,re,sys
from collections import defaultdict
d=json.load(open(sys.argv[1]))
p=defaultdict(list)
for r in d: p[(r['book'],r['paragraph'])].append((r['word_start'],re.sub('<[^>]+>','',r['content'])))
for k in sorted(p): print(f"{k[0]}-{k[1]}:", ' '.join(x for _,x in sorted(p[k])))
