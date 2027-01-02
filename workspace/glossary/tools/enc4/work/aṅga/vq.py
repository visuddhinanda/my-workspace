import sys,re,json
t=json.load(open('/mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/tools/enc4/work/aṅga/texts.json'))
norm=lambda x:re.sub(r'\s*[‘’“”\'"]\s*','',re.sub(r'\s+',' ',re.sub(r'\s*([,;.?!–—-])\s*',r'\1',x))).strip()
allt={k:norm(v) for k,v in t.items()}
for f in sys.argv[1:]:
  s=open(f).read()
  for q in re.findall(r'\*([^*]+)\*',s):
    n=norm(q); hit=[k for k,v in allt.items() if n in v]
    print('OK ' if hit else 'BAD',hit[:2],q[:70])
