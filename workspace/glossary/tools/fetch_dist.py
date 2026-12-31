import json,subprocess,time,sys,os
OUT='/home/ubuntu/workspace/my-workspace/workspace/glossary/snapshots/dist.jsonl'
words=[w.strip() for w in open(sys.argv[1],encoding='utf-8') if w.strip()]
done=set()
if os.path.exists(OUT):
    for l in open(OUT,encoding='utf-8'):
        try: done.add(json.loads(l)['word'])
        except: pass
# reuse forms from snapshots
forms={}
for fn in ['search.jsonl','search_pn.jsonl']:
    p='/home/ubuntu/workspace/my-workspace/workspace/glossary/snapshots/'+fn
    for l in open(p,encoding='utf-8'):
        d=json.loads(l)
        if d.get('forms'): forms[d['word']]=[x[0] for x in d['forms']]
def call(args):
    for i in range(3):
        r=subprocess.run(['wikipali',*args,'--json'],capture_output=True,text=True)
        time.sleep(2)
        if r.returncode==0 and r.stdout.strip():
            try: return json.loads(r.stdout)
            except: pass
        time.sleep(10)
    return None
for w in words:
    if w in done: continue
    q=w.replace(' ','')
    fs=forms.get(w)
    if not fs:
        f=call(['forms',q,'--limit','3']) or []
        pick=next((c for c in f if c.get('base','').lower()==q.lower()), f[0] if f else None)
        P=q.lower()[:max(2,len(q)-2)]
        fs=[x['word'] for x in (pick or {}).get('forms',[]) if x['word'].lower().startswith(P)][:40]
    rec={'word':w,'time':time.strftime('%Y-%m-%d %H:%M:%S'),'forms':fs}
    if fs:
        d=call(['dist',','.join(fs),'--limit','500'])
        rec['rows']=[{'book':r['book'],'para':r['paragraph'],'title':r.get('paliTitle',''),'count':r['count'],'tags':[t['name'] for t in r.get('tags',[])]} for r in (d or {}).get('rows',[])] if d else None
    with open(OUT,'a',encoding='utf-8') as o: o.write(json.dumps(rec,ensure_ascii=False)+'\n')
    print(w,flush=True)
