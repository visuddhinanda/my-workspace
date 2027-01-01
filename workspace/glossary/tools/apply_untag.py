#!/usr/bin/env python3
"""主义项去 tag：python3 apply_untag.py 起 止 不改序号,…   （序号按 snapshots/review-untag.md 的 UNTAG 表）
写 master_overrides.tsv（主义项 tag→空）、更新 auto_match_decisions.tsv 的保留 tag、记录 untag_applied.tsv（词、原 tag）。"""
import sys,re,os
D=os.path.dirname(os.path.abspath(__file__))
a,b=int(sys.argv[1]),int(sys.argv[2]); skip={int(x) for x in sys.argv[3].split(',') if x} if len(sys.argv)>3 else set()
tag={l.split('\t')[0]:l.split('\t')[2] for l in open(D+'/untag_proposals.tsv',encoding='utf-8') if l.count('\t')>=3}
sec=open(D+'/../snapshots/review-untag.md',encoding='utf-8').read().split('## 二')[0]
todo=[]
for m in re.finditer(r'^\| (\d+) \| ([^|]+?) \|',sec,re.M):
    i=int(m.group(1)); w=m.group(2)
    if a<=i<=b and i not in skip: todo.append((w,tag[w]))
with open(D+'/master_overrides.tsv','a',encoding='utf-8') as f:
    for w,t in todo: f.write(f'{w}\t{t}\ttag\t\t用户确认：主义项去 tag\n')
with open(D+'/untag_applied.tsv','a',encoding='utf-8') as f:
    for w,t in todo: f.write(f'{w}\t{t}\n')
L=[l.rstrip('\n').split('\t') for l in open(D+'/auto_match_decisions.tsv',encoding='utf-8')]
T=dict(todo)
for x in L:
    if x[0] in T and x[1]=='AUTO':
        x[3]=','.join('' if s.strip()==T[x[0]] else s for s in x[3].split(','))
open(D+'/auto_match_decisions.tsv','w',encoding='utf-8').write(''.join('\t'.join(x)+'\n' for x in L))
print(todo)
