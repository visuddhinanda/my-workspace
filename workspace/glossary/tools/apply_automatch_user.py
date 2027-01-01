#!/usr/bin/env python3
"""用户审定待定词：python3 apply_automatch_user.py 起 止 排除序号,…   （序号按 snapshots/review-automatch.md）
区间内未排除的改 AUTO，排除的改 EXCLUDE；记录追加到 automatch_user_log.tsv。"""
import sys,re,os
D=os.path.dirname(os.path.abspath(__file__))
a,b=int(sys.argv[1]),int(sys.argv[2]); ex={int(x) for x in sys.argv[3].split(',') if x} if len(sys.argv)>3 else set()
rows={}
for l in open(D+'/../snapshots/review-automatch.md',encoding='utf-8'):
    m=re.match(r'^\| (\d+) \| ([^|]+?) \|',l)
    if m: rows[int(m.group(1))]=m.group(2)
dec={w:('EXCLUDE' if i in ex else 'AUTO') for i,w in rows.items() if a<=i<=b}
L=[l.rstrip('\n').split('\t') for l in open(D+'/auto_match_decisions.tsv',encoding='utf-8') if l.strip()]
for x in L:
    if x[0] in dec:
        x[1]=dec[x[0]]
        if x[1]=='EXCLUDE': x[3]='-'
        x[4]='（用户审定）'+x[4]
open(D+'/auto_match_decisions.tsv','w',encoding='utf-8').write(''.join('\t'.join(x)+'\n' for x in L))
with open(D+'/automatch_user_log.tsv','a',encoding='utf-8') as f:
    for w,d in dec.items(): f.write(f'{w}\t{d}\n')
print({k:list(dec.values()).count(k) for k in ('AUTO','EXCLUDE')})
