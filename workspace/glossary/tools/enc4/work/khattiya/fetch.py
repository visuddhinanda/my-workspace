import json,re,subprocess,sys,time,os
C='cache.json'
cache=json.load(open(C)) if os.path.exists(C) else {}
def norm(t):
    t=re.sub('<[^>]+>','',t)
    t=re.sub(r'(?<=\w)[VMPT]\d+\.\d+','',t)
    t=re.sub(r'\s+([,.;:?!’—–\]\)])',r'\1',t)
    t=re.sub(r'([‘\[\(])\s+',r'\1',t)
    t=t.replace("‘‘",'“').replace("’’",'”')
    t=re.sub(r'\s+',' ',t).strip()
    return t
need=[c for c in sys.argv[1:] if c not in cache]
if need:
    out=subprocess.run(['wikipali','get']+[c.replace('-',':') for c in need]+['--json'],capture_output=True,text=True).stdout
    time.sleep(2)
    for r in json.loads(out):
        k=f"{r['book']}-{r['paragraph']}"
        cache[k]=(cache.get(k,'')+' '+norm(r.get('content',''))).strip()
    json.dump(cache,open(C,'w'),ensure_ascii=False,indent=0)
for c in sys.argv[1:]:
    print('##',c, cache.get(c,'MISSING')[:2500]); print()
