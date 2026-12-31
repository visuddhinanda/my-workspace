import sys,glob,collections
f=sys.argv[1]
import subprocess; subprocess.run(['sed','-i','s/羯磨/甘马/g; s/比丘/比库/g; s/布萨/伍波萨他/g; s/优婆塞/近事男/g; s/优婆夷/近事女/g; s/提婆达多/天赐/g',f])
R=collections.OrderedDict(); notes=[]
for l in open(f,encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if p[0]=='ROW' and len(p)>=6: R.setdefault(p[1],[]).append([p[1],p[2],p[3],p[4],p[5]])
    elif p[0] in('VINAYA','VAR','ASK'): notes.append(l)
open('rev_notes.tsv','a',encoding='utf-8').writelines(notes)
hit=set()
for d in ['abhi','bud']:
    for fn in sorted(glob.glob(f'out/{d}/*.tsv')):
        out=[];done=set();ch=False
        for l in open(fn,encoding='utf-8'):
            w=l.split('\t')[0]
            if w in R:
                ch=True; hit.add(w)
                if w not in done: out+=['\t'.join(r)+'\n' for r in R[w]]; done.add(w)
                continue
            out.append(l)
        if ch: open(fn,'w',encoding='utf-8').write(''.join(out))
miss=[w for w in R if w not in hit]
print('applied',len(hit),'vinaya-only ROW',miss)
if miss: open('rev_notes.tsv','a',encoding='utf-8').writelines(f'VROW\t{w}\t'+' || '.join('/'.join(r[1:4]) for r in R[w])+'\n' for w in miss)
