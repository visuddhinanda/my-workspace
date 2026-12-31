import sys,glob
d=sys.argv[1]; rules={}
for l in open(f'val/{d}_rules.txt',encoding='utf-8'):
    if ':' not in l: continue
    v,ks=l.split(':',1)
    for k in ks.split():
        rules[k.replace('_',' ')]=v.strip()
out=[];used=set()
def rows():
    if d=='vinaya':
        t=False
        for l in open('/home/ubuntu/workspace/my-workspace/workspace/glossary/vinaya-terms.md',encoding='utf-8'):
            if l.startswith('| 巴利'): t=True; continue
            if t and l.startswith('| ') :
                p=[x.strip() for x in l.strip().strip('|').split('|')]
                yield [p[0],'',p[1]]
    else:
        for f in sorted(glob.glob(f'out/{d}/*.tsv')):
            for l in open(f,encoding='utf-8'):
                yield l.rstrip('\n').split('\t')
if True:
    for p in rows():
        if p[2]=='非术语': continue
        k=f'{p[0]}@{p[2]}'
        v=rules.get(k) or rules.get(p[0])
        if v: out.append(f'{p[0]}\t{p[2]}\t{v}\n'); used.add(k if k in rules else p[0])
open(f'val/{d}.tsv','w',encoding='utf-8').write(''.join(out))
print(d,len(out),'unused:',set(rules)-used)
