import json,re,sys,subprocess
paras=json.load(open('paras.json'))
T={74:'vibhaṅgapāḷi',77:'kathāvatthupāḷi',96:'dhammasaṅgaṇī-aṭṭhakathā',131:'papañcasūdanī',165:'majjhimanikāyapāḷi',164:'majjhimanikāyapāḷi',86:'tikanipātapāḷi',84:'ekakanipātapāḷi',82:'dasakanipātapāḷi',99:'manorathapūraṇī',217:'vinayapitaka',215:'vinayapitaka',142:'samantapāsādikā',140:'samantapāsādikā',104:'sumaṅgalavilāsinī',149:'mahāniddesapāḷi',153:'nettippakaraṇapāḷi',118:'mahāniddesa-aṭṭhakathā',207:'kaṅkhāvitaraṇī',201:'uttaravinicchaya-ṭīkā',210:'vimativinodanī-ṭīkā',73:'dhammasaṅgaṇīpāḷi',180:'mohavicchedanī',98:'kathāvatthu-aṭṭhakathā',178:'abhidhammatthasaṅgaho'}
def norm(s):
    s=re.sub(r'\b[MVPT]\d+\.\d+','',s)
    s=re.sub(r'(?<=[a-zāīūṃṅñṭḍṇḷ])[MVPT]\d+\.\d+','',s)
    s=re.sub(r'\([^)]*\)|\[[^\]]*\]','',s)
    s=s.lower()
    s=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ…]+',' ',s)
    return re.sub(r' +',' ',s).strip()
txt=open('draft.md').read()
bad=0
# verify: each "*quote*" attributed to next {{p|id}}
for m in re.finditer(r'“\*(.+?)\*”',txt,flags=re.S):
    q=m.group(1); nxt=re.search(r'\{\{p\|(\d+-\d+)\}\}',txt[m.end():])
    pid=nxt.group(1)
    if pid not in paras: print('NOPARA',pid); bad+=1; continue
    src=norm(paras[pid])
    for part in re.split('…',q):
        n=norm(part)
        if n and n not in src:
            bad+=1; print('MISS',pid,'|',part)
used=set(re.findall(r'\{\{p\|(\d+-\d+)\}\}',txt))
for u in used:
    if u not in paras: print('NOT IN SET',u); bad+=1
def exp(m):
    b,p=m.group(1).split('-'); return '{{para|id=%s-%s|title=%s %s|style=reference}}'%(b,p,T[int(b)],p)
out=re.sub(r'\{\{p\|(\d+-\d+)\}\}',exp,txt)
# term marks check
terms=set()
import io
rows={}
for l in open('/home/ubuntu/workspace/my-workspace/workspace/glossary/master-terms.md'):
    c=[x.strip() for x in l.split('|')]
    if len(c)>5 and c[1].isdigit(): rows.setdefault(c[2],[]).append(c[4])
for m in set(re.findall(r'\[\[([^\]]+)\]\]',out)):
    w,_,t=m.partition('@')
    if w not in rows: print('MARK not in master:',m)
    elif t and t not in rows[w]: print('BAD TAG',m,rows[w])
    elif not t and '' not in rows[w]: print('untagged but no empty-tag row:',m,rows[w])
print('bad',bad,'cites',len(used))
if not bad and len(sys.argv)>1: open(sys.argv[1],'w').write(out); print('written')
