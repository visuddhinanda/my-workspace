import json,re,sys,unicodedata
N=lambda s:unicodedata.normalize('NFC',s)
P=json.load(open('paras.json'))
B=json.load(open('../../books.json')); B=B if isinstance(B,list) else B['rows']
def title(b,p):
    c=sorted([e for e in B if e['book']==b and e['paragraph']<=p],key=lambda e:e['paragraph']); return c[-1]['title']
t=N(open('draft.md').read())
def norm(s):
    s=N(s); s=re.sub(r'\[[^\]]*\]',' ',s); s=re.sub(r'\([^)]*\)',' ',s); s=re.sub(r'[MVPT]\d+\.\d+','',s)
    s=s.lower(); s=re.sub(r"[^a-zāīūṅñṭḍṇḷṃ]+",' ',s); return ' '.join(s.split())
err=[];used=set()
body=t.split('---\n',2)[2]; pos=0; nq=0
for m in re.finditer(r'\{\{p\|(\d+)-(\d+)\}\}',body):
    seg=body[pos:m.start()]; pos=m.end(); k=f'{m.group(1)}-{m.group(2)}'; used.add(k)
    if k not in P: err.append('no para '+k); continue
    src=norm(P[k])
    for q in re.findall(r'“\*([^*]+)\*”',seg):
        nq+=1
        for part in re.split(r'…+',q):
            if norm(part) and norm(part) not in src: err.append(f'QUOTE MISMATCH {k}: {part[:80]}')
stray=re.findall(r'\*[^*]{3,}\*',re.sub(r'“\*[^*]+\*”','',body))
out=re.sub(r'\{\{p\|(\d+)-(\d+)\}\}',lambda m:'{{para|id=%s-%s|title=%s %s|style=reference}}'%(m.group(1),m.group(2),title(int(m.group(1)),int(m.group(2))),m.group(2)),t)
M={}
for l in open('../../../master-terms.md',encoding='utf-8'):
    if re.match(r'^\| \d+ \|',l):
        c=[x.strip() for x in l.strip().strip('|').split('|')]; M.setdefault(N(c[1]),[]).append(c[3])
BK={e['title'] for e in B}|{'saddanīti'}
bad={}
for w in set(re.findall(r'\[\[([^\]]+)\]\]',out)):
    h,_,tag=w.partition('@')
    if h in BK and not tag: continue
    if h not in M: bad[w]='无词头'; continue
    terms=[x for x in M[h] if x!='非术语']
    if not terms: bad[w]='仅非术语'
    elif tag and tag not in terms: bad[w]='无tag'
    elif not tag and '' not in terms and len(terms)>1: bad[w]='需tag:'+'/'.join(terms)
    elif tag and len(terms)<2: bad[w]='不需tag'
print('quotes',nq,'ERR',len(err)); [print(' ',e) for e in err]
print('stray italics',stray)
print('MARKS?',bad)
print('unused paras',sorted(set(P)-used))
if '--write' in sys.argv: open('../../../encyclopedia/santa.md','w').write(out); print('written')
