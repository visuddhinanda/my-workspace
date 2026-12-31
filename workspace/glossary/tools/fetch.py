import json,subprocess,time,re,sys,os
OUT='/home/ubuntu/workspace/my-workspace/workspace/glossary/snapshots/search.jsonl'
words=[w.strip() for w in open(sys.argv[1],encoding='utf-8') if w.strip()]
done=set()
if os.path.exists(OUT):
    for l in open(OUT,encoding='utf-8'):
        try: done.add(json.loads(l)['word'])
        except: pass
def call(args):
    for i in range(3):
        r=subprocess.run(['wikipali',*args,'--json'],capture_output=True,text=True)
        time.sleep(2)
        if r.returncode==0 and r.stdout.strip():
            try: return json.loads(r.stdout)
            except: pass
        time.sleep(5)
    return None
def clean(h):
    h=re.sub(r'<mark>(.*?)</mark>',r'【\1】',h); h=re.sub(r'<[^>]+>','',h)
    return re.sub(r'\s+',' ',h).strip()
VAR=re.compile(r'\[([^\[\]]{1,80}?\((?:sī|syā|kaṃ|pī|ka|i|ma|aṭṭha|ṭī)\.[^\[\]]*?\))\]')
for w in words:
    if w in done: continue
    q=w.replace(' ','')
    rec={'word':w,'time':time.strftime('%Y-%m-%d %H:%M:%S')}
    f=call(['forms',q,'--limit','3'])
    cand=f or []
    pick=next((c for c in cand if c.get('base','').lower()==q.lower()),cand[0] if cand else None)
    rec['forms_base']=pick.get('base') if pick else None
    P=q.lower()[:max(2,len(q)-2)]
    FF=[x for x in (pick or {}).get('forms',[]) if x['word'].lower().startswith(P)][:40]
    fs=[x['word'] for x in FF]
    rec['forms']=[(x['word'],x['count']) for x in FF]
    rec['search']={}
    if fs:
        for tag in ['sutta','vinaya','abhidhamma']:
            s=call(['search',','.join(fs),'--tags',tag,'--limit','6','--width','260'])
            if s is None: rec['search'][tag]=None; continue
            rows=[{'coord':f"{r['book']}-{r['paragraph']}",'title':r.get('paliTitle',''),
                   'book':(r.get('path') or [{}])[0].get('title',''),'text':clean(r.get('highlight',''))} for r in s.get('rows',[])]
            rec['search'][tag]={'count':s.get('count',0),'rows':rows}
    txt=' '.join(r['text'] for v in rec['search'].values() if v for r in v['rows'])
    rec['variants']=sorted(set(VAR.findall(txt)))
    with open(OUT,'a',encoding='utf-8') as o: o.write(json.dumps(rec,ensure_ascii=False)+'\n')
    print(w,flush=True)
