import re,json,glob,csv,sys
S='/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/'
php=open('/home/ubuntu/workspace/mint/api-v13/app/Tools/CaseEnding.php',encoding='utf-8').read()
endpart,unionpart=php.split('public $union')
ending=[(m[0],m[1],float(m[2])) for m in re.findall(r"\['([^']*)',\s*'([^']*)',\s*'[^']*',\s*'[^']*',\s*([\d.]+)\]",endpart)]
union=[(m[0],m[1]) for m in re.findall(r"\['([^']*)',\s*'([^']*)',\s*'[^']*'\]",unionpart)]
print('endings',len(ending),'union',len(union),file=sys.stderr)
def cands(base,conf=0.2):
    out=[]
    seen=set()
    for e0,e1,c in ending:
        if c<conf: continue
        L=len(e0)
        if (base[-L:] if L else base)==e0:
            w=base[:len(base)-L]+e1
            if w not in seen: seen.add(w); out.append(w)
            for s0,s1 in union:
                if w[-len(s0):]==s0:
                    sw=w[:len(w)-len(s0)]+s1
                    if sw not in seen: seen.add(sw); out.append(sw)
    return out
words=[w.strip() for w in open(S+'allwords.txt',encoding='utf-8') if w.strip()]
q={w:w.replace(' ','') for w in words}
cmap={w:cands(qq) for w,qq in q.items()}
need=set(x for v in cmap.values() for x in v)
idx={}
for f in glob.glob('/home/ubuntu/workspace/clove/pali_word/index/*.csv'):
    for r in csv.reader(open(f,encoding='utf-8')):
        if len(r)>5 and r[1] in need:
            idx[r[1]]=(int(r[3]),int(r[5]))
with open(S+'freq_local.jsonl','w',encoding='utf-8') as o:
    for w in words:
        forms=[x for x in cmap[w] if x in idx]
        o.write(json.dumps({'q':w,'total':sum(idx[x][0] for x in forms),'bold':sum(idx[x][1] for x in forms),'forms':len(forms)},ensure_ascii=False)+'\n')
print('done',len(words),file=sys.stderr)
