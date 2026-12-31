import sys,re
for f in sys.argv[1:]:
    L=open(f,encoding='utf-8').read().split('\n'); out=[]; n=0; intab=False
    for l in L:
        if l.startswith('| 巴利 |'): out.append('| 序号 '+l); intab=True; continue
        if intab and re.match(r'^\|[-|]+\|$',l): out.append('|---'+l); continue
        if intab and l.startswith('| '): n+=1; out.append(f'| {n} '+l); continue
        intab=False if not l.startswith('|') else intab
        l=l.replace("grep -iE '^\\| (","grep -iE '^\\| [0-9]+ \\| (").replace('在第 1 列查找','在「巴利」列（第 2 列）查找')
        out.append(l)
    open(f,'w',encoding='utf-8').write('\n'.join(out)); print(f,n)
