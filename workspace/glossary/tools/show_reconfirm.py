#!/usr/bin/env python3
"""用户再确认清单（TC_DIR=tc_redo 看重做的）：python3 show_reconfirm.py 起 条数（序号从 1；先 reconfirm 后 ask）。
跳过已决定的（tc/reconfirm_decisions.tsv）和已列入同名异指重做（tc_redo/queue.txt）的词。"""
import sys,os
C=os.path.dirname(os.path.abspath(__file__))+'/'+os.environ.get('TC_DIR','tc')
L=[('改',l.rstrip('\n').split('\t')) for l in open(C+'/reconfirm.tsv',encoding='utf-8')]
L+=[('问',l.rstrip('\n').split('\t')) for l in open(C+'/ask.tsv',encoding='utf-8')]
a,cnt=int(sys.argv[1]),int(sys.argv[2])
done={l.split('\t')[1] for l in open(C+'/reconfirm_decisions.tsv',encoding='utf-8') if l.count('\t')>2} if os.path.exists(C+'/reconfirm_decisions.tsv') else set()
redo=set(open(C+'/../tc_redo/queue.txt',encoding='utf-8').read().split('\n')) if os.path.exists(C+'/../tc_redo/queue.txt') and not C.endswith('tc_redo') else set()
shown=0
import re
HEADS={l.split('|')[2].strip() for l in open(C+'/../../master-terms.md',encoding='utf-8') if re.match(r'^\| \d+ \|',l)}
fmt=lambda s:'\n'.join('  - '+x.strip() for x in s.split('‖'))
for i,(k,p) in enumerate(L,1):
    if i<a or shown>=cnt or str(i) in done or p[1] in redo or p[1].replace('-','') in redo or '-' in p[1] or p[1] not in HEADS: continue
    shown+=1
    if k=='改':
        print(f'**{i}. {p[1]}**\n- 现行：\n{fmt(p[2])}\n- 建议：\n{fmt(p[3])}\n- 依据：{p[4] if len(p)>4 else ""}\n')
    else:
        print(f'**{i}. {p[1]}**（ASK）\n- 问题：{" ".join(p[2:])}\n')
print(f'（共 {len(L)} 条）')
