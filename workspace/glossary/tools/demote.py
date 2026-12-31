import sys,glob
# word: (term_tag, nonterm_zh)
D = {l.split('\t')[0]:l.rstrip('\n').split('\t')[1:] for l in open(sys.argv[2],encoding='utf-8') if l.strip()}
d=sys.argv[1]; hit=set()
for f in sorted(glob.glob(f'out/{d}/*.tsv')):
    out=[]
    for line in open(f,encoding='utf-8'):
        p=line.rstrip('\n').split('\t')
        if p[0] in D and p[1]=='1':
            tag,nz=D[p[0]]; hit.add(p[0])
            out.append('\t'.join([p[0],'3',tag,p[3],p[4]])+'\n')
            out.append('\t'.join([p[0],'3','非术语',nz,f'泛指{nz}时不是术语。'])+'\n')
        else: out.append(line)
    open(f,'w',encoding='utf-8').write(''.join(out))
print(len(hit), set(D)-hit)
