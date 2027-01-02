import json,re,sys
paras=json.load(open('paras.json'))
B=json.load(open('../../books.json'))
def title(b,p):
    c=sorted([e for e in B if e['book']==b and e['paragraph']<=p],key=lambda e:e['paragraph'])
    return c[-1]['title']
def norm(s):
    s=re.sub(r'[MVPT]\d+\.\d+','',s)
    s=re.sub(r'\([^)]*\)|\[[^\]]*\]','',s)
    s=s.lower(); s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ…]+',' ',s)
    return re.sub(r' +',' ',s).strip()
rows={}
for l in open('../../../master-terms.md'):
    c=[x.strip() for x in l.split('|')]
    if len(c)>5 and c[1].isdigit(): rows.setdefault(c[2],[]).append(c[4])
for src,dst in zip(sys.argv[1::2],sys.argv[2::2]):
    txt=open(src).read(); bad=0; nq=0
    for m in re.finditer(r'“\*(.+?)\*”',txt,flags=re.S):
        q=m.group(1); nq+=1
        nxt=re.search(r'\{\{p\|(\d+-\d+)\}\}',txt[m.end():]); pid=nxt.group(1)
        s=norm(paras[pid])
        for part in re.split('…pe…|…',q):
            n=norm(part)
            if n and n not in s: bad+=1; print('MISS',pid,'|',part)
    body=txt.split('{{ai}}',1)[1]
    for line in body.split('\n'):
        if line.strip() and not line.startswith(('#','{{','- ','本')) and '{{p|' not in line: print('  NOCITE:',line[:60])
    used=re.findall(r'\{\{p\|(\d+-\d+)\}\}',txt)
    for u in set(used):
        if u not in paras: print('  NOT FETCHED',u); bad+=1
    out=re.sub(r'\{\{p\|(\d+)-(\d+)\}\}',lambda m:'{{para|id=%s-%s|title=%s %s|style=reference}}'%(m.group(1),m.group(2),title(int(m.group(1)),int(m.group(2))),m.group(2)),txt)
    for m in sorted(set(re.findall(r'\[\[([^\]]+)\]\]',out))):
        w,_,t=m.partition('@')
        if w=='nāma': continue
        if w not in rows: print('  mark not in master:',m)
        elif t and t not in rows[w]: print('  BAD TAG',m,rows[w])
        elif not t and '' not in rows[w]: print('  untagged, no empty row:',m,rows[w])
    print(src,'quotes',nq,'bad',bad,'cites',len(set(used)))
    if not bad: open(dst,'w').write(out)
