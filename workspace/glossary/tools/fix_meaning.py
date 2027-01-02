#!/usr/bin/env python3
"""总表为准：本地词条 meaning 与总表该行中文不同时改成表中文（AUTO 改译名后，已写好的词条跟着改）。
用法：python3 fix_meaning.py [文件…]（默认全部百科）"""
import sys, os, glob
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(0, os.path.join(D, '..', '..', '..', 'tools'))
import master_edit as M, termsync as TS
h, rows, t = M.load()
Z = {(r[1], r[3]): r[5] for r in rows if r[2] not in ('', '0') and r[3] != '非术语' and not r[4]}
fs = sys.argv[1:] or glob.glob(os.path.join(D, '..', 'encyclopedia', '*.md'))
n = 0
for f in fs:
    try: hd, bd = TS.read_md(f)
    except Exception: continue
    w = str(hd.get('word') or ''); t_ = ''
    if '@' in w: w, t_ = w.split('@', 1)
    t_ = str(hd.get('tag') or t_)
    z = Z.get((M.N(w), t_))
    if z and hd.get('meaning') != z and not hd.get('redirect'):
        print(f'{os.path.basename(f)}: {hd.get("meaning")} → {z}'); hd['meaning'] = z; TS.write_md(f, hd, bd); n += 1
print(f'改 meaning {n} 篇')
