#!/usr/bin/env python3
# usage (run inside enc_work/<word>/): fin.py draft.md outname.md [--write] [--allow w@tag,...]
import json,re,glob,unicodedata,sys,os
N=lambda s:unicodedata.normalize('NFC',s)
G='/home/ubuntu/workspace/my-workspace/workspace/glossary'
draft,outname=sys.argv[1],sys.argv[2]
allow=set()
if '--allow' in sys.argv: allow=set(N(sys.argv[sys.argv.index('--allow')+1]).split(','))
P=json.load(open('paras.json'))
TP={}
for f in glob.glob('*.json'):
    try:d=json.load(open(f))
    except: continue
    if isinstance(d,dict) and 'rows' in d:
        for r in d['rows']:
            if r.get('path'): TP[(r['book'],r['paragraph'])]=r['path'][0]['title']
B=json.load(open(G+'/tools/books.json'))
BT={N(e['title']) for e in B}
def title(b,p):
    if (b,p) in TP: return TP[(b,p)]
    cand=sorted([e for e in B if e['book']==b and e['paragraph']<=p],key=lambda e:e['paragraph'])
    return cand[-1]['title']
t=N(open(draft).read())
def norm(s):
    s=N(s); s=re.sub(r'\[[^\]]*\]',' ',s); s=re.sub(r'\([^)]*\)',' ',s); s=re.sub(r'[MVPT]\d+\.\d+','',s)
    s=s.lower(); s=re.sub(r"[^a-zāīūṅñṭḍṇḷṃ]+",' ',s); return ' '.join(s.split())
err=[];used=set()
fm,body=t.split('---\n',2)[1:]
pos=0;nq=0
for m in re.finditer(r'\{\{p\|(\d+)-(\d+)\}\}',body):
    seg=body[pos:m.start()]; pos=m.end(); k=f'{m.group(1)}-{m.group(2)}'; used.add(k)
    if k not in P: err.append('no para '+k); continue
    src=norm(P[k])
    for q in re.findall(r'“\*([^*]+)\*”',seg):
        nq+=1
        for part in re.split(r'…+',q):
            if norm(part) and norm(part) not in src: err.append(f'QUOTE MISMATCH {k}: {part[:80]}')
tail=body[pos:]
if re.search(r'“\*([^*]+)\*”',tail): err.append('quote without citation at end')
for l in body.split('\n'):
    if l.strip() and not l.startswith(('#','{{','- ','本词条')) and '{{p|' not in l: err.append('NO CITE LINE: '+l[:50])
if not body.startswith('{{ai}}\n') or body.startswith('{{ai}}\n\n'): err.append('ai header')
for k in ('word','meaning','summary','quality','content_type'):
    if not re.search(rf'^{k}: \S',fm,re.M): err.append('fm '+k)
def ex(m):
    b,p=int(m.group(1)),int(m.group(2)); return '{{para|id=%d-%d|title=%s %d|style=reference}}'%(b,p,title(b,p),p)
out=re.sub(r'\{\{p\|(\d+)-(\d+)\}\}',ex,t)
M={}
for l in open(G+'/master-terms.md',encoding='utf-8'):
    if re.match(r'^\| \d+ \|',l):
        c=[x.strip() for x in l.strip().strip('|').split('|')]; M.setdefault(N(c[1]),[]).append((c[3],c[4]))
bad={}
for w in sorted(set(re.findall(r'\[\[([^\]]+)\]\]',out))):
    if w in allow: continue
    h,_,tag=w.partition('@')
    if h in BT and not tag: continue
    if h not in M: bad[w]='无词头'; continue
    rows=M[h]; terms=[x for x,r in rows if x!='非术语']
    if any(r for x,r in rows) and not terms==[x for x,r in rows if not r and x!='非术语']: bad[w]='重定向'
    if tag and tag not in terms: bad[w]='无tag:'+'/'.join(terms)
    elif not tag and len(terms)>1 and '' not in terms: bad[w]='需tag:'+'/'.join(terms)
    elif tag and len(terms)<2: bad[w]='不需tag'
    elif not terms: bad[w]='非术语词'
print(f'{draft}: quotes {nq}, cites {len(used)}, ERR {len(err)}'); [print('  ',e) for e in err]
if bad: print('  MARKS?',bad)
if '--write' in sys.argv:
    if err or bad: print('  NOT WRITTEN'); sys.exit(1)
    open(G+'/encyclopedia/'+outname,'w').write(out); print('  written',outname)
