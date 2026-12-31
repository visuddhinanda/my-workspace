import json,glob,sys
SN='/home/ubuntu/workspace/my-workspace/workspace/glossary/snapshots/search_pn.jsonl'
a,b=int(sys.argv[1]),int(sys.argv[2])
words=[w.strip() for w in open('verify_pn.txt',encoding='utf-8') if w.strip()][a:b]
snap={}
for l in open(SN,encoding='utf-8'):
    d=json.loads(l); snap[d['word']]=d
cur={}
for f in sorted(glob.glob('out/pn/*.tsv')):
    for l in open(f,encoding='utf-8'):
        p=l.rstrip('\n').split('\t'); cur.setdefault(p[0],[]).append(f'类{p[1]} tag={p[2] or "-"} {p[3]}｜{p[4]}')
out=[];n=0
for w in words:
    if w not in snap or w not in cur: continue
    d=snap[w]; v=d['search'].get('all')
    if not v or not v['count']: continue
    n+=1
    out.append(f'### {w}')
    out += ['现行: '+x for x in cur.get(w,[])]
    out.append('词形: '+', '.join(f'{x}({c})' for x,c in d['forms'][:8]))
    out.append(f'-- 共{v["count"]}处')
    for r in v['rows'][:5]:
        t=r['text']; i=t.find('【'); i=0 if i<0 else max(0,i-45)
        out.append(f'  {r["coord"]} {r["book"]}: {t[i:i+120]}')
    out.append('')
open(f'pnbatch_{a}_{b}.md','w',encoding='utf-8').write('\n'.join(out)); print(n)
