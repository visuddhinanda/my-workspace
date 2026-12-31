import json,re,sys
a,b=int(sys.argv[1]),int(sys.argv[2])
rows=[]
for l in open('final/common-terms.md',encoding='utf-8'):
    if l.startswith('| ') and not l.startswith('| 巴利'):
        p=[x.strip() for x in l.strip().strip('|').split('|')]; rows.append(p)
rows=rows[a:b]
snap={}
for fn in ['search.jsonl','search_pn.jsonl']:
    for l in open('/home/ubuntu/workspace/my-workspace/workspace/glossary/snapshots/'+fn,encoding='utf-8'):
        d=json.loads(l); snap[d['word'].lower()]=d
out=[]
for p in rows:
    w=p[0]; d=snap.get(w.lower())
    out.append(f'### {w}　{p[1]}｜{p[2]}　（来源 {p[5]}，词频 {p[4]}）')
    if d:
        for tag,v in d['search'].items():
            if not v: continue
            for r in v['rows'][:2]:
                t=r['text']; i=t.find('【'); i=0 if i<0 else max(0,i-40)
                out.append(f'  [{tag}] {r["book"]}: {t[i:i+110]}')
    out.append('')
open(f'strict_{a}_{b}.md','w',encoding='utf-8').write('\n'.join(out)); print(len(rows))
