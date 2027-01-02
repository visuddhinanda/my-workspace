import json,re,sys
d=json.load(open(sys.argv[1]))
last=None
for r in d:
    t=re.sub(r'<[^>]+>','',r['content'])
    k=(r.get('book'),r.get('paragraph'))
    if k!=last: print('=====',*k); last=k
    print(t[:int(sys.argv[2]) if len(sys.argv)>2 else 1500])
