#!/usr/bin/env python3
"""已推送（有快照）的百科本地改动 → term-edit 更新到 Claude channel，再刷新快照。
（当前 CLI 无 term-get / --if-match，termsync push 不能用；本脚本只做本地→线上，线上若被别人改过会被覆盖，先比对 etag。）
用法：python3 enc_sync.py [--dry] [名…]"""
import os, sys, json, glob, subprocess, time, datetime
D = os.path.dirname(os.path.abspath(__file__)); ENC = os.path.normpath(os.path.join(D, '..', 'encyclopedia'))
sys.path.insert(0, os.path.normpath(os.path.join(D, '..', '..', '..', 'tools'))); import termsync as TS
sys.path.insert(0, D); import check_table as CT
CH = '73c03e1a-f333-11f0-808a-438f0af4b9e9'; SN = os.path.join(ENC, '.snapshots', CH[:8])
dry = '--dry' in sys.argv; only = [a for a in sys.argv[1:] if a != '--dry']
def mine(w, t):
    r = subprocess.run(['wikipali', 'my-terms', w, '--channel', CH, '--json', '--limit', '200'], capture_output=True, text=True); time.sleep(2)
    for x in json.loads(r.stdout or '[]'):
        if x.get('word') == w and (x.get('tag') or '') == (t or ''): return x
def log(*x):
    open(os.path.join(D, 'enc_push', 'sync.tsv'), 'a', encoding='utf-8').write('\t'.join([datetime.datetime.now().strftime('%F %T'), *map(str, x)]) + '\n')
n = 0
for sp in sorted(glob.glob(SN + '/*.json')):
    name = os.path.basename(sp)[:-5]
    if only and name not in only: continue
    fn = os.path.join(ENC, name + '.md')
    if not os.path.exists(fn): log(name, 'NOFILE'); continue
    base = TS.load_snapshot(sp); hd, bd = TS.read_md(fn)
    diff = [f for f in TS.local_changes(hd, bd, base) if f in ('note', 'summary', 'meaning', 'other_meaning')]
    if not diff: continue
    ce = CT.check_md(fn)
    if ce: log(name, 'MISMATCH', '；'.join(ce)); continue
    if dry: print(name, diff); n += 1; continue
    cur = mine(base['word'], base.get('tag'))
    if not cur: log(name, 'NOTFOUND'); continue
    if cur.get('etag') != base.get('etag'): log(name, 'REMOTE_CHANGED', cur.get('etag')); print('线上已变，跳过', name); continue
    cmd = ['wikipali', 'term-edit', base['id'], '-y']
    if 'note' in diff: cmd += ['--note', bd.strip('\n')]
    if 'summary' in diff: cmd += ['--summary', hd.get('summary') or '']
    if 'meaning' in diff: cmd += ['--meaning', hd.get('meaning') or '']
    if 'other_meaning' in diff: cmd += ['--other-meaning', hd.get('other_meaning') or '']
    r = subprocess.run(cmd, capture_output=True, text=True); time.sleep(2)
    rec = mine(base['word'], base.get('tag'))
    if r.returncode or not rec: log(name, 'FAIL', (r.stdout + r.stderr).strip().replace('\n', ' ')[-300:]); continue
    TS.save_snapshot(sp, rec)
    rb = CT.check(rec.get('word'), rec.get('tag'), rec.get('meaning'), rec.get('other_meaning'), rec.get('redirect'))
    if rb: log(name, 'READBACK_MISMATCH', '；'.join(rb))
    left = TS.local_changes(hd, bd, rec)
    log(name, 'OK' if not left else 'DIFF', ','.join(diff), ','.join(left)); n += 1
print('done', n)
