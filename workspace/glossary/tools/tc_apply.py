#!/usr/bin/env python3
"""把总表语料校对结果（tc/out/*.tsv）落到总表。用法：python3 tc_apply.py [--dry]
- 用户未审过的词：ROW 行集通过格式检查就直接替换总表该词全部行（用户 2027-01-01：剩下的工作自主决策）。
- 用户审过的词：有改动的不落表，记入 tc/reconfirm.tsv 等用户再确认。
- ASK → tc/ask.tsv；VAR → tc/variants.tsv；格式不合格 → tc/invalid.tsv（不落表）。
- 处理过的词状态列加「语料已核」。已处理的批次记在 tc/applied_batches.txt，不重复处理。"""
import sys, os, re, glob, datetime, unicodedata, fcntl
T = os.path.dirname(os.path.abspath(__file__)); C = T + '/' + os.environ.get('TC_DIR', 'tc')
sys.path.insert(0, T); import master_edit as M
N = lambda s: unicodedata.normalize('NFC', s.strip())
dry = '--dry' in sys.argv
done = set(open(C + '/applied_batches.txt').read().split()) if os.path.exists(C + '/applied_batches.txt') else set()
status = {l.split('\t')[0] for l in open(C + '/status.tsv', encoding='utf-8')} if os.path.exists(C + '/status.tsv') else set()

lk = open('/tmp/master_edit.lock', 'w'); fcntl.flock(lk, fcntl.LOCK_EX)
head, rows, tail = M.load()
by = {}
for r in rows: by.setdefault(r[1], []).append(r)
reviewed = {w for w, rs in by.items() if any('用户' in r[10] for r in rs)}
for fn in ['automatch_user_log.tsv', 'untag_applied.tsv']:
    reviewed |= {N(l.split('\t')[0]) for l in open(T + '/' + fn, encoding='utf-8') if l.strip()}
for l in open(T + '/master_overrides.tsv', encoding='utf-8'):
    p = l.split('\t')
    if len(p) >= 5 and '用户' in p[4]: reviewed.add(N(p[0]))

def check(w, new):
    if not new: return '无行'
    if all(r[2] for r in new): return '' if len(new) == 1 else '多条重定向行'
    cats = {r[0] for r in new if not r[2]}
    if len(cats) != 1 or not cats <= {'0', '1', '2', '3', '4'}: return f'类不一致或非法 {cats}'
    c = cats.pop(); body = [r for r in new if not r[2]]
    tags = [r[1] for r in body]
    if len(tags) != len(set(tags)): return 'tag 重复'
    nt = [t for t in tags if t == '非术语']; tt = [t for t in tags if t != '非术语']
    if c == '0' and (len(body) != 1 or tags != ['非术语']): return '类0 应只有一行非术语'
    if c == '1' and (len(body) != 1 or nt): return '类1 应只有一行术语'
    if c == '2' and (len(tt) < 2 or nt): return '类2 应有≥2 个术语义、无非术语行'
    if c == '3' and (len(tt) != 1 or len(nt) != 1): return '类3 应为 1 术语行 + 1 非术语行'
    if c == '4' and (len(tt) < 2 or len(nt) != 1): return '类4 应为 ≥2 术语行 + 1 非术语行'
    if any(not r[3] for r in new if not r[2]): return '中文为空'
    return ''

log = {k: [] for k in ['applied', 'reconfirm', 'ask', 'variants', 'invalid', 'keep']}
today = datetime.date.today().isoformat(); nb = 0
for fn in sorted(glob.glob(C + '/out/*.tsv')):
    no = os.path.basename(fn)[:-4]
    if no in done or no not in status: continue
    nb += 1; res = {}
    for l in open(fn, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) < 2: continue
        k, w = p[0], N(p[1]).replace('-', '')  # 词头一律不要连字符
        if k == 'ROW' and len(p) == 9 and p[4] == '': del p[4]  # LLM 多写了一个空列
        if k == 'ROW' and len(p) >= 7: res.setdefault(w, {'rows': []})['rows'].append([x.strip().replace('-', '') if j == 2 else x.strip() for j, x in enumerate(p[2:7])] + [p[7] if len(p) > 7 else ''])
        elif k == 'KEEP': res.setdefault(w, {'rows': []})['keep'] = p[2] if len(p) > 2 else ''
        elif k == 'ASK': log['ask'].append(f'{no}\t{w}\t' + '\t'.join(p[2:]) + '\n'); res.setdefault(w, {'rows': []})['ask'] = 1
        elif k == 'VAR': log['variants'].append(f'{no}\t{w}\t' + '\t'.join(p[2:]) + '\n')
    for w, d in sorted(res.items(), key=lambda x: x[0] not in by):  # 新词头放最后，先落重定向
        old = by.get(w)
        if old is None:
            src = [r for r in rows if r[4] == w]  # 新主词头：原词已改为重定向到它
            if not src or not d['rows'] or check(w, d['rows']):
                log['invalid'].append(f'{no}\t{w}\t总表无此词\n'); continue
            s0 = src[0]; i = rows.index(s0) + 1
            ins = [['', w] + list(x[:5]) + s0[7:10] + ['语料已核'] for x in d['rows']]
            rows[i:i] = ins; by[w] = ins
            log['applied'].append(f'{no}\t{w}\t(新词头，原 {s0[1]})\t' + ' ‖ '.join('/'.join(x[:5]) for x in d['rows']) + '\n')
            continue
        new = d['rows']
        oldk = [(r[2], r[3], r[4], r[5], r[6]) for r in old]
        newk = [tuple(r[:5]) for r in new]
        if not new or newk == oldk:
            if not d.get('ask'): log['keep'].append(f'{no}\t{w}\n')
            mark = True
        else:
            err = check(w, new)
            ev = ' ｜ '.join(sorted({r[5] for r in new if r[5]}))
            o = ' ‖ '.join('/'.join(x) for x in oldk); n = ' ‖ '.join('/'.join(x) for x in newk)
            if err: log['invalid'].append(f'{no}\t{w}\t{err}\t{o}\t{n}\t{ev}\n'); continue
            if w in reviewed: log['reconfirm'].append(f'{no}\t{w}\t{o}\t{n}\t{ev}\n'); continue
            i = rows.index(old[0]); base = old[0]
            tg = new[0][2] if len(new) == 1 and new[0][2] else ''
            if tg and tg.split('@')[0] not in by and tg not in res and not all(r[4] for r in old):
                # 改成重定向但没给新词头的行：原行搬到新词头下（状态未核），避免悬空重定向
                mv = [['', tg] + r[2:7] + r[7:10] + ['未核'] for r in old if not r[4]]
                rows[i:i] = mv; by[tg] = mv; i += len(mv)
            for r in old: rows.remove(r)
            ins = [['', w] + list(x) + base[7:10] + [base[10]] for x in newk]
            rows[i:i] = ins; by[w] = ins
            log['applied'].append(f'{no}\t{w}\t{o}\t{n}\t{ev}\n')
            mark = True
        if mark and not d.get('ask'):
            for r in by[w]:
                if '语料已核' not in r[10]: r[10] = (r[10] + '·语料已核') if r[10] and r[10] != '未核' else '语料已核'
    done.add(no)
if not dry:
    M.save(head, rows, tail)
    for k, v in log.items():
        open(f'{C}/{k}.tsv', 'a', encoding='utf-8').writelines(v)
    open(C + '/applied_batches.txt', 'w').write('\n'.join(sorted(done)) + '\n')
print(f'批次 {nb}：' + '，'.join(f'{k} {len(v)}' for k, v in log.items()))
