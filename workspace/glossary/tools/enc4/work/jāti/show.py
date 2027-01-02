import json,re,sys
d=json.load(open(sys.argv[1]))
rows=d if isinstance(d,list) else d.get('rows',d.get('data',d))
lim=int(sys.argv[2]) if len(sys.argv)>2 else 3000
cur=None;buf=''
for r in rows:
    k=(r.get('book'),r.get('paragraph'))
    if k!=cur:
        if cur: print(cur,buf[:lim]);print()
        cur=k;buf=''
    buf+=re.sub('<[^>]+>','',r['content'])+' '
print(cur,buf[:lim])
