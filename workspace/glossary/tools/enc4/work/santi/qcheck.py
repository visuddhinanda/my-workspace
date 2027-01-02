import json,re
txt={}
for f in ['get.json','get2.json','get3.json','get4.json']:
  d=json.load(open(f)); rows=d['rows'] if isinstance(d,dict) and 'rows' in d else d
  for r in rows:
    txt[f"{r['book']}-{r['paragraph']}"]=txt.get(f"{r['book']}-{r['paragraph']}",'')+' '+re.sub('<[^>]+>','',r['content'])
def norm(s):
  s=re.sub(r'[MVPT]\d+\.\d+','',s); s=re.sub(r'\[[^\]]*\]','',s)
  s=s.replace('‘‘','"').replace('’’','"').replace('‘',"'").replace('’',"'")
  s=re.sub(r'n ti\b','nti',s)
  s=re.sub(r'\s+([,.;?!"\'])',r'\1',s); s=re.sub(r'([\'"])\s+',r'\1',s); s=re.sub(r'\s+',' ',s)
  return s
allt=norm(' '.join(txt.values()))
md=open('/mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/encyclopedia/santi.md').read().replace('**','')
n=0
for q in re.findall(r'\*([^*\n]+)\*',md):
  n+=1
  parts=[p.strip() for p in re.split(r'…pe…|…',q) if p.strip()]
  bad=[p for p in parts if norm(p).strip(' ,;') not in allt]
  if bad: print('MISS',bad)
print('checked',n)
