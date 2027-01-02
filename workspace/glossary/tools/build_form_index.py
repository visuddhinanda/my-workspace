#!/usr/bin/env python3
"""由总表 master-terms.md 生成反查表 term_forms.tsv：词形 → 词头、类、tag。
词形来源：分布快照（snap dist）中的 forms（wikipali forms）∪ 本地语尾表生成；只保留 CST 语料中实际出现的形式。
类 0、tag「非术语」、词频 <5 的行不收；重定向行指向主词头。"""
import os,re,json,collections,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pali_forms import cands,load_index,norm
D=os.path.dirname(os.path.abspath(__file__)); G=os.path.dirname(D)
ALL="--all" in sys.argv   # --all：全部术语词头（不看词频、不看自动匹配筛选），输出 term_forms_all.tsv，供写百科时查术语
MINF=1 if ALL else 5   # 词频低于此的词头不收
heads=collections.defaultdict(set)   # 词头 -> {(主词头, 类, tag)}
for l in open(G+'/master-terms.md',encoding='utf-8'):
    if not re.match(r'^\| \d+ \|',l): continue
    p=[x.strip() for x in l.strip().strip('|').split('|')]
    w,cat,tag,red=norm(p[1]),p[2],p[3],p[4]
    if red: heads[w].add((norm(red),'',''))     # 重定向：类、tag 取主词头的
    elif cat in ('','0') or tag=='非术语': continue
    elif int(p[7] or 0)<MINF and p[7]: continue
    else: heads[w].add((w,cat,tag))
# 同形词筛选（auto_match_decisions.tsv）：EXCLUDE/ASK 的词不进自动匹配；AUTO 只留所列 tag
DEC={}
if os.path.exists(D+'/auto_match_decisions.tsv'):
    for l in open(D+'/auto_match_decisions.tsv',encoding='utf-8'):
        x=l.rstrip('\n').split('\t')
        if len(x)>=4: DEC[norm(x[0])]=(x[1],set(t.strip() for t in x[3].split(',')) if x[1]=='AUTO' else None)
for w in list(heads):
    if w in DEC and not ALL:
        d,keep=DEC[w]
        if d!='AUTO': del heads[w]; continue
        heads[w]={(m,c,t) for m,c,t in heads[w] if not c or (t if t!='-' else '') in keep or t in keep}
        if not heads[w]: del heads[w]
# 重定向补上主词头的类与 tag
main={}
for w,S in heads.items():
    for m,c,t in S:
        if c: main.setdefault(m,set()).add((c,t))
H={}
for w,S in heads.items():
    out=set()
    for m,c,t in S:
        if c: out.add((m,c,t))
        else: out|={(m,c2,t2) for c2,t2 in main.get(m,{('','')})}
    H[w]=out
from pali_forms import load_dist_forms,word_forms
dist_forms,own=load_dist_forms()
forms={w:word_forms(w,dist_forms,own,set(H)) for w in H}
idx=load_index(set().union(*forms.values()))
rows=collections.defaultdict(set); src=collections.Counter()
for w,F in forms.items():
    for f in F:
        if f not in idx: continue
        if len(f)<=2 and f!=w: continue
        for m,c,t in H[w]: rows[f].add((m,c,t,'词头' if f==w else '变格'))
with open(D+('/term_forms_all.tsv' if ALL else '/term_forms.tsv'),'w',encoding='utf-8') as o:
    o.write('# 词形\t主词头\t类\ttag\t语料词次\t自动生成，勿手改：python3 build_form_index.py\n')
    for f in sorted(rows):
        for m,c,t,k in sorted(rows[f]): o.write(f'{f}\t{m}\t{c}\t{t}\t{idx[f]}\n')
amb=sum(1 for f in rows if len({r[0] for r in rows[f]})>1)
nof=[w for w in H if not any(f in idx for f in forms[w])]
print(f'词头 {len(H)}；有 dist 词形 {sum(1 for w in H if w in dist_forms)}；反查词形 {len(rows)}；行 {sum(len(v) for v in rows.values())}；一形多词头 {amb}；语料无任何词形的词头 {len(nof)}')
open(D+('/term_forms_all_missing.txt' if ALL else '/term_forms_missing.txt'),'w',encoding='utf-8').write('\n'.join(sorted(nof))+'\n')
