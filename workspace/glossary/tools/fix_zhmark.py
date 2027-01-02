#!/usr/bin/env python3
"""把百科里「中文名（[[w]]）」改成只写标记：括号前的中文若以该词总表中文（含其他释义）结尾，
去掉这段中文与括号，只留标记（诸天（[[deva]]）→ 诸[[deva]]）。对不上的列到 fix_zhmark_left.tsv 交模型处理。
用法：python3 fix_zhmark.py [文件…]（缺省为全部百科）"""
import re, glob, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import master_edit as M
h, rows, t = M.load(); ZH = {}
RED = {}
for r in rows:
    zs = {z.strip() for z in re.split(r'[／/、，,；;（）()]', r[5]) + r[11].split(',') if len(z.strip()) >= 1}
    zs = {re.sub(r'(长老尼|长老|比库尼|比库|王子|王|城|国|山|河|天子|天女|夜叉|龙王)$', '', z) or z for z in zs} | zs
    ZH.setdefault(r[1], set()).update(zs)
    if r[4]: RED[r[1]] = M.N(r[4].split('@')[0])
def cands(w):
    w = M.N(w); s = set(ZH.get(w, set()))
    if w in RED: s |= ZH.get(RED[w], set())
    return {z for z in s if z}
P = re.compile(r'([\u4e00-\u9fff]{1,12})（(\[\[([^\]@|]+)(?:@[^\]|]+)?(?:\|[^\]]*)?\]\])）')
files = sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'encyclopedia', '*.md')))
left = []; nfix = 0; nf = 0
for f in files:
    s = open(f, encoding='utf-8').read()
    def sub(m):
        global nfix
        pre, mark, w = m.group(1), m.group(2), m.group(3)
        best = max((z for z in cands(w) if pre.endswith(z)), key=len, default=None)
        if not best: left.append((os.path.basename(f), m.group(0))); return m.group(0)
        nfix += 1
        return pre[:len(pre) - len(best)] + mark
    s2 = P.sub(sub, s)
    if s2 != s: open(f, 'w', encoding='utf-8').write(s2); nf += 1
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix_zhmark_left.tsv'), 'w', encoding='utf-8').write(''.join(f'{a}\t{b}\n' for a, b in left))
print(f'改 {nfix} 处，{nf} 个文件；剩 {len(left)} 处见 fix_zhmark_left.tsv')
