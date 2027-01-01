#!/usr/bin/env python3
# usage: mk.py word...  -> tags & zh from master-terms
import re,sys,unicodedata
N=lambda s:unicodedata.normalize('NFC',s)
M={}
for l in open('/home/ubuntu/workspace/my-workspace/workspace/glossary/master-terms.md',encoding='utf-8'):
    if re.match(r'^\| \d+ \|',l):
        c=[x.strip() for x in l.strip().strip('|').split('|')]; M.setdefault(N(c[1]),[]).append((c[2],c[3],c[4],c[5]))
for w in sys.argv[1:]:
    w=N(w)
    print(w,'::',' ; '.join(f"{a}|{t or '∅'}|{('→'+r+'|') if r else ''}{z}" for a,t,r,z in M.get(w,[])) or 'NONE')
