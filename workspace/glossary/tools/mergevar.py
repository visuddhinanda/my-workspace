import glob,collections,re
import sys
dec=[l.rstrip('\n').split('\t') for l in open(sys.argv[1] if len(sys.argv)>1 else 'variant_decisions.tsv',encoding='utf-8') if l.startswith('SAME')]
tab={}
for d in ['abhi','bud','pn']:
    tab[d]={f:[l.rstrip('\n').split('\t') for l in open(f,encoding='utf-8')] for f in sorted(glob.glob(f'out/{d}/*.tsv'))}
def words(d): return set(p[0] for R in tab[d].values() for p in R)
vin=open('/home/ubuntu/workspace/my-workspace/workspace/glossary/vinaya-terms.md',encoding='utf-8').read()
vw=set(re.findall(r'^\| \d+ \| ([^|]+?) \|',vin,re.M))
log=[];vlog=[]
for p in dec:
    main=p[1].strip(); vars_=[v.strip() for v in p[2].split(',') if v.strip() and v.strip()!=main]
    for d in tab:
        W=words(d)
        for v in vars_:
            if v not in W: continue
            if main in W:
                for f,R in tab[d].items(): tab[d][f]=[r for r in R if r[0]!=v]
                log.append((d,v,main,'drop+redirect'))
            else:
                for f,R in tab[d].items():
                    for r in R:
                        if r[0]==v: r[0]=main
                log.append((d,v,main,'rename+redirect')); W.add(main)
            open(f'redirects_{d}.tsv','a',encoding='utf-8').write(f'{v}\t{main}\n')
    for v in vars_:
        if v in vw: vlog.append((v,main))
for d in tab:
    for f,R in tab[d].items(): open(f,'w',encoding='utf-8').write(''.join('\t'.join(r)+'\n' for r in R))
print(len(log)); print(collections.Counter(x[0] for x in log)); print('vinaya involved',vlog)
open('variant_applied.tsv','w').write(''.join('\t'.join(x)+'\n' for x in log))
