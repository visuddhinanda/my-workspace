import re,sys,json
def clean(t):
    t=re.sub(r'<[^>]+>',' ',t)
    t=re.sub(r'[A-Z]\d+\.\d+','',t)
    t=re.sub(r'\[[^\]]*\]','',t)
    t=re.sub(r'\(\s*[^()]*\d[^()]*\)','',t)
    t=t.replace('‘‘','“').replace('’’','”')
    t=re.sub(r'\s+([,.;:?!’”–])',r'\1',t)
    t=re.sub(r'([‘“])\s+',r'\1',t)
    t=re.sub(r'\s+',' ',t).strip()
    return t
out={}
for c in open(sys.argv[1]).read().split():
    out[c]=clean(open(f'para_cache/{c}.txt').read())
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
