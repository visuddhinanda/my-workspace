import json,re,sys,collections,unicodedata
W='tools/enc4/work/sakka/'
by=collections.defaultdict(list)
for fn in ['texts.json','t2.json','t3.json','t4.json']:
    try: d=json.load(open(W+fn))
    except Exception: continue
    for r in d: by[f"{r['book']}-{r['paragraph']}"].append((r['word_start'],r['content']))
def norm(t):
    t=unicodedata.normalize('NFC',t)
    t=re.sub('<[^>]+>',' ',t)
    t=re.sub(r'\([^)]*\)',' ',t); t=re.sub(r'\[[^\]]*\]',' ',t)
    t=re.sub(r'[MVPT]\d+\.\d+',' ',t)
    t=t.lower()
    t=re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]+','',t)
    return t
full={k:norm(' '.join(c for _,c in sorted(v))) for k,v in by.items()}
bad=0
for f in sys.argv[1:]:
    s=open(f).read()
    for para in s.split('\n'):
        for m in re.finditer(r'\*([^*]+)\*',para):
            rest=para[m.end():]
            c=re.search(r'para\|id=(\d+-\d+)',rest)
            if not c: print('NOCITE',m.group(1)[:50]); bad+=1; continue
            k=c.group(1)
            if k not in full: print('NOTEXT',k); bad+=1; continue
            for seg in re.split(r'…|\.\.\.',m.group(1)):
                if norm(seg) and norm(seg) not in full[k]:
                    print('MISS',k,seg[:80]); bad+=1
print('quotes bad',bad)
