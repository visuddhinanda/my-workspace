import json,re,sys
d=json.load(open(sys.argv[1]))
rows=d if isinstance(d,list) else d.get('rows',d.get('data',[]))
out={}
for r in rows:
    t=re.sub('<[^>]+>','',r['content'])
    t=re.sub(r'[MVPT]\d+\.\d+','',t)
    t=re.sub(r'\s+',' ',t).replace(' ,',',').replace(' .','.').replace(' ;',';').replace(' ?','?').replace('‘‘ ','“').replace(' ’’','”').replace(' –',' –')
    k=f"{r['book']}-{r['paragraph']}"
    out[k]=out.get(k,'')+' '+t.strip()
for k,v in out.items(): print('##',k,v.strip()[:1800]);print()
json.dump(out,open(sys.argv[1]+'.clean.json','w'),ensure_ascii=False)
