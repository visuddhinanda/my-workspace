import json,re,sys
paras=json.load(open('paras.json'))
T={96:'dhammasaṅgaṇī-aṭṭhakathā',130:'papañcasūdanī',103:'sumaṅgalavilāsinī',16:'saddanītippakaraṇaṃ (dhātumālā)',64:'visuddhimagga',74:'vibhaṅgapāḷi',73:'dhammasaṅgaṇīpāḷi',180:'mohavicchedanī',166:'majjhimanikāyapāḷi',170:'saṃyuttanikāyapāḷi',168:'saṃyuttanikāyapāḷi',124:'itivuttaka-aṭṭhakathā',213:'vinayapitaka',214:'vinayapitaka',215:'vinayapitaka',216:'vinayapitaka',217:'vinayapitaka',94:'dīghanikāyapāḷi',148:'jātakapāḷi',205:'sāratthadīpanī-ṭīkā',188:'sādhuvilāsinī',67:'visuddhimagga-mahāṭīkā',155:'peṭakopadesapāḷi'}
def title(b,p):
    b=int(b);p=int(p)
    if b==207: return 'kaṅkhāvitaraṇī' if p>=1215 else 'pātimokkhapāḷi'
    return T[b]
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
    txt=open(src).read(); bad=0; nq=0
    for m in re.finditer(r'“\*(.+?)\*”',txt,flags=re.S):
        q=m.group(1); nq+=1
        nxt=re.search(r'\{\{p\|(\d+-\d+)\}\}',txt[m.end():]); pid=nxt.group(1)
        s=norm(paras[pid])
        for part in re.split('…pe…|…',q):
            n=norm(part)
            if n and n not in s: bad+=1; print('MISS',pid,'|',part)
    # every paragraph of body needs a citation
    body=txt.split('{{ai}}',1)[1]
    for line in body.split('\n'):
        if line.strip() and not line.startswith(('#','{{','- ','本')) and '{{p|' not in line: print('  NOCITE:',line[:60])
    used=set(re.findall(r'\{\{p\|(\d+-\d+)\}\}',txt))
    out=re.sub(r'\{\{p\|(\d+)-(\d+)\}\}',lambda m:'{{para|id=%s-%s|title=%s %s|style=reference}}'%(m.group(1),m.group(2),title(m.group(1),m.group(2)),m.group(2)),txt)
    for m in sorted(set(re.findall(r'\[\[([^\]]+)\]\]',out))):
        w,_,t=m.partition('@')
        if t=='消歧义': continue
        if w not in rows: print('  mark not in master:',m)
        elif t and t not in rows[w]: print('  BAD TAG',m,rows[w])
        elif not t and '' not in rows[w]: print('  untagged, no empty row:',m,rows[w])
    print(src,'quotes',nq,'bad',bad,'cites',len(used))
    if not bad: open(dst,'w').write(out)
