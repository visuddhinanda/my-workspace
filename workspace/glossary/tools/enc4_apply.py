#!/usr/bin/env python3
"""ENC4 修正落表：处理 enc4/status.tsv 里已完成、尚未落表的词。
- AUTO：retag 行交 retag.py，其余交 master_edit.py；
- REVIEW：追加到 enc4/review.tsv（给用户审）；新术语追加到 enc4/newterms_all.tsv；
- 落表后删除 enc4/hold/<词>，记入 enc4/applied.txt。用法：python3 enc4_apply.py [--dry]"""
import os, sys, subprocess, datetime
D = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(D, 'enc4')
dry = '--dry' in sys.argv
applied = set(open(os.path.join(W, 'applied.txt')).read().split('\n')) if os.path.exists(os.path.join(W, 'applied.txt')) else set()
words = [l.split('\t')[0] for l in open(os.path.join(W, 'status.tsv'), encoding='utf-8') if '\trc=' in l]
todo = [w for w in dict.fromkeys(words) if w not in applied]
ed, rt, rv, nt, bad = [], [], [], [], []
hasrev = set()
for w in todo:
    p = os.path.join(W, 'prop', w + '.tsv')
    for l in (open(p, encoding='utf-8') if os.path.exists(p) else []):
        x = l.rstrip('\n').split('\t')
        if len(x) < 6 or not l.strip(): bad.append(f'{w}: {l.strip()}'); continue
        x = x[:6]; x[5] = x[5].strip().upper()
        if x[2] == 'OK': continue
        if x[5] == 'REVIEW': rv.append('\t'.join(x)); hasrev.add(w); continue
        if x[5] != 'AUTO': bad.append(f'{w}: {l.strip()}'); continue
        if x[2] == 'retag': rt.append('\t'.join([x[0], x[1], x[3], x[4]]))
        elif x[2] in ('cat', 'zh', 'ex', 'other', 'redir', 'addrow', 'moveto'): ed.append('\t'.join(x[:5]))
        else: bad.append(f'{w}: 未知字段 {l.strip()}')
    q = os.path.join(W, 'newterms', w + '.tsv')
    nt += [f'{w}\t{l.rstrip()}' for l in (open(q, encoding='utf-8') if os.path.exists(q) else []) if l.strip()]
stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
print(f'{len(todo)} 词；AUTO 编辑 {len(ed)}、改 tag {len(rt)}；REVIEW {len(rv)}；新术语 {len(nt)}；格式问题 {len(bad)}')
for b in bad: print('  ✗', b)
if dry: print('\n'.join(ed + rt)); sys.exit()
if rt:
    f = os.path.join(W, f'auto_retag_{stamp}.tsv'); open(f, 'w').write('\n'.join(rt) + '\n')
    print(subprocess.run(['python3', os.path.join(D, 'retag.py'), f], capture_output=True, text=True).stdout.strip())
if ed:
    f = os.path.join(W, f'auto_edit_{stamp}.tsv'); open(f, 'w').write('\n'.join(ed) + '\n')
    print(subprocess.run(['python3', os.path.join(D, 'master_edit.py'), f], capture_output=True, text=True).stdout.strip())
if rv: open(os.path.join(W, 'review.tsv'), 'a', encoding='utf-8').write('\n'.join(rv) + '\n')
if nt: open(os.path.join(W, 'newterms_all.tsv'), 'a', encoding='utf-8').write('\n'.join(nt) + '\n')
subprocess.run(['python3', os.path.join(D, 'set_other_meaning.py')], capture_output=True)
for w in todo:
    if w in hasrev: continue  # 有 REVIEW 的词等用户审完再推送（tag 推送后不能改）
    import glob as _g
    fs = _g.glob(os.path.join(D, '..', 'encyclopedia', _g.escape(w) + '.md')) + _g.glob(os.path.join(D, '..', 'encyclopedia', _g.escape(w) + '@*.md'))
    ck = subprocess.run(['python3', os.path.join(D, 'check_table.py')] + fs, capture_output=True, text=True)
    if ck.returncode: open(os.path.join(W, 'table_mismatch.log'), 'a', encoding='utf-8').write(ck.stdout); continue  # 与总表不一致：不放行推送
    try: os.remove(os.path.join(W, 'hold', w))
    except FileNotFoundError: pass
open(os.path.join(W, 'applied.txt'), 'a').write(''.join(w + '\n' for w in todo))
print(subprocess.run(['python3', os.path.join(D, 'check_marks.py')] + [os.path.join(D, '..', 'encyclopedia', f) for f in os.listdir(os.path.join(D, '..', 'encyclopedia')) if f.endswith('.md')], capture_output=True, text=True).stdout.strip().split('\n')[-1])
