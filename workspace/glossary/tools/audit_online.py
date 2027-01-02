#!/usr/bin/env python3
"""核对：百科文件 / 已推送术语（快照）的 (词头, tag) 是否对应总表的术语行。
用法：python3 audit_online.py   输出 enc_push/audit.tsv：类型<TAB>文件名<TAB>线上 word@tag<TAB>说明"""
import os, sys, glob, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
sys.path.insert(0, os.path.normpath(os.path.join(D, '..', '..', '..', 'tools')))
import master_edit as M, termsync as TS
h, rows, t = M.load()
TERM = {(r[1], r[3]) for r in rows if r[2] not in ('', '0') and r[3] != '非术语'}
ALL = {(r[1], r[3]) for r in rows}
byw = {}
for r in rows:
    if r[2] not in ('', '0') and r[3] != '非术语': byw.setdefault(r[1], []).append(r[3])
ENC = os.path.join(D, '..', 'encyclopedia'); SN = os.path.join(ENC, '.snapshots', '73c03e1a')
out = []
for f in sorted(glob.glob(ENC + '/*.md')):
    name = os.path.basename(f)[:-3]; w, _, tg = name.partition('@'); w = M.N(w)
    if tg == '消歧义': continue
    sp = os.path.join(SN, name + '.json'); on = ''
    if os.path.exists(sp):
        rec = json.load(open(sp)); on = f"{rec['word']}@{rec.get('tag') or ''}"
    if (w, tg) in TERM: continue
    why = '表无此词头' if w not in {r[1] for r in rows} else (f'表中 tag 为 {"/".join(x or "（空）" for x in byw.get(w, [])) or "（无术语行）"}' if (w, tg) not in ALL else '表中该行是非术语/类0')
    out.append(('已推送' if on else '本地', name, on, why))
open(os.path.join(D, 'enc_push', 'audit.tsv'), 'w').write(''.join('\t'.join(x) + '\n' for x in out))
import collections
print(collections.Counter(x[0] for x in out)); print(collections.Counter(x[3].split(' ')[0] for x in out))
for x in out[:40]: print('\t'.join(x))
