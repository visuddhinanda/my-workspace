#!/usr/bin/env python3
"""把总表术语词头按词频插进 enc4_queue.txt（用户 2027-01-02：只要在总表、不是非术语，都写百科）。
用法：python3 queue_add.py 词…   或   python3 queue_add.py --all-missing
词频：总表词频列有数字就用，否则用 wikipali search 计数（每次 sleep 2）。写临时文件后整体替换，flock 防并发。"""
import sys, os, glob, json, subprocess, time, fcntl
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import master_edit as M
Q = os.path.join(D, 'enc4_queue.txt'); ENC = os.path.join(D, '..', 'encyclopedia')
h, rows, t = M.load()
W = {}
for r in rows:
    if r[2] not in ('', '0') and r[3] != '非术语' and not r[4]: W.setdefault(r[1], []).append(r)
def qwords(): return [l.split('\t')[0] for l in open(Q, encoding='utf-8') if l.strip()]
have = {M.N(os.path.basename(f)[:-3].split('@')[0]) for f in glob.glob(os.path.join(ENC, '*.md'))}
if '--all-missing' in sys.argv: want = [w for w in W if w not in set(qwords()) and w not in have]
else: want = [M.N(a) for a in sys.argv[1:] if M.N(a) in W]
want = [w for w in want if w not in set(qwords())]
def freq(w):
    for r in W[w]:
        if r[7].strip().isdigit(): return int(r[7])
    try:
        out = subprocess.run(['wikipali', 'search', w, '--json'], capture_output=True, text=True, timeout=60).stdout
        time.sleep(2); return int(json.loads(out).get('count') or 0)
    except Exception: time.sleep(2); return 0
add = [(w, freq(w)) for w in want]
with open('/tmp/enc4_queue.lock', 'w') as lk:
    fcntl.flock(lk, fcntl.LOCK_EX)
    L = [l.rstrip('\n').split('\t') for l in open(Q, encoding='utf-8') if l.strip()]
    seen = {x[0] for x in L}
    for w, c in sorted(add, key=lambda x: -x[1]):
        if w in seen: continue
        i = next((k for k, x in enumerate(L) if len(x) > 1 and x[1].isdigit() and int(x[1]) < c), len(L))
        L.insert(i, [w, str(c), str(len(W[w]))]); seen.add(w)
    tmp = Q + '.tmp'; open(tmp, 'w', encoding='utf-8').write(''.join('\t'.join(x) + '\n' for x in L)); os.replace(tmp, Q)
print(f'插入 {len(add)} 个；队列 {len(L)} 行')
