import json,re,glob,sys
def norm(t):
    t=re.sub(r'[MVPT]\d+\.\d+','',t)
    t=t.replace('‘‘','“').replace('’’','”')
    t=re.sub(r'\s+([,.;?!:’”\)])',r'\1',t); t=re.sub(r'([‘“\(])\s+',r'\1',t)
    t=t.replace('“',"'").replace('”',"'").replace('‘',"'").replace('’',"'")
    t=re.sub(r'\s*\[[^\]]*\]','',t); t=re.sub(r"'\s+(ti|nti)\b",r"'\1",t)
    return re.sub(r'\s+',' ',t)
txt={}
for f in glob.glob('/mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/tools/enc4/work/dassana/get*.json'):
    for r in json.load(open(f)):
        k=f"{r['book']}-{r['paragraph']}"; txt[k]=txt.get(k,'')+' '+re.sub('<[^>]+>','',r['content'])
txt={k:norm(v) for k,v in txt.items()}
s=open(sys.argv[1]).read()
bad=0
for m in re.finditer(r'\*([^*]+)\*',s):
    q=norm(m.group(1)).strip()
    cites=re.findall(r'id=(\d+-\d+)',s[m.end():m.end()+1500])
    ok=[c for c in cites if q in txt.get(c,'')]
    if not ok: bad+=1; print('MISS',q[:90],cites[:3])
print('bad',bad)
