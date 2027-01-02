import json,re,sys
out=json.load(open('txt.json')) if len(sys.argv)>2 and sys.argv[2]=='-a' else {}
d=json.load(open(sys.argv[1]))
tmp={}
for r in d:
    k=f"{r['book']}-{r['paragraph']}"
    tmp.setdefault(k,[]).append(re.sub(r'<[^>]+>','',r['content']))
for k,v in tmp.items(): out[k]=' '.join(v)
json.dump(out,open('txt.json','w'),ensure_ascii=False,indent=0)
for k in tmp: print('##',k,out[k][:2500]);print()
