#!/usr/bin/env python3
"""显示待定词一页：python3 show_automatch_page.py 起 止 → 序号\t巴利\t保留义项\t简要解释\t样本说明"""
import re,sys,collections,os
D=os.path.dirname(os.path.abspath(__file__))
a,b=int(sys.argv[1]),int(sys.argv[2])
M=collections.defaultdict(list)
for l in open(D+'/../master-terms.md',encoding='utf-8'):
    if re.match(r'^\| \d+ \|',l):
        p=[x.strip() for x in l.strip().strip('|').split('|')]; M[p[1]].append(p)
for l in open(D+'/../snapshots/review-automatch.md',encoding='utf-8'):
    m=re.match(r'^\| (\d+) \| ([^|]+?) \| (\d+) \| ([^|]*?) \| ([^|]*?) \| (.*) \|$',l.rstrip('\n'))
    if not m or not a<=int(m.group(1))<=b: continue
    w=m.group(2); tags=[t.strip() for t in m.group(5).split(',')]
    R=[r for r in M[w] if r[3]!='非术语' and r[2] not in('','0') and (r[3] in tags or r[3] in('','-') and ('' in tags or '-' in tags))]
    print('\t'.join([m.group(1),w,'；'.join(f"{r[5]}（{r[3] or '无 tag'}）" for r in R) or '（无术语行）','；'.join(r[6] for r in R),m.group(4),m.group(6)[:230]]))
