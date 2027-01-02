import json,re,sys
T=json.load(open('texts.json'))
def norm(s):
    s=re.sub(r'[A-Z]\d\.\d+','',s)
    s=re.sub(r'\s+([,.;?!:’)])',r'\1',s)
    s=re.sub(r'([‘(])\s+',r'\1',s)
    s=s.replace('‘‘','“').replace('’’','”')
    s=re.sub(r'\s*\([^)]*\d[^)]*\)','',s)
    for c in '‘’“”': s=s.replace(c,"'")
    s=s.replace("''","'")
    s=re.sub(r"' +","'",s); s=re.sub(r" +'","'",s)
    s=re.sub(r'n ti\b','nti',s)
    s=re.sub(r'\s+',' ',s)
    return s.strip()
N={k:norm(v) for k,v in T.items()}
bad=0
for f in sys.argv[1:]:
    md=open(f).read()
    for para in md.split('\n'):
        ids=re.findall(r'id=(\d+-\d+)',para)
        for q in re.findall(r'\*([^*]+)\*',para):
            qq=norm(q.replace('“','‘‘').replace('”','’’'))
            if not any(qq in N.get(i,'') for i in ids):
                bad+=1; print('NOTFOUND',f,ids,q[:90])
print('bad',bad)
