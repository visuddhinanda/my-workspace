#!/usr/bin/env python3
"""主义项去 tag：python3 apply_untag.py 起 止 不改序号,…   （序号按 snapshots/review-untag.md 的 UNTAG 表）
直接改总表 master-terms.md（主义项 tag→空，经 master_edit.py）、更新 auto_match_decisions.tsv 的保留 tag、记录 untag_applied.tsv（词、原 tag）。"""
import sys,re,os
D=os.path.dirname(os.path.abspath(__file__))
a,b=int(sys.argv[1]),int(sys.argv[2]); skip={int(x) for x in sys.argv[3].split(',') if x} if len(sys.argv)>3 else set()
tag={l.split('\t')[0]:l.split('\t')[2] for l in open(D+'/untag_proposals.tsv',encoding='utf-8') if l.count('\t')>=3}
sec=open(D+'/../snapshots/review-untag.md',encoding='utf-8').read().split('## 二')[0]
todo=[]
for m in re.finditer(r'^\| (\d+) \| ([^|]+?) \|',sec,re.M):
    i=int(m.group(1)); w=m.group(2)
    if a<=i<=b and i not in skip: todo.append((w,tag[w]))
import master_edit as M, datetime
h,R,tl=M.load()
for w,t in todo: M.apply(R,w,t,'tag','')
M.save(h,R,tl)
with open(M.LOG,'a',encoding='utf-8') as f:
    for w,t in todo: f.write(f'{datetime.date.today()}\t{w}\t{t}\ttag\t\t用户确认：主义项去 tag\t1\n')
with open(D+'/untag_applied.tsv','a',encoding='utf-8') as f:
    for w,t in todo: f.write(f'{w}\t{t}\n')
L=[l.rstrip('\n').split('\t') for l in open(D+'/auto_match_decisions.tsv',encoding='utf-8')]
T=dict(todo)
for x in L:
    if x[0] in T and x[1]=='AUTO':
        x[3]=','.join('' if s.strip()==T[x[0]] else s for s in x[3].split(','))
open(D+'/auto_match_decisions.tsv','w',encoding='utf-8').write(''.join('\t'.join(x)+'\n' for x in L))
print(todo)
