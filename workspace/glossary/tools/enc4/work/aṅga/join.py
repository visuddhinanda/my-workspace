import json,re,sys,collections
out=collections.OrderedDict()
for f in sys.argv[1:]:
  for r in json.load(open(f)):
    k=f"{r['book']}-{r['paragraph']}"
    t=re.sub(r'<code>[^<]*</code>','',r['content']); t=re.sub('<[^>]+>','',t)
    out.setdefault(k,[]).append((r.get('word_start',0),t.strip()))
res={k:' '.join(t for _,t in sorted(v)) for k,v in out.items()}
old=json.load(open('texts.json')) if __import__('os').path.exists('texts.json') else {}
old.update(res); json.dump(old,open('texts.json','w'),ensure_ascii=False,indent=0)
for k,v in res.items(): print('##',k,'\n',v,'\n')
