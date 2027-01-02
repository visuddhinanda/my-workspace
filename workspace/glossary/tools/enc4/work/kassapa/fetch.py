import json,re,sys,subprocess,os,time,collections
D=os.path.dirname(os.path.abspath(__file__)); F=D+'/texts.json'
db=json.load(open(F)) if os.path.exists(F) else {}
args=[c.replace(':','-') for c in sys.argv[1:]]
if args==['ALL']: args=[l.split('\t')[0] for l in open(D+'/hits.txt')]
need=[c for c in args if c not in db]
for i in range(0,len(need),25):
  chunk=need[i:i+25]
  out=subprocess.run(['wikipali','get',*[c.replace('-',':') for c in chunk],'--json'],capture_output=True,text=True)
  time.sleep(2)
  try: rows=json.loads(out.stdout)
  except Exception: print(out.stdout[:300],out.stderr[:300]); sys.exit(1)
  if isinstance(rows,dict): rows=rows.get('rows',[])
  g=collections.defaultdict(list)
  for r in rows: g[f"{r['book']}-{r['paragraph']}"].append((r.get('word_start',0),r.get('content','')))
  for k,v in g.items():
    t=' '.join(c for _,c in sorted(v))
    t=re.sub('<[^>]+>','',t); t=re.sub(r'\s+([.,;:?!’])',r'\1',t); t=re.sub(r'\s+',' ',t).strip()
    db[k]=t
  for c in chunk: db.setdefault(c,'<EMPTY>')
  json.dump(db,open(F,'w'),ensure_ascii=False,indent=0)
if sys.argv[1:]!=['ALL']:
  N=int(os.environ.get('N','900'))
  for c in args: print(c,'|',db.get(c,'')[:N]); print()
