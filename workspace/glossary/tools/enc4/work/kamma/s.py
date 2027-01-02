import json,re,sys
d=json.load(open(sys.argv[1]));print('count',d['count'])
for r in d['rows']:
  print(r['book'],r['paragraph'],r['path'][0]['title'],'/',r.get('paliTitle',''),'|',re.sub('<[^>]+>','',r['highlight'])[:int(sys.argv[2]) if len(sys.argv)>2 else 200])
