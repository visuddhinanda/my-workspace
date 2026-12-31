import json,re,sys
sys.path.insert(0,'/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/encA');from cn import name
W=sys.argv[1]; rx=sys.argv[2]; a=int(sys.argv[3]); b=int(sys.argv[4]); only=sys.argv[5] if len(sys.argv)>5 else 'both'
D='/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/enc_work/'+W
T=json.load(open(D+'/texts.json'));S=json.load(open(D+'/search.json'))
bs={(r['book'],r['paragraph']) for r in S['bold']}
seen=set()
rows=S['bold']+([] if only=='bold' else S['all'])
for r in rows:
    k=f"{r['book']}-{r['paragraph']}"
    if k in seen: continue
    seen.add(k); t=T.get(k,'')
    m=re.search(rx,t,re.I); i=m.start() if m else 0
    print(('B ' if (r['book'],r['paragraph']) in bs else '  ')+k,name(r['book'],r['paragraph']),(r['paliTitle'] or '')[:28],'|',t[max(0,i-a):i+b])
