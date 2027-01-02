#!/usr/bin/env python3
"""ENC4 并行百科 worker：按 enc4_queue.txt（词频序）一词一 worker，直接写进 encyclopedia/。
用法：python3 enc4_run.py --workers 10 [--limit N]；建 enc4/STOP 即停止领新词。
每词：claude -p（同聊天模型）→ fix_heads → hatnote → check_marks → enc4/status.tsv。
新写的词条在 enc4/hold/<词> 存在期间 enc_push 不推送（等 AUTO 修正落表后由 enc4_apply 解除）。"""
import os, sys, subprocess, threading, time, datetime, glob, unicodedata
D = os.path.dirname(os.path.abspath(__file__)); G = os.path.dirname(D); ENC = os.path.join(G, 'encyclopedia'); W = os.path.join(D, 'enc4')
MODEL = 'claude-opus-5-5'
a = sys.argv; nw = int(a[a.index('--workers') + 1]) if '--workers' in a else 10
limit = int(a[a.index('--limit') + 1]) if '--limit' in a else 10 ** 9
N = lambda s: unicodedata.normalize('NFC', s)
done = {l.split('\t')[0] for l in open(os.path.join(W, 'status.tsv'), encoding='utf-8')} if os.path.exists(os.path.join(W, 'status.tsv')) else set()
queue = [l.split('\t')[0] for l in open(os.path.join(D, 'enc4_queue.txt'), encoding='utf-8') if l.strip()]
queue = [w for w in queue if w not in done and not glob.glob(os.path.join(ENC, glob.escape(w) + '.md')) and not glob.glob(os.path.join(ENC, glob.escape(w) + '@*.md'))][:limit]
TPL = open(os.path.join(D, 'ENC4_PROMPT.md'), encoding='utf-8').read()
lock = threading.Lock()
def rows_of(w):
    R, RD = [], []
    for l in open(os.path.join(G, 'master-terms.md'), encoding='utf-8'):
        if not l.startswith('| ') : continue
        p = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(p) < 11 or not p[0].isdigit(): continue
        if N(p[1]) == w: R.append(l.rstrip('\n'))
        elif N(p[4].split('@')[0]) == w: RD.append(l.rstrip('\n'))
    return '\n'.join(R), '\n'.join(RD) or '(none)'
def work(w):
    rows, redirs = rows_of(w)
    prop, newt = os.path.join(W, 'prop', w + '.tsv'), os.path.join(W, 'newterms', w + '.tsv')
    P = TPL.replace('{ROWS}', rows).replace('{REDIRS}', redirs).replace('{OUTDIR}', ENC).replace('{PROP}', prop).replace('{NEWT}', newt).replace('{WORD}', w)
    open(os.path.join(W, 'hold', w), 'w').close()
    before = set(glob.glob(os.path.join(ENC, '*.md')))
    t0 = time.time()
    with open(os.path.join(W, 'log', w + '.out'), 'w') as lo:
        rc = subprocess.run(['timeout', '3600', 'claude', '-p', P, '--model', MODEL, '--permission-mode', 'bypassPermissions'], cwd=D, stdout=lo, stderr=subprocess.STDOUT).returncode
    new = sorted(set(glob.glob(os.path.join(ENC, glob.escape(w) + '.md')) + glob.glob(os.path.join(ENC, glob.escape(w) + '@*.md'))))
    with lock:
        subprocess.run(['python3', os.path.join(D, 'fix_heads.py')], capture_output=True)
        if new: subprocess.run(['python3', os.path.join(D, 'fix_format.py')] + new, capture_output=True)
        subprocess.run(['python3', os.path.join(D, 'hatnote.py')], capture_output=True)
        if new: subprocess.run(['python3', os.path.join(D, 'set_other_meaning.py')] + new, capture_output=True)
        subprocess.run(['python3', os.path.join(D, 'fix_meaning.py')], capture_output=True)  # AUTO 改译名后旧词条跟上总表
        chk = subprocess.run(['python3', os.path.join(D, 'check_marks.py')] + new, capture_output=True, text=True).stdout.strip().split('\n')[-1] if new else '-'
        tc = subprocess.run(['python3', os.path.join(D, 'check_table.py')] + new, capture_output=True, text=True).stdout.strip().split('\n')[-1] if new else '-'
        np_ = sum(1 for _ in open(prop)) if os.path.exists(prop) else 0
        nn = sum(1 for _ in open(newt)) if os.path.exists(newt) else 0
        line = f'{w}\trc={rc}\t{int(time.time()-t0)}s\t{len(new)} files\tmarks:{chk}\ttable:{tc}\tprop:{np_}\tnewt:{nn}\t{datetime.datetime.now():%F %T}\n'
        open(os.path.join(W, 'status.tsv'), 'a', encoding='utf-8').write(line); print(line, end='', flush=True)
        ap = subprocess.run(['python3', os.path.join(D, 'enc4_apply.py')], capture_output=True, text=True).stdout.strip().replace('\n', ' | ')
        open(os.path.join(W, 'apply.log'), 'a', encoding='utf-8').write(f'{w}\t{ap}\n')
os.makedirs(os.path.join(W, 'claim'), exist_ok=True)
it = iter(queue)
def loop():
    while not os.path.exists(os.path.join(W, 'STOP')):
        with lock:
            while True:
                w = next(it, None)
                if w is None: break
                try: os.close(os.open(os.path.join(W, 'claim', w), os.O_CREAT | os.O_EXCL)); break
                except FileExistsError: continue
        if w is None: return
        try: work(w)
        except Exception as e:
            open(os.path.join(W, 'status.tsv'), 'a').write(f'{w}\tERROR {e}\n')
ts = [threading.Thread(target=loop) for _ in range(nw)]
for t in ts: t.start(); time.sleep(20)
for t in ts: t.join()
print('all done')
