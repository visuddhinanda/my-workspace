import csv,json,re,collections,os
D='/home/ubuntu/workspace/clove/dict_text/'
wp=collections.defaultdict(list)
for x in json.load(open('terms_all.json')):
    if x['meaning'] and x['meaning'] not in wp[x['word'].lower()]:
        wp[x['word'].lower()].append(x['meaning'])
def clean(s):
    s=re.sub(r'<[^>]+>',' ',s); s=re.sub(r'\s+',' ',s)
    return s
cfg={'abhi':('vi/abhi-terms-paper',90,250),'bud':('en/buddhist-paper',140,150),'pn':('en/proper-names-paper',110,250)}
for k,(d,L,N) in cfg.items():
    rows=list(csv.reader(open(D+d+'/index.csv',encoding='utf-8')))[1:]
    seen=set(); items=[]
    for r in rows:
        w=r[4].strip()
        if w.lower() in seen: continue
        seen.add(w.lower())
        note=clean(r[6]); note=note.split('：',1)[-1].strip()
        # count numbered senses for pn
        ns=len(re.findall(r'(?:^|\s)\d\.\s',clean(r[6]))) if k=='pn' else 0
        items.append(f"{w} | {note[:L]}{' [#'+str(ns)+']' if ns>1 else ''} | WP:{'/'.join(wp.get(w.lower().replace(' ',''),[]))[:30]}")
    os.makedirs(f'in/{k}',exist_ok=True); os.makedirs(f'out/{k}',exist_ok=True)
    for i in range(0,len(items),N):
        open(f'in/{k}/{i//N:03d}.txt','w').write('\n'.join(items[i:i+N])+'\n')
    print(k,len(items),(len(items)+N-1)//N)
