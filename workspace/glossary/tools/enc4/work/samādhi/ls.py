import json,re,sys
d=json.load(open(sys.argv[1])); print('count',d['count'])
for r in d['rows']:
    t=re.sub('<[^>]+>','',r.get('highlight',''))
    print(f"{r['book']}-{r['paragraph']}", r['path'][0]['title'],'/',r['path'][-1]['title'], '|', t[:int(sys.argv[2]) if len(sys.argv)>2 else 200])
