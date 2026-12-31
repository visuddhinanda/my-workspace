import json,sys,re,unicodedata
w=sys.argv[1]; src=sys.argv[2]; out=sys.argv[3]
P=json.load(open(f'enc_work/{w}/paras.json')); M=json.load(open(f'enc_work/{w}/meta.json'))
txt=open(src).read()
import glob
for g in glob.glob('enc_work/*/paras.json'):
    if g==f'enc_work/{w}/paras.json': continue
    P2=json.load(open(g)); M2=json.load(open(g.replace('paras.json','meta.json')))
    for k in set(re.findall(r'\{\{p\|(\d+-\d+)\}\}',txt)):
        if k not in M and k in M2: M[k]=M2[k]; P[k]=P2[k]
def norm(s):
    s=unicodedata.normalize('NFC',s)
    s=re.sub(r'[A-Z]\d+\.\d+','',s)
    s=re.sub(r'\([^)]*\)','',s); s=re.sub(r'\[[^\]]*\]','',s)
    s=s.lower()
    s=''.join(c if (c.isalpha()) else ' ' for c in s)
    return ' '.join(s.split())
bad=[]
# check quotes
tmpl=re.compile(r'\{\{p\|(\d+-\d+)\}\}')
for m in re.finditer(r'“\*(.+?)\*”',txt):
    q=m.group(1)
    rest=txt[m.end():]
    ids=[]
    t=tmpl.search(rest)
    if not t: bad.append(('NOTEMPLATE',q[:60])); continue
    # collect consecutive templates
    pos=t.start(); 
    for t2 in tmpl.finditer(rest,pos):
        if t2.start()!=pos: break
        ids.append(t2.group(1)); pos=t2.end()
    for seg in re.split(r'…+|\.\.\.',q):
        n=norm(seg)
        if not n: continue
        if not any(n in norm(P.get(i,'')) for i in ids):
            bad.append((ids,seg[:80]))
used=set(tmpl.findall(txt))
missing=[i for i in used if i not in M]
for i in missing: bad.append(('NOTINMANIFEST',i))
def link(i):
    b,p=i.split('-'); return '{{para|id=%s|title=%s %s|style=reference}}'%(i,M[i]['doc'],p)
if not bad:
    txt2=tmpl.sub(lambda m:link(m.group(1)),txt)
    open(out,'w').write(txt2)
    man=[dict(book=int(k.split('-')[0]),paragraph=int(k.split('-')[1]),**v,pali=P.get(k,''),link=link(k)) for k,v in M.items()]
    json.dump(man,open(f'enc_work/{w}/manifest.json','w'),ensure_ascii=False,indent=1)
    print('OK used',len(used),'of manifest',len(M))
else:
    for b in bad: print('BAD',b)
