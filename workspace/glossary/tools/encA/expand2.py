import json,re,sys,unicodedata
# usage: expand.py <word> <draft.md> <out.md>
w,src,dst=sys.argv[1:4]
books=json.load(open('books.json'))
T=json.load(open(f'{w}/texts.json'))
def title(bk,p):
    c=[e for e in books if e['book']==bk and e['paragraph']<=p]
    c.sort(key=lambda e:e['paragraph']); return c[-1]['title'], c[-1]['related_name']
s=open(src).read()
def norm(x):
    x=x.lower(); x=re.sub(r"[^a-zāīūṃṅñṭḍṇḷ]+"," ",x); return ' '.join(x.split())
errs=[]; used=[]
# check quotes: each *...* quote before the next {{p|...}}
body=s.split('\n---\n',1)[1]
parts=re.split(r'(\{\{p\|\d+-\d+\}\})',body.replace('**',''))
for i in range(1,len(parts),2):
    k=parts[i][4:-2]; seg_txt=parts[i-1]
    for q in re.findall(r'\*([^*\n]+)\*',seg_txt):
        if k not in T: errs.append(f'NOFETCH {k}'); continue
        t=norm(T[k])
        for seg in re.split(r'…|\.\.\.',q):
            n=norm(seg)
            if n and n not in t: errs.append(f'MISMATCH {k}: {seg[:80]}')
for k in re.findall(r'\{\{p\|(\d+-\d+)\}\}',s):
    if k not in T: errs.append(f'NOFETCH {k}')
    used.append(k)
def rep(m):
    b,p=map(int,m.group(1).split('-')); t,_=title(b,p)
    return '{{para|id=%d-%d|title=%s %d|style=reference}}'%(b,p,t,p)
out=re.sub(r'\{\{p\|(\d+-\d+)\}\}',rep,s)
open(dst,'w').write(out)
man=[]
for k in dict.fromkeys(used):
    b,p=map(int,k.split('-')); t,a=title(b,p)
    man.append({'book':b,'paragraph':p,'doc':t,'abbr':a,'pali':T[k] if k in T else None,'link':'{{para|id=%d-%d|title=%s %d|style=reference}}'%(b,p,t,p)})
json.dump(man,open(f'{w}/manifest.json','w'),ensure_ascii=False,indent=1)
for x in man: assert x['link'] in out
print('cites',len(re.findall(r'\{\{para\|',out)),'unique',len(man)); print('\n'.join(errs) or 'OK')
