import json,re,sys
W='enc_work/catusamuṭṭhāna/'
rows=json.load(open(W+'all.json'))['rows']
title={f"{r['book']}-{r['paragraph']}":r['path'][0]['title'] for r in rows}
text=json.load(open(W+'text.json'))
def norm(s):
    s=re.sub(r'[MVPT]\d+\.\d+','',s)
    s=re.sub(r'\([^)]*\)','',s)
    s=s.lower()
    s=re.sub(r"[^a-zāīūṅñṭḍṇḷṃ]+",' ',s)
    return ' '.join(s.split())
bad=0; used=set()
for src,dst in [('d_vin.md','catusamuṭṭhāna.md'),('d_lun.md','catusamuṭṭhāna@论.md'),('d_dis.md','catusamuṭṭhāna@消歧义.md')]:
    s=open(W+src).read()
    body=s.split('---',2)[2]
    # verify quotes: each “*...*” belongs to next {{p|}}
    for m in re.finditer(r'“\*(.+?)\*”',body,flags=re.S):
        q=m.group(1)
        nx=re.search(r'\{\{p\|([\d-]+)\}\}',body[m.end():])
        if not nx: print('NO TEMPLATE',q[:40]); bad+=1; continue
        k=nx.group(1)
        if k not in text: print('OUTSIDE',k); bad+=1; continue
        t=norm(text[k])
        for seg in re.split(r'…+',q):
            if norm(seg) and norm(seg) not in t:
                print('MISMATCH',src,k,'|',seg); bad+=1
    for k in re.findall(r'\{\{p\|([\d-]+)\}\}',s):
        if k not in title: print('UNKNOWN',k); bad+=1
        used.add(k)
    if '“*' in s.split('---',2)[1]: print('quote in fm')
    s=re.sub(r'\{\{p\|([\d-]+)\}\}',lambda m:'{{para|id=%s|title=%s %s|style=reference}}'%(m.group(1),title[m.group(1)],m.group(1).split('-')[1]),s)
    # term marks check
    mt=open('../master-terms.md').read()
    for w in sorted(set(re.findall(r'\[\[([^\]]+)\]\]',s))):
        hw,_,tag=w.partition('@')
        if hw=='catusamuṭṭhāna': continue
        rs=re.findall(r'^\| \d+ \| %s \| (\d) \| ([^|]*) \|'%re.escape(hw),mt,flags=re.M)
        if not rs: print('MARK not in table',w); bad+=1
        elif tag and tag not in [t.strip() for _,t in rs]: print('MARK tag missing',w,rs); bad+=1
        elif not tag:
            terms=[t.strip() for _,t in rs if t.strip()!='非术语']
            if len(terms)>1 and '' not in terms: print('MARK ambiguous',w,rs)
    if not bad and len(sys.argv)>1: open('../encyclopedia/'+dst,'w').write(s)
print('bad',bad,'used',len(used),'unused',sorted(set(title)-used))
