import sys; sys.path.insert(0,'/home/ubuntu/workspace/my-workspace/workspace/glossary/tools'); from lib import *
w=sys.argv[1]; kw=sys.argv[2] if len(sys.argv)>2 else None; win=int(sys.argv[3]) if len(sys.argv)>3 else 700
P=paras(w)
order=open('/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/coords.txt').read().split('\n')
for line in order:
    if line.startswith(w+' '):
        cs=[tuple(map(int,c.split(':'))) for c in line.split()[1:]]
for c in cs:
    t=P.get(c,'<<MISSING>>'); ti,ab=bookinfo(*c)
    if kw and len(t)>win:
        i=t.lower().find(kw.lower())
        if i<0: i=0
        s=max(0,i-win//3); t=('…' if s>0 else '')+t[s:s+win]+'…'
    print(f"### {c[0]}-{c[1]} [{ti}] ({ab})\n{t}\n")
