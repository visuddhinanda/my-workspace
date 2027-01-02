#!/usr/bin/env python3
"""消歧义页输入：python3 disambig_prep.py list > 词表（术语义项>2 且无消歧义页的词头，按词频）
              python3 disambig_prep.py in 词1 词2 … > 输入 md"""
import sys,os,collections
T=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,T); import master_edit as M
h,rows,t=M.load(); E=T+'/../encyclopedia'
by=collections.defaultdict(list)
for r in rows: by[r[1]].append(r)
def nterm(w): return sum(1 for r in by[w] if r[2] in('2','4') and not r[4] and r[3]!='非术语')
if sys.argv[1]=='list':
    have={f[:-len('@消歧义.md')] for f in os.listdir(E) if f.endswith('@消歧义.md')}
    seen=[]
    for r in rows:
        w=r[1]
        if w not in seen and nterm(w)>2 and w not in have: seen.append(w)
    print('\n'.join(seen)); sys.exit()
for w in sys.argv[2:]:
    print(f'## {w}\n总表行（类 | tag | 重定向 | 中文 | 简要解释）：')
    for r in by[w]: print('  '+' | '.join(r[2:7]))
    inb=[r for r in rows if r[4] and r[4].split('@')[0]==w and r[1]!=w]
    if inb:
        print('重定向到本词的行：')
        for r in inb: print(f'  {r[1]} | tag={r[3]} → {r[4]}')
    tgt={r[4].split('@')[0] for r in by[w] if r[4]}
    for x in sorted(tgt):
        print(f'本词重定向目标 {x} 的行：')
        for r in by[x]: print('  '+' | '.join(r[2:7]))
    print()
