import sys,glob,collections,subprocess
f=sys.argv[1]
subprocess.run(['sed','-i','s/羯磨/甘马/g; s/比丘/比库/g; s/布萨/伍波萨他/g; s/优婆塞/近事男/g; s/优婆夷/近事女/g; s/提婆达多/天赐/g',f])
R=collections.OrderedDict(); V=[]
for l in open(f,encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if p[0]=='ROW' and len(p)>=6: R.setdefault(p[1],[]).append(p[1:6])
    elif p[0] in ('COMMON','CAND'): V.append(f"{p[1]}\t{p[0]}\t{p[2] if len(p)>2 else ''}\n")
open('pn_verdict.tsv','a',encoding='utf-8').writelines(V)
hit=set()
for fn in sorted(glob.glob('out/pn/*.tsv'))+sorted(glob.glob('out/bud/*.tsv'))+sorted(glob.glob('out/abhi/*.tsv')):
    out=[];done=set();ch=False
    for l in open(fn,encoding='utf-8'):
        w=l.split('\t')[0]
        if w in R:
            ch=True;hit.add(w)
            if w not in done: out+=['\t'.join(r)+'\n' for r in R[w]]; done.add(w)
            continue
        out.append(l)
    if ch: open(fn,'w',encoding='utf-8').write(''.join(out))
print('verdicts',len(V),'row-changed',len(hit),'missing',[w for w in R if w not in hit])
