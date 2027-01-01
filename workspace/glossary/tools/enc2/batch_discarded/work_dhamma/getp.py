#!/usr/bin/env python3
# usage: getp.py [-p N] coord...  coord = book-para or book-a..b ; merges into ./paras.json ; prints each para (first N chars, default 600)
import json,re,sys,subprocess,time,os
a=sys.argv[1:]; n=600
if a and a[0]=='-p': n=int(a[1]); a=a[2:]
co=[]
for c in a:
    b,p=c.split('-',1)
    if '..' in p:
        x,y=p.split('..'); co+= [f'{b}:{i}' for i in range(int(x),int(y)+1)]
    else: co.append(f'{b}:{p}')
P=json.load(open('paras.json')) if os.path.exists('paras.json') else {}
need=[c for c in co if c.replace(':','-') not in P]
if need:
    out=subprocess.run(['wikipali','get',*need,'--json'],capture_output=True,text=True); time.sleep(2)
    d=json.loads(out.stdout); rows=d['rows'] if isinstance(d,dict) else d
    tmp={}
    for r in sorted(rows,key=lambda r:(r['book'],r['paragraph'],r.get('word_start',0))):
        t=re.sub(r'<[^>]+>','',r['content']); k=f"{r['book']}-{r['paragraph']}"
        tmp.setdefault(k,[])
        if t not in tmp[k]: tmp[k].append(t)
    for k,v in tmp.items(): P[k]=' '.join(v)
    json.dump(P,open('paras.json','w'),ensure_ascii=False,indent=0)
for c in co:
    k=c.replace(':','-'); print(f'[{k}]',P.get(k,'<MISSING>')[:n]); print()
