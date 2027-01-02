import json,re,glob,sys,unicodedata
books=json.load(open('books.json')); books=books if isinstance(books,list) else books['rows']
def title(bk,pa):
    c=[e for e in books if e['book']==bk and e['paragraph']<=pa]; c.sort(key=lambda e:e['paragraph']); return c[-1]['title'], c[-1]['related_name']
paras={}
for f in glob.glob('g_*.json'):
    d=json.load(open(f)); rows=d if isinstance(d,list) else d.get('rows',[])
    for r in rows:
        paras.setdefault((r['book'],r['paragraph']),[]).append(re.sub('<[^>]+>','',r['content']))
def norm(s):
    s=re.sub(r'[MVPT]\d+\.\d+','',s); s=re.sub(r'\([^)]*\)','',s); s=re.sub(r'\[[^\]]*\]','',s)
    s=s.lower(); s=''.join(ch if ch.isalpha() else ' ' for ch in s); return ' '.join(s.split())
manifest=[]; bad=0
for f in sorted(glob.glob('draft/*.md')):
    s=open(f).read()
    used=[]
    def rep(m):
        bk,pa=map(int,m.group(1).split('-'))
        if (bk,pa) not in paras: print('NOT FETCHED',f,bk,pa); 
        t,_=title(bk,pa); used.append((bk,pa,t)); return '{{para|id=%d-%d|title=%s %d|style=reference}}'%(bk,pa,t,pa)
    # check quotes: each *...* quote belongs to next {{p|}}
    for m in re.finditer(r'\*([^*]+)\*(.*?)\{\{p\|(\d+-\d+)\}\}',s,re.S):
        q=m.group(1); bk,pa=map(int,m.group(3).split('-'))
        # quote may belong to any of following chained templates; check against that para
        src=norm(' '.join(paras.get((bk,pa),[])))
        for seg in re.split(r'…|\.\.\.',q):
            n=norm(seg)
            if n and n not in src:
                # try other paragraphs chained right after
                print('MISMATCH',f,bk,pa,'|',seg[:80]); bad+=1
    out=re.sub(r'\{\{p\|(\d+-\d+)\}\}',rep,s)
    out=out.replace('{{ref}}','{{ref}}',1)
    name=f.split('/')[-1]
    open('../../../encyclopedia/'+name,'w').write(out)
    for bk,pa,t in used: manifest.append({'file':name,'book':bk,'paragraph':pa,'doc':t,'pali':' '.join(paras.get((bk,pa),[])),'link':'{{para|id=%d-%d|title=%s %d|style=reference}}'%(bk,pa,t,pa)})
json.dump(manifest,open('manifest.json','w'),ensure_ascii=False,indent=1)
print('mismatches',bad,'cites',len(manifest))
for name in {m['file'] for m in manifest}:
    txt=open('../../../encyclopedia/'+name).read()
    print(name, 'links', len({m['link'] for m in manifest if m['file']==name}), 'residual p:', txt.count('{{p|'))
