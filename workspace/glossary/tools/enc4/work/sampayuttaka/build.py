import json,re,sys
d=json.load(open('get.json'))
def clean(s):
    s=re.sub(r'<code>[^<]*</code>','',s)
    s=re.sub(r'<[^>]+>','',s)
    s=re.sub(r'\s+',' ',s)
    s=re.sub(r' ([.,;:?!’)])',r'\1',s); s=re.sub(r'([‘(]) ',r'\1',s)
    s=s.replace('‘‘','“').replace('’’','”')
    return s.strip()
out={}
for r in sorted(d,key=lambda r:(r['book'],r['paragraph'],r['word_start'])):
    k=f"{r['book']}-{r['paragraph']}"; out.setdefault(k,[]).append(clean(r['content']))
out={k:' '.join(v) for k,v in out.items()}
json.dump(out,open('texts.json','w'),ensure_ascii=False,indent=1)
