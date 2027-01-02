#!/usr/bin/env python3
"""把 glossary/encyclopedia 里写好的百科新建到 WikiPali Claude channel，并纳入 termsync 同步。
用法：python3 enc_push.py [--skip 列表文件] [--limit N] [--dry]
- 头部 word: x@t 拆成 word: x / tag: t（termsync 格式）；
- term-add（AI 身份，正文只传头部以下部分），拿 guid 后 termsync baseline --root encyclopedia；
- 已建快照的跳过；每次写入后 sleep 2；日志 enc_push/status.tsv。"""
import yaml, os, re, sys, subprocess, time, glob, datetime
D = os.path.dirname(os.path.abspath(__file__)); ENC = os.path.normpath(os.path.join(D, '..', 'encyclopedia'))
REPO = os.path.normpath(os.path.join(D, '..', '..', '..'))
CH = '73c03e1a-f333-11f0-808a-438f0af4b9e9'
LOG = os.path.join(D, 'enc_push'); os.makedirs(LOG, exist_ok=True)
args = sys.argv[1:]
skip = set()
if '--skip' in args: skip = {l.strip() for l in open(args[args.index('--skip') + 1], encoding='utf-8') if l.strip()}
limit = int(args[args.index('--limit') + 1]) if '--limit' in args else 10**9
dry = '--dry' in args
only = {l.strip() for l in open(args[args.index('--only') + 1], encoding='utf-8') if l.strip()} if '--only' in args else None
if '--only' not in args and os.path.exists(os.path.join(LOG, 'STOP')): sys.exit('STOP')

def split(s):
    m = re.match(r'---\n(.*?)\n---\n', s, re.S)
    return m.group(1).split('\n'), s[m.end():]

def log(*x):
    with open(os.path.join(LOG, 'status.tsv'), 'a', encoding='utf-8') as f:
        f.write('\t'.join([datetime.datetime.now().strftime('%F %T'), *map(str, x)]) + '\n')

import json
import check_table as CT
sys.path.insert(0, os.path.join(REPO, 'tools')); import termsync as TS
def find_rec(w, t):
    r = subprocess.run(['wikipali', 'my-terms', w, '--channel', CH, '--json', '--limit', '200'], capture_output=True, text=True); time.sleep(2)
    try: L = json.loads(r.stdout)
    except Exception: return None
    for x in L:
        if x.get('word') == w and (x.get('tag') or '') == t: return x

PSEN = {tuple((l.rstrip('\n') + '\t').split('\t')[:2]) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'enc4', 'patimokkha_senses.tsv'), encoding='utf-8') if l.strip()}
n = 0
for fn in sorted(glob.glob(os.path.join(ENC, '*.md'))):
    name = os.path.basename(fn)[:-3]
    if name in skip: continue
    if only is not None and name not in only: continue
    if only is None and os.path.exists(os.path.join(D, 'enc4', 'hold', name.split('@')[0])): continue  # ENC4 新写、修正未落表
    if os.path.exists(os.path.join(ENC, '.snapshots', CH[:8], name + '.json')): continue
    if only is None and os.path.exists(os.path.join(LOG, 'STOP')): break
    if n >= limit: break
    s = open(fn, encoding='utf-8').read()
    head, body = split(s)
    H = yaml.safe_load('\n'.join(head)) or {}
    H = {k: (v if isinstance(v, str) else str(v)) for k, v in H.items() if v is not None}
    w, _, t = H['word'].partition('@')
    t = t or H.get('tag', '')
    if f'{w}@{t}' != name and w != name: log(name, 'SKIP', f'文件名与头部不符 {H["word"]}'); continue
    # 头部改成 word / tag 分开（用 yaml 输出，避免 [[ 开头的值成为非法 YAML）
    NH = {}
    for k, v in (yaml.safe_load('\n'.join(head)) or {}).items():
        if k == 'tag': continue
        NH[k] = w if k == 'word' else v
        if k == 'word' and t: NH['tag'] = t
    newhead = yaml.safe_dump(NH, allow_unicode=True, sort_keys=False, width=10 ** 6).rstrip('\n').split('\n')
    ce = CT.check(w, t, H.get('meaning', ''), H.get('other_meaning', ''))
    if ce: log(name, 'MISMATCH', '；'.join(ce)); continue  # 与总表不一致的不推
    if (w, t) in PSEN: log(name, 'SKIP_PATIMOKKHA', '', 'patimokkha 已写'); continue
    pre = find_rec(w, t)
    if pre: log(name, 'EXISTS', pre['id'], '线上已有同名术语（多为 patimokkha 所写），不覆盖，等用户定'); n += 1; continue
    cmd = ['wikipali', 'term-add', w, H['meaning'], '--channel', CH, '--note', body.strip('\n'),
           '--quality', H.get('quality', 'draft'), '--content-type', H.get('content_type', 'markdown-e2'), '-y']
    if t: cmd += ['--tag', t]
    if H.get('summary'): cmd += ['--summary', H['summary']]
    if H.get('other_meaning'): cmd += ['--other-meaning', H['other_meaning']]
    if dry: cmd.insert(2, '--dry-run') if False else cmd.append('--dry-run')
    r = subprocess.run(cmd, capture_output=True, text=True); time.sleep(2)
    out = r.stdout + r.stderr
    if dry: print(out[-400:]); n += 1; continue
    rec = find_rec(w, t)
    if not rec: log(name, 'ADD_FAIL', out.strip().replace('\n', ' ')[-300:]); n += 1; continue
    # 相当于 termsync baseline（当前 CLI 无 term-get，用 my-terms 的完整记录建快照）
    open(fn, 'w', encoding='utf-8').write('---\n' + '\n'.join(newhead) + '\n---\n' + body)
    hd, bd = TS.read_md(fn)
    hd['channels'] = (hd.get('channels') or []) + ([CH] if CH not in (hd.get('channels') or []) else [])
    TS.write_md(fn, hd, bd)
    TS.save_snapshot(TS.snapshot_path(fn, CH, ENC), rec)
    rb = CT.check(rec.get('word'), rec.get('tag'), rec.get('meaning'), rec.get('other_meaning'), rec.get('redirect'))
    if rb: log(name, 'READBACK_MISMATCH', rec['id'], '；'.join(rb))
    diff = TS.local_changes(hd, bd, rec)
    log(name, 'OK' if not diff else 'DIFF', rec['id'], ','.join(diff) if diff else '')
    n += 1
print('done', n)
