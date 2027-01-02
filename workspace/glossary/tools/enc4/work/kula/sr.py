import json,re,sys
d=json.load(open(sys.argv[1]))
print('count',d['count'])
for r in d['rows']:
    p=r.get('path') or [{}]
    print(r['book'],r['paragraph'],p[0].get('title'),'|',r.get('paliTitle'),'|',re.sub('<[^>]+>','',r.get('highlight',''))[:int(sys.argv[2]) if len(sys.argv)>2 else 250])
