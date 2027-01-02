import json,sys,re
d=json.load(open(sys.argv[1])); pat=sys.argv[2] if len(sys.argv)>2 else None
print(d['count'])
for r in d['rows']:
  h=re.sub(r'</?(mark|b)>','',r['highlight']).replace('\n',' ')
  if pat and not re.search(pat,h,re.I): continue
  print(f"{r['book']}-{r['paragraph']}", r['path'][0]['title'], '|', (r.get('paliTitle') or '')[:30], '|', h[:300])
