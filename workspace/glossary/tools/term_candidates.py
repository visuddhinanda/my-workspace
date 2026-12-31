#!/usr/bin/env python3
"""为一篇百科生成术语候选清单：取出全部 {{para}} 引文的巴利原文，用反查表 term_forms.tsv 匹配术语。
用法：python3 term_candidates.py <词条.md> [--cache 目录]
巴利原文经 wikipali get 一次取多段（每次最多 20 段，调用后 sleep 2），缓存到 --cache（默认 tools/para_cache/）。
输出 markdown 到 stdout：精确命中 / 去附语命中 / 复合词命中，各附出处段。"""
import os,re,sys,json,subprocess,time,collections,unicodedata
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pali_forms import norm
D=os.path.dirname(os.path.abspath(__file__)); G=os.path.dirname(D)
args=sys.argv[1:]; md=args[0]
cache=args[args.index('--cache')+1] if '--cache' in args else D+'/para_cache'
os.makedirs(cache,exist_ok=True)
text=open(md,encoding='utf-8').read()
ids=sorted(set(re.findall(r'\{\{para\|id=(\d+)-(\d+)',text)),key=lambda x:(int(x[0]),int(x[1])))
need=[f'{b}:{p}' for b,p in ids if not os.path.exists(f'{cache}/{b}-{p}.txt')]
for i in range(0,len(need),20):
    out=subprocess.run(['wikipali','get','--json',*need[i:i+20]],capture_output=True,text=True).stdout
    time.sleep(2)
    try: data=json.loads(out)
    except Exception: sys.exit('get 失败：'+out[:300])
    rows=data if isinstance(data,list) else data.get('rows') or data.get('data') or []
    by=collections.defaultdict(list)
    for r in rows:
        b=r.get('book'); p=r.get('paragraph',r.get('para')); t=r.get('content') or r.get('text') or ''
        if b is not None: by[(b,p)].append(t)
    for (b,p),ts in by.items(): open(f'{cache}/{b}-{p}.txt','w',encoding='utf-8').write('\n'.join(ts))
# 反查表
F=collections.defaultdict(list)
for l in open(D+'/term_forms.tsv',encoding='utf-8'):
    if l.startswith('#'): continue
    f,m,c,t,n=l.rstrip('\n').split('\t'); F[f].append((m,c,t))
# 主词头信息
info=collections.defaultdict(list)
for l in open(G+'/master-terms.md',encoding='utf-8'):
    if not re.match(r'^\| \d+ \|',l): continue
    p=[x.strip() for x in l.strip().strip('|').split('|')]
    if not p[4] and p[2] not in ('','0') and p[3]!='非术语': info[norm(p[1])].append((p[3],p[5],p[6]))
TH={m for v in F.values() for m,_,_ in v}
stems={}
for m in TH:
    s=re.sub(r'[aāiīuūo]$|aṃ$','',m)
    if len(s)>=4: stems.setdefault(s,m)
from pali_forms import load_index
WORDS=None
SL=sorted({len(s) for s in stems},reverse=True)
ENC=['ti','pi','ca','va','eva','hi','api','iti']
def strip(w):
    for e in ENC:
        if w.endswith(e) and len(w)>len(e)+2:
            yield w[:-len(e)]
            if w[:-len(e)].endswith(('ā','ī','ū')): yield w[:-len(e)-1]+{'ā':'a','ī':'i','ū':'u'}[w[-len(e)-1]]
_toks=set()
for b,p in ids:
    fp=f'{cache}/{b}-{p}.txt'
    if os.path.exists(fp): _toks|=set(re.findall(r"[a-zāīūṃṅñṭḍṇḷ]+",unicodedata.normalize('NFC',open(fp,encoding='utf-8').read().lower())))
_pre={t[:i] for t in _toks for i in range(3,len(t))}
WORDS={w for w in load_index(_pre) if len(w)>=3}
hit=collections.defaultdict(lambda:{'kind':set(),'paras':set(),'forms':set()})
for b,p in ids:
    fp=f'{cache}/{b}-{p}.txt'
    if not os.path.exists(fp): continue
    raw=re.sub(r'<[^>]+>|\{\{[^}]*\}\}',' ',open(fp,encoding='utf-8').read())
    for tok in re.findall(r"[a-zāīūṃṅñṭḍṇḷ]+",unicodedata.normalize('NFC',raw.lower())):
        found=False
        for k,cand in [('精确',[tok]),('去附语',list(strip(tok)))]:
            for c in cand:
                for m,_,_ in F.get(c,[]):
                    h=hit[m]; h['kind'].add(k); h['paras'].add(f'{b}-{p}'); h['forms'].add(tok); found=True
            if found: break
        if found or len(tok)<8: continue
        i=0; ok_end=-1
        while i<len(tok)-3:
            for L in SL:
                s=tok[i:i+L]
                if len(s)==L and s in stems and s!=tok and (i==0 or tok[:i] in WORDS or ok_end==i):
                    m=stems[s]; h=hit[m]; h['kind'].add('复合'); h['paras'].add(f'{b}-{p}'); h['forms'].add(tok); ok_end=i+L; i+=L-1; break
            i+=1
print(f'# 术语候选：{os.path.basename(md)}\n\n引文 {len(ids)} 段，命中主词头 {len(hit)} 个。\n')
print('| 主词头 | 匹配 | 义项（tag：中文｜解释） | 引文词形 | 出处段 |\n|---|---|---|---|---|')
for m in sorted(hit,key=lambda m:(-len(hit[m]['paras']),m)):
    h=hit[m]; sens='；'.join(f"{t or '—'}：{z}｜{e[:30]}" for t,z,e in info.get(m,[]))
    print(f"| {m} | {'/'.join(sorted(h['kind']))} | {sens} | {', '.join(sorted(h['forms'])[:4])} | {', '.join(sorted(h['paras'])[:5])}{' …' if len(h['paras'])>5 else ''} |")
