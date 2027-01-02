#!/usr/bin/env python3
"""按总表「其他释义」列给百科头部加 other_meaning（线上 other_meaning 字段）。
表里该义项有其他释义才加；没有就不加（已有的不动）。用法：python3 set_other_meaning.py [文件…]"""
import os, sys, glob, re
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
sys.path.insert(0, os.path.normpath(os.path.join(D, '..', '..', '..', 'tools')))
import master_edit as M, termsync as TS
h, rows, t = M.load()
OM = {(r[1], r[3]): r[11] for r in rows if len(r) > 11 and r[11]}
files = sys.argv[1:] or glob.glob(os.path.join(D, '..', 'encyclopedia', '*.md'))
n = 0
for f in files:
    hd, bd = TS.read_md(f)
    if not hd or 'word' not in hd: continue
    w, _, tg = str(hd['word']).partition('@'); tg = tg or str(hd.get('tag') or '')
    v = OM.get((M.N(w), tg))
    if v and hd.get('other_meaning') != v:
        hd['other_meaning'] = v; TS.write_md(f, hd, bd); n += 1; print('other_meaning', os.path.basename(f), v)
print(n)
