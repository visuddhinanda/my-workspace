#!/usr/bin/env python3
"""ENC4 新术语：把 enc4/newterms_all.tsv 里未处理、总表还没有的候选词，每批 ≤20 个交一个 worker 查语料定类，
落表（状态「待定」，等用户审）。类 0 只记不落表。循环运行：python3 enc4_newterm.py --loop（每 10 分钟一轮；enc4/STOP 停）"""
import os, sys, subprocess, time, re, unicodedata, datetime
D = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(D, 'enc4'); G = os.path.dirname(D)
N = lambda s: unicodedata.normalize('NFC', s.strip())
def heads():
    return {N(l.split('|')[2]) for l in open(os.path.join(G, 'master-terms.md'), encoding='utf-8') if re.match(r'^\| \d+ \|', l)}
def one_round():
    src = os.path.join(W, 'newterms_all.tsv')
    if not os.path.exists(src): return 0
    seenf = os.path.join(W, 'newterms_done.txt')
    seen = set(open(seenf, encoding='utf-8').read().split('\n')) if os.path.exists(seenf) else set()
    H = heads(); cand = {}
    for l in open(src, encoding='utf-8'):
        x = l.rstrip('\n').split('\t')
        if len(x) < 3: continue
        w = N(x[1])
        if not w or w in H or w in seen: continue
        cand.setdefault(w, []).append(x)
    if not cand: return 0
    batch = list(cand)[:20]
    items = '\n'.join(f'{w} | {cand[w][0][2]} | {cand[w][0][3] if len(cand[w][0]) > 3 else ""} | {cand[w][0][4] if len(cand[w][0]) > 4 else ""} | {", ".join(sorted({c[0] for c in cand[w]}))}' for w in batch)
    stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S'); out = os.path.join(W, f'newterm_rows_{stamp}.tsv')
    P = open(os.path.join(D, 'NEWTERM_PROMPT.md'), encoding='utf-8').read().replace('{ITEMS}', items).replace('{OUT}', out)
    with open(os.path.join(W, 'log', f'newterm_{stamp}.out'), 'w') as lo:
        subprocess.run(['timeout', '3600', 'claude', '-p', P, '--model', 'claude-opus-5-5', '--permission-mode', 'bypassPermissions'], cwd=D, stdout=lo, stderr=subprocess.STDOUT)
    ed = []; zero = []
    H = heads()
    for l in (open(out, encoding='utf-8') if os.path.exists(out) else []):
        x = l.rstrip('\n').split('\t')
        if len(x) < 7: continue
        w, cat, tag, red, zh, ex, ev = [N(v) if i == 0 else v.strip() for i, v in enumerate(x[:7])]
        if cat == '0': zero.append(l); continue
        if w in H and not any(e.split('\t')[0] == w for e in ed): continue  # 表里已有（别的批次加的）
        ex = ex.replace('|', '／')
        if ex.startswith('书名'): cat = '1'  # 用户 2027-01-02：全称书名一律 1 类，不用审
        ed.append(f'{w}\t*\taddrow\t{cat}|{tag}|{red}|{zh}|{ex}\tENC4 新术语，worker 查语料：{ev}')
    words = sorted({e.split('\t')[0] for e in ed})
    bookw = {e.split('\t')[0] for e in ed if e.split('\t')[3].split('|')[4].startswith('书名')}
    cats = {}
    for e in ed: cats.setdefault(e.split('\t')[0], set()).add(e.split('\t')[3].split('|')[0])
    bookw |= {w for w, c in cats.items() if c <= {'1', ''}}  # 用户 2027-01-02：所有 1 类直接进表
    ed += [f'{w}\t*\tstatus\t已审核\t用户 2027-01-02：全称书名直接做，不用审' if w in bookw else f'{w}\t*\tstatus\t待定\tENC4 新术语，等用户审' for w in words]
    if ed:
        f = os.path.join(W, f'newterm_edit_{stamp}.tsv'); open(f, 'w', encoding='utf-8').write('\n'.join(ed) + '\n')
        r = subprocess.run(['python3', os.path.join(D, 'master_edit.py'), f], capture_output=True, text=True).stdout.strip()
    else: r = '无'
    if words: subprocess.run(['python3', os.path.join(D, 'queue_add.py')] + words, capture_output=True)  # 用户 2027-01-02：总表术语都写百科
    if zero: open(os.path.join(W, 'newterms_nonterm.tsv'), 'a', encoding='utf-8').writelines(zero)
    open(seenf, 'a', encoding='utf-8').write(''.join(w + '\n' for w in batch))
    open(os.path.join(W, 'newterm.log'), 'a', encoding='utf-8').write(f'{stamp}\t{len(batch)} 候选\t{len(words)} 词落表\t{len(zero)} 非术语\t{r}\n')
    return len(batch)
if '--loop' in sys.argv:
    while not os.path.exists(os.path.join(W, 'STOP')):
        if not one_round(): time.sleep(600)
else:
    one_round()
