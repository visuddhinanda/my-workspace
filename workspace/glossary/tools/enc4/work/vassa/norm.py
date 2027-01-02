import json,re,sys
def norm(t):
    t=re.sub('<[^>]+>','',t)
    t=re.sub(r'[A-Z]\d+\.\d+','',t)
    t=t.replace('‘‘','“').replace('’’','”')
    t=re.sub(r'\s+([,.;:?!”’)\]])',r'\1',t)
    t=re.sub(r'([“‘(\[])\s+',r'\1',t)
    t=re.sub(r'\s+',' ',t).strip()
    return t
out={}
for f in sys.argv[1:]:
    for r in json.load(open(f)):
        k=f"{r['book']}-{r['paragraph']}"
        out.setdefault(k,[]).append(norm(r['content']))
try: old=json.load(open('texts.json'))
except: old={}
old.update({k:' '.join(v) for k,v in out.items()})
json.dump(old,open('texts.json','w'),ensure_ascii=False,indent=0)
