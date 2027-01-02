import json,re,collections
d=json.load(open('paras.json'));rows=d if isinstance(d,list) else d.get('rows') or d.get('data')
chs=collections.Counter(str(r['channel'])[:80] for r in rows);print(chs.most_common(5))
by=collections.defaultdict(list)
for r in rows: by[(r['book'],r['paragraph'])].append(r)
out={}
for k,v in by.items():
    v.sort(key=lambda r:r['word_start'])
    t=' '.join(re.sub('<[^>]+>','',r['content']) for r in v)
    out[f'{k[0]}-{k[1]}']=t
json.dump(out,open('text.json','w'),ensure_ascii=False,indent=0)
print(len(out))
