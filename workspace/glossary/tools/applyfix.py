import sys,glob,json,subprocess,re
d,fixf=sys.argv[1],sys.argv[2]
F={}
for l in open(fixf,encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if p[0]=='FIX' and len(p)>=4 and p[1]!=p[2]: F[p[1]]=p[2]
log=[]
if d=='vinaya':
    fn='/home/ubuntu/workspace/my-workspace/workspace/glossary/vinaya-terms.md'
    L=open(fn,encoding='utf-8').read().split('\n')
    existing=set(l.split('|')[2].strip() for l in L if re.match(r'^\| \d+ \|',l))
    out=[]
    for l in L:
        m=re.match(r'^(\| \d+ \| )([^|]+?)( \|.*)$',l)
        if m and m.group(2) in F:
            new=F[m.group(2)]
            if new in existing: log.append(('DUP',m.group(2),new)); out.append(l); continue
            l=m.group(1)+new+m.group(3); log.append(('OK',m.group(2),new))
        out.append(l)
    open(fn,'w',encoding='utf-8').write('\n'.join(out))
else:
    existing=set()
    for f in glob.glob(f'out/{d}/*.tsv'):
        for l in open(f,encoding='utf-8'): existing.add(l.split('\t')[0])
    done=set()
    for f in sorted(glob.glob(f'out/{d}/*.tsv')):
        L=open(f,encoding='utf-8').readlines(); ch=False
        for i,l in enumerate(L):
            w=l.split('\t',1)[0]
            if w in F:
                new=F[w]
                if new in existing and new not in F.values() or (new in existing and w not in done and new!=w and any(new==x.split('\t',1)[0] for x in L if x is not l) ):
                    pass
                if new in existing:
                    if (w,'DUP') not in done: log.append(('DUP',w,new)); done.add((w,'DUP'))
                    continue
                L[i]=new+'\t'+l.split('\t',1)[1]; ch=True
                if w not in done: log.append(('OK',w,new)); done.add(w)
        if ch: open(f,'w',encoding='utf-8').writelines(L)
    # value exceptions
    vf=f'val/{d}.tsv'
    try:
        V=open(vf,encoding='utf-8').readlines()
        V=[(F.get(x.split('\t',1)[0],x.split('\t',1)[0])+'\t'+x.split('\t',1)[1]) if '\t' in x else x for x in V]
        open(vf,'w',encoding='utf-8').writelines(V)
    except FileNotFoundError: pass
# freq for new headwords
news=[n for t,o,n in log if t=='OK']
if news:
    out=subprocess.run(['python3','spellchk.py',*news],capture_output=True,text=True).stdout
    with open('freq_local.jsonl','a',encoding='utf-8') as o:
        for l in out.splitlines():
            w,t,fs=l.split('\t'); o.write(json.dumps({'q':w,'total':int(t),'bold':0,'forms':len(fs.split(',')) if fs else 0},ensure_ascii=False)+'\n')
open(f'spellfix_applied_{d}.tsv','w',encoding='utf-8').write(''.join('\t'.join(x)+'\n' for x in log))
print(d,'OK',sum(1 for x in log if x[0]=='OK'),'DUP',sum(1 for x in log if x[0]=='DUP'))
