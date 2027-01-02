#!/usr/bin/env python3
"""改 tag：总表行、重定向目标、百科标记/文件名/头部 word、auto_match_decisions 一并改。
用法：python3 retag.py 表.tsv [--dry]
表.tsv 每行：巴利<TAB>旧tag<TAB>新tag[<TAB>依据]
"""
import sys, os, re, glob, subprocess, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import master_edit as M, fcntl

D = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(D, '..', 'encyclopedia')
dry = '--dry' in sys.argv
src = [a for a in sys.argv[1:] if a != '--dry'][0]
todo = []
for l in open(src, encoding='utf-8'):
    if not l.strip() or l.startswith('#'): continue
    p = l.rstrip('\n').split('\t')
    todo.append((M.N(p[0]), p[1], p[2], p[3] if len(p) > 3 else ''))

lk = open('/tmp/master_edit.lock', 'w'); fcntl.flock(lk, fcntl.LOCK_EX)
h, rows, tl = M.load()
by = {}
for r in rows: by.setdefault(r[1], []).append(r)
err = []; ok = []
for w, o, n, why in todo:
    rs = [r for r in by.get(w, []) if r[3] == o]
    if len(rs) != 1: err.append(f'{w}@{o}：命中 {len(rs)} 行'); continue
    if any(r[3] == n for r in by[w]): err.append(f'{w}@{n} 已存在'); continue
    ok.append((w, o, n, why))
for e in err: print('✗', e)
if dry:
    print(f'预演：{len(ok)} 条可改'); sys.exit()
M2 = {(w, o): n for w, o, n, _ in ok}
for r in rows:
    if (r[1], r[3]) in M2: r[3] = M2[(r[1], r[3])]
    if r[4]:
        t, _, tg = r[4].partition('@')
        if tg and (M.N(t), tg) in M2: r[4] = f'{t}@{M2[(M.N(t), tg)]}'
M.save(h, rows, tl)
d = datetime.date.today().isoformat()
with open(M.LOG, 'a', encoding='utf-8') as f:
    for w, o, n, why in ok: f.write(f'{d}\t{w}\t{o}\ttag\t{n}\t改为一看就懂的义项 tag{("：" + why) if why else ""}\t1\n')
# 百科：文件名、头部 word、正文标记
pat = re.compile(r'\[\[([^\]@|]+)(?:@([^\]|]+))?((?:\|[^\]]*)?)\]\]')
def sub(m):
    w, t = M.N(m.group(1)), m.group(2) or ''
    if (w, t) not in M2: return m.group(0)
    n = M2[(w, t)]
    return f'[[{m.group(1).strip()}@{n}{m.group(3)}]]' if n else f'[[{m.group(1)}{m.group(3)}]]'
nf = 0
for w, o, n, _ in ok:
    a, b = os.path.join(ENC, f'{w}@{o}.md' if o else f'{w}.md'), os.path.join(ENC, f'{w}@{n}.md' if n else f'{w}.md')
    if os.path.exists(a):
        if os.path.exists(os.path.join(ENC, '.snapshots', '73c03e1a', os.path.basename(a)[:-3] + '.json')):
            print(f'⚠ {w}@{o}.md 已推送到 WikiPali（tag 不能改），文件未改名'); continue
        if os.path.exists(b): print(f'⚠ {b} 已存在，{a} 未改名'); continue
        if subprocess.run(['git', 'mv', a, b], cwd=ENC, capture_output=True).returncode: os.rename(a, b)  # 未入 git 的新文件
        s = open(b, encoding='utf-8').read()
        s = re.sub(rf'^word: {re.escape(w)}' + (f'@{re.escape(o)}' if o else '') + '$', f'word: {w}@{n}' if n else f'word: {w}', s, count=1, flags=re.M)
        s = re.sub(rf'^tag: {re.escape(o)}\n', f'tag: {n}\n' if n else '', s, count=1, flags=re.M)
        open(b, 'w', encoding='utf-8').write(s); nf += 1
nm = 0
for fn in glob.glob(os.path.join(ENC, '*.md')):
    s = open(fn, encoding='utf-8').read(); s2 = pat.sub(sub, s)
    if s2 != s: open(fn, 'w', encoding='utf-8').write(s2); nm += 1
# auto_match_decisions
AM = os.path.join(D, 'auto_match_decisions.tsv')
L = [l.rstrip('\n').split('\t') for l in open(AM, encoding='utf-8')]
for x in L:
    if len(x) > 3 and x[1] == 'AUTO':
        x[3] = ','.join(M2.get((M.N(x[0]), s.strip()), s) for s in x[3].split(','))
open(AM, 'w', encoding='utf-8').write(''.join('\t'.join(x) + '\n' for x in L))
print(f'改 tag {len(ok)} 条；改名百科文件 {nf} 个；改标记的百科 {nm} 篇')
