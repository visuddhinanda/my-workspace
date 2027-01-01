#!/usr/bin/env python3
"""把百科中已去 tag 的主义项标记 [[w@原tag]] 改成 [[w]]（依 untag_applied.tsv）。可重复运行。"""
import os,re,glob
D=os.path.dirname(os.path.abspath(__file__))
U=[l.rstrip('\n').split('\t') for l in open(D+'/untag_applied.tsv',encoding='utf-8') if l.strip()]
n=0
for f in glob.glob(D+'/../encyclopedia/*.md'):
    s=open(f,encoding='utf-8').read(); t=s
    for w,tg in U: t=t.replace(f'[[{w}@{tg}]]',f'[[{w}]]')
    if t!=s: open(f,'w',encoding='utf-8').write(t); n+=1
print('files changed',n)
