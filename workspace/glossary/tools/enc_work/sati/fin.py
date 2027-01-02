import json,re,glob,unicodedata,sys
N=lambda s:unicodedata.normalize('NFC',s)
P=json.load(open('paras.json'))
T={};TP={}
for f in glob.glob('*.json'):
    try:d=json.load(open(f))
    except: continue
    if isinstance(d,dict) and 'rows' in d:
        for r in d['rows']:
            if 'path' in r:
                T.setdefault(r['book'],r['path'][0]['title']); TP[(r['book'],r['paragraph'])]=r['path'][0]['title']
T[214]='vinayapitaka'
t=N(open('draft.md').read())
def norm(s):
    s=N(s); s=re.sub(r'\[[^\]]*\]',' ',s); s=re.sub(r'\([^)]*\)',' ',s); s=re.sub(r'[MVPT]\d+\.\d+','',s)
    s=s.lower(); s=re.sub(r"[^a-zāīūṅñṭḍṇḷṃ]+",' ',s); return ' '.join(s.split())
err=[];used=set()
# quote check: each *...* followed (before next quote) by {{p|id}}
body=t.split('---\n',2)[2]
pos=0
for m in re.finditer(r'\{\{p\|(\d+)-(\d+)\}\}',body):
    seg=body[pos:m.start()]; pos=m.end(); k=f'{m.group(1)}-{m.group(2)}'; used.add(k)
    if k not in P: err.append('no para '+k); continue
    src=norm(P[k])
    for q in re.findall(r'“\*([^*]+)\*”',seg):
        for part in re.split(r'…+',q):
            if norm(part) and norm(part) not in src: err.append(f'QUOTE MISMATCH {k}: {part[:70]}')
# stray italics not in quotes

def ex(m):
    b,p=int(m.group(1)),int(m.group(2)); return '{{para|id=%d-%d|title=%s %d|style=reference}}'%(b,p,TP.get((b,p),T[b]),p)
out=re.sub(r'\{\{p\|(\d+)-(\d+)\}\}',ex,t)
# term marks
M={}
for l in open('../../../master-terms.md',encoding='utf-8'):
    if re.match(r'^\| \d+ \|',l):
        c=[x.strip() for x in l.strip().strip('|').split('|')]; M.setdefault(N(c[1]),set()).add(c[3])
bad={}
for w in set(re.findall(r'\[\[([^\]]+)\]\]',out)):
    h,_,tag=w.partition('@')
    if h not in M: bad[w]='无词头'
    elif tag and tag not in M[h]: bad[w]='无tag'
    elif not tag and len([x for x in M[h] if x!='非术语'])>1: bad[w]='需tag:'+'/'.join(M[h])
    elif tag and len([x for x in M[h] if x!='非术语'])<2: bad[w]='不需tag'
print('ERR',len(err)); [print(' ',e) for e in err]
print('MARKS?',bad)
print('unused paras',sorted(set(P)-used))
print('titles',sorted({ex(m) for m in re.finditer(r'\{\{p\|(\d+)-(\d+)\}\}',t)})[:0])
if '--write' in sys.argv: open('../../../encyclopedia/sati.md','w').write(out); print('written')
