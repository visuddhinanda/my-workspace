# usage: python3 g.py book:para ...  -> fetch (one call), save to txt/<b>-<p>.txt, print
import json,re,sys,subprocess,time,os
os.makedirs('txt',exist_ok=True)
need=[a for a in sys.argv[1:] if not os.path.exists('txt/'+a.replace(':','-')+'.txt')]
if need:
  out=subprocess.run(['wikipali','get','--json',*need],capture_output=True,text=True).stdout
  time.sleep(2)
  d=json.loads(out); rows=d if isinstance(d,list) else d.get('rows') or d.get('data') or []
  by={}
  for r in rows:
    k=f"{r['book']}-{r.get('paragraph',r.get('para'))}"
    by.setdefault(k,[]).append(re.sub(r'<[^>]+>','',r.get('content') or ''))
  for k,v in by.items(): open('txt/'+k+'.txt','w').write('\n'.join(v))
W=int(os.environ.get('W','100000'))
for a in sys.argv[1:]:
  f='txt/'+a.replace(':','-')+'.txt'
  print('=====',a); print(open(f).read()[:W] if os.path.exists(f) else 'MISSING')
