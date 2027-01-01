import sys as _s
if '--force' not in _s.argv:
    _s.exit('已存档：2027-01-01 起总表 master-terms.md 是唯一工作表，请用 master_edit.py 直接改。重跑会覆盖直接修改（--force 强制）。')
import json,glob,re,unicodedata,collections,os
S='/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/'
G='/home/ubuntu/workspace/my-workspace/workspace/glossary/'
N=lambda s:unicodedata.normalize('NFC',s)
fq={}
for l in open(S+'freq_local.jsonl'):
    d=json.loads(l); fq[N(d['q'].lower())]=d['total']
def F(w): w=N(w.lower()); return fq.get(w, fq.get(w.replace(' ',''),0))
SRC={'vinaya':'律','bud':'佛学','abhi':'论','pn':'专名'}
PRI=['vinaya','bud','abhi','pn']
rows=collections.defaultdict(dict)   # word -> src -> list of (cat,tag,redir,zh,ex)
RD={}; SOFT={}
for d in ['abhi','bud','pn']:
    try:
        for l in open(S+f'redirects_{d}.tsv',encoding='utf-8'):
            a,b=l.rstrip('\n').split('\t'); RD[N(a)]=N(b)
    except FileNotFoundError: pass
for l in open(S+'soft_redirects.tsv',encoding='utf-8'):
    a,b=l.rstrip('\n').split('\t'); SOFT[N(a)]=N(b)
SUT=re.compile(r'(^|\s|[a-zāīū])sutt[aā]$')
dropped_sutta=0
for d in ['abhi','bud','pn']:
    for f in sorted(glob.glob(S+f'out/{d}/*.tsv')):
        for l in open(f,encoding='utf-8'):
            p=l.rstrip('\n').split('\t')
            if len(p)!=5: continue
            w=N(p[0])
            if d=='pn' and SUT.search(w) and w!='sutta': dropped_sutta+=1; continue
            rows[w].setdefault(d,[]).append((p[1],p[2],SOFT.get(w,''),p[3],p[4]))
for a,b in RD.items():
    rows[a].setdefault('_rd',[]).append(('','',b,'',''))
for l in open(G+'vinaya-terms.md',encoding='utf-8'):
    m=re.match(r'^\| \d+ \| (.+)$',l)
    if not m: continue
    p=[x.strip() for x in l.strip().strip('|').split('|')]
    w,tag,redir,zh,ex=N(p[1]),p[2],p[3],p[4],p[5]
    cat='1' if not tag else '2'
    rows[w].setdefault('vinaya',[]).append((cat,tag,redir,zh,ex))
# dist
dist={}
if os.path.exists(G+'snapshots/dist.jsonl'):
    for l in open(G+'snapshots/dist.jsonl',encoding='utf-8'):
        d=json.loads(l); dist[N(d['word'])]=d.get('rows')
def dsum(w):
    r=dist.get(w)
    if r is None: return ''
    c=collections.Counter()
    for x in r:
        t=set(x['tags']); P='经' if 'sutta' in t else '律' if 'vinaya' in t else '论' if 'abhidhamma' in t else '他'
        L='根' if 'mūla' in t else '义' if 'aṭṭhakathā' in t else '复' if 'ṭīkā' in t else '他'
        c[(P,L)]+=x['count']
    parts=[]
    for P in '经律论':
        v=[c[(P,L)] for L in '根义复']
        if any(v): parts.append(f'{P} {v[0]}/{v[1]}/{v[2]}')
    o=sum(n for (P,L),n in c.items() if P=='他' or L=='他')
    if o: parts.append(f'他 {o}')
    return '；'.join(parts) or '0'
# status
reviewed=set(N(l.split('\t')[1]) for l in open(S+'enc_list.tsv',encoding='utf-8'))
excl=set(N(m.group(1).lower()) for m in re.finditer(r'^- (\S+)',open(G+'common-terms-exclude.md',encoding='utf-8').read(),re.M))
enc=set(N(f[:-3]) for f in os.listdir(G+'encyclopedia'))
def status(w):
    s=[]
    if w in reviewed: s.append('用户已审')
    if w in excl: s.append('用户判非公共')
    if w in enc: s.append('百科已写')
    return '·'.join(s) or '未核'
out=[];pending=[]
for w,by in rows.items():
    srcs=[s for s in PRI if s in by]
    if not srcs and '_rd' in by:
        R=by['_rd']; srcs_l=''
        main=R[0][2]; fr=F(w)
        out.append((fr,w,[('', '', main, '', '异体拼写，见 '+main)],'',status(w)))
        continue
    fr=F(w)
    if fr<=0: pending.append(w); continue
    R=by[srcs[0]]
    out.append((fr,w,R,'、'.join(SRC[s] for s in srcs),status(w)))
# suttas
st=json.load(open(S+'dnmn_suttas.json'))
pnzh={}
for f in glob.glob(S+'out/pn/*.tsv'):
    for l in open(f,encoding='utf-8'):
        p=l.split('\t')
        if len(p)==5 and SUT.search(p[0]): pnzh.setdefault(N(p[0].replace(' ','')),p[3])
import subprocess
names=[s['pali'] for s in st]
o=subprocess.run(['python3',S+'spellchk.py',*names],capture_output=True,text=True).stdout
sfq={l.split('\t')[0]:int(l.split('\t')[1]) for l in o.splitlines()}
toc_review=[]
for s in st:
    w=N(s['pali']); zh=pnzh.get(w)
    if not zh:
        m=re.search(r'/([^/(（]+?)[（(]',s['zh']) if s['zh'] else None
        zh=(m.group(1) if m else s['zh']) ; toc_review.append((w,zh))
    out=[x for x in out if x[1]!=w]
    out.append((sfq.get(w,0),w,[('1','','',zh,f"{s['nikaya']}第{s['num']}经")],'目录',status(w)))
OV=collections.defaultdict(list)
for l in open(S+'master_overrides.tsv',encoding='utf-8'):
    if not l.strip() or l.startswith('#'): continue
    a,t,f,v=l.rstrip('\n').split('\t')[:4]; OV[N(a)].append((t,f,v))
FI={'cat':0,'tag':1,'redir':2,'zh':3,'ex':4}
def ov(w,R):
    R=[list(r) for r in R]
    for t,f,v in OV.get(w,[]):
        if f=='moveto': continue
        if f=='addrow': R.append(v.split('|')); continue
        for r in R:
            if (t=='*' or r[1]==t) and r[0]!='DEL': r[FI[f]]=v
    return [tuple(r) for r in R if r[0]!='DEL']
out=[(fr,w,ov(w,R),src,stt) for fr,w,R,src,stt in out]
MV={a:v for a,L in OV.items() for t,f,v in L if f=='moveto'}
o2=[]
for fr,w,R,src,stt in out:
    if w in MV:
        v=MV[w]; fv=F(v) or int(subprocess.run(['python3',S+'spellchk.py',v],capture_output=True,text=True).stdout.split('\t')[1]); o2.append((fv,v,R,src,'·'.join(x for x in ['用户已审' if '用户已审' in stt else '', '百科已写' if v in enc else ''] if x) or '未核'))
        o2.append((fr,w,[('','',v,'','异体拼写，见 '+v)],src,'用户已审' if '用户已审' in stt else '未核'))
    else: o2.append((fr,w,R,src,stt))
out=o2
out.sort(key=lambda r:(-r[0],r[1]))
H='''# 术语总表（master-terms）

> 四张术语表（律藏、佛学、论藏、专名）的并集，另收长部 34 经、中部 152 经经名；专名表中的「X sutta」条目不收。按词频降序。**分类、tag、异读、中文目前多为初步猜测，最终以百科（语料）为准**；「状态」列说明核实程度。公共术语可按「类=1、tag 空、重定向空、状态含百科」过滤。

## 列说明

- **类**：0 普通词；1 总是术语、无歧义；2 总是术语、有歧义；3 有时术语、无歧义；4 有时术语、有歧义。
- **tag**：消歧字段。同一词有多个义项（同名多人等）时用来区分。
- **重定向**：异体拼写或同义词条指向的主词条。
- **简要解释**：只用于判断义项，不是百科内容。
- **词频**：WikiPali `/v2/case` 同算法的词次合计。
- **分布**：WikiPali `search-pali-wbw-books` 词次，按 经/律/论 × 根本/义注/复注 统计；「他」为藏外（语法、史传等）。空白＝尚未抓取。
- **来源**：收录该词的原表；「目录」＝取自长部、中部目录的经名。
- **状态**：用户已审／用户判非公共／百科已写／未核。

由 claude-opus-5-5 生成（{date}）。共 {n} 行。

## 总表

| 序号 | 巴利 | 类 | tag | 重定向 | 中文 | 简要解释 | 词频 | 分布 | 来源 | 状态 |
|---|---|---|---|---|---|---|---|---|---|---|
'''
esc=lambda s:(s or '').replace('|','／').strip()
lines=[];i=0
for fr,w,R,src,stt in out:
    for (c,tag,red,zh,ex) in R:
        i+=1
        lines.append(f'| {i} | {esc(w)} | {c} | {esc(tag)} | {esc(red)} | {esc(zh)} | {esc(ex)} | {fr} | {dsum(w)} | {src} | {stt} |\n')
import datetime
open(G+'master-terms.md','w',encoding='utf-8').write(H.format(date=datetime.date.today().isoformat(),n=i)+''.join(lines))
open(S+'master_pending_zero.txt','w',encoding='utf-8').write('\n'.join(sorted(pending))+'\n')
open(S+'master_toc_review.tsv','w',encoding='utf-8').write(''.join(f'{a}\t{b}\n' for a,b in toc_review))
print('rows',i,'words',len(out),'zero-freq pending',len(pending),'dropped pn sutta',dropped_sutta,'toc zh to review',len(toc_review))
