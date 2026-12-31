import sys,glob
d=sys.argv[1]
D=set(l.split('\t')[1] for l in open(f'spellfix_applied_{d}.tsv',encoding='utf-8') if l.startswith('DUP'))
n=0
for f in glob.glob(f'out/{d}/*.tsv'):
    L=open(f,encoding='utf-8').readlines(); K=[l for l in L if l.split('\t',1)[0] not in D]
    if len(K)!=len(L): n+=len(L)-len(K); open(f,'w',encoding='utf-8').writelines(K)
print(d,'dropped rows',n,'words',len(D))
