import json,re,sys
P=json.load(open('paras.json'))
def norm(t):
  t=re.sub(r'[A-Z]\d\.\d+','',t)              # page anchors
  t=re.sub(r'\[[^\]]*\]','',t)                # variant notes
  t=re.sub(r'\(\s*[a-zāīū]+\s*\.[^)]*\)','',t) # refs
  t=t.replace('‘‘','“').replace('’’','”').replace('‘','“').replace('’','”')
  t=re.sub(r'\s+',' ',t)
  t=re.sub(r'\s+([.,;?!”:])',r'\1',t); t=re.sub(r"([“])\s+",r"\1",t); t=re.sub(r"”\s+",r"”",t)
  t=t.replace('–','-')
  return re.sub(r'\s+',' ',t).strip().lower()
bad=0
for f in sys.argv[1:]:
  s=open(f).read()
  for para in re.split(r'\n\s*\n',s):
    ids=re.findall(r'id=(\d+-\d+)',para)
    for q in re.findall(r'“\*([^*]+)\*”',para):
      pieces=[x.strip(' .') for x in re.split(r'…',q) if x.strip(' .')]
      ok=all(any(norm(pc) in norm(P.get(i,'')) for i in ids) for pc in pieces)
      if not ok:
        bad+=1; print('BAD',f,ids,q[:120])
print('bad',bad)
