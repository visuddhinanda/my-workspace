import json,re,sys
d=json.load(open(sys.argv[1])); w=int(sys.argv[2]) if len(sys.argv)>2 else 200
print(d.get('count'))
for r in d['rows']:
    h=re.sub('<[^>]+>','',r.get('highlight',''))
    print(f"{r['book']}-{r['paragraph']}", r['path'][0]['title'] if r.get('path') else '', '|', r.get('paliTitle','')[:25],'|', h[:w])
