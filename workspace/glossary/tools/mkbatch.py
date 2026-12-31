import json,glob,sys
SN='/home/ubuntu/workspace/my-workspace/workspace/glossary/snapshots/search.jsonl'
a,b=int(sys.argv[1]),int(sys.argv[2])
words=[w.strip() for w in open('verify_words.txt',encoding='utf-8') if w.strip()][a:b]
snap={}
for l in open(SN,encoding='utf-8'):
    d=json.loads(l); snap[d['word']]=d
cur={}
for d,nm in [('abhi','论'),('bud','佛学')]:
    for f in sorted(glob.glob(f'out/{d}/*.tsv')):
        for l in open(f,encoding='utf-8'):
            p=l.rstrip('\n').split('\t'); cur.setdefault(p[0],[]).append(f'[{nm}] 类{p[1]} tag={p[2] or "-"} {p[3]}｜{p[4]}')
t=False
for l in open('/home/ubuntu/workspace/my-workspace/workspace/glossary/vinaya-terms.md',encoding='utf-8'):
    if l.startswith('| 序号 | 巴利'): t=True; continue
    if t and l.startswith('| ') and not l.startswith('|---'):
        p=[x.strip() for x in l.strip().strip('|').split('|')]
        cur.setdefault(p[1],[]).append(f'[律] tag={p[2] or "-"} 重定向={p[3] or "-"} {p[4]}｜{p[5][:60]}')
out=[]
for w in words:
    if w not in snap: continue
    d=snap[w]
    out.append(f'### {w}')
    out += ['现行: '+x for x in cur.get(w,[])]
    out.append('词形: '+', '.join(f'{x}({c})' for x,c in d['forms'][:8]))
    if d['variants']: out.append('异读: '+' ; '.join(d['variants']))
    for tag,v in d['search'].items():
        if not v: continue
        out.append(f'-- {tag} 共{v["count"]}处')
        for r in v['rows'][:4]:
            t=r['text']; i=t.find('【'); i=0 if i<0 else max(0,i-60)
            out.append(f'  {r["coord"]} {r["book"]}: {t[i:i+150]}')
    out.append('')
open(f'batch_{a}_{b}.md','w',encoding='utf-8').write('\n'.join(out))
print(len([w for w in words if w in snap]))
