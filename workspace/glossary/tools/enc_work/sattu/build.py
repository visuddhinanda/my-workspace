import json,re,sys
paras=json.load(open('paras.json')); meta=json.load(open('meta.json'))
def norm(s):
    s=re.sub(r'(?<![A-Za-z])[MVPT]\d+\.\d+','',s)
    s=re.sub(r'(?<=[a-zāīūṃṅñṭḍṇḷ])[MVPT]\d+\.\d+','',s)
    s=re.sub(r'\([^)]*\)|\[[^\]]*\]','',s)
    s=s.lower(); s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ…]+',' ',s)
    return re.sub(r' +',' ',s).strip()
rows={}
for l in open('/home/ubuntu/workspace/my-workspace/workspace/glossary/master-terms.md'):
    c=[x.strip() for x in l.split('|')]
    if len(c)>5 and c[1].isdigit(): rows.setdefault(c[2],[]).append(c[4])
for src,dst in zip(sys.argv[1::2],sys.argv[2::2]):
    txt=open(src).read(); bad=0
    for m in re.finditer(r'“\*(.+?)\*”',txt,flags=re.S):
        q=m.group(1); nxt=re.search(r'\{\{p\|(\d+-\d+)\}\}',txt[m.end():]); pid=nxt.group(1)
        s=norm(paras[pid])
        for part in re.split('…pe…|…',q):
            n=norm(part)
            if n and n not in s: bad+=1; print('MISS',pid,'|',part)
    used=set(re.findall(r'\{\{p\|(\d+-\d+)\}\}',txt))
    out=re.sub(r'\{\{p\|(\d+)-(\d+)\}\}',lambda m:'{{para|id=%s-%s|title=%s %s|style=reference}}'%(m.group(1),m.group(2),meta[m.group(1)+'-'+m.group(2)]['doc'],m.group(2)),txt)
    for m in sorted(set(re.findall(r'\[\[([^\]]+)\]\]',out))):
        w,_,t=m.partition('@')
        if t=='消歧义': continue
        if w not in rows: print('  mark not in master:',m)
        elif t and t not in rows[w]: print('  BAD TAG',m,rows[w])
        elif not t and '' not in rows[w]: print('  untagged, no empty row:',m,rows[w])
    print(src,'bad',bad,'cites',len(used))
    if not bad: open(dst,'w').write(out)
