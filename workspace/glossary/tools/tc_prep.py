#!/usr/bin/env python3
"""总表语料校对：为一批词生成 LLM 输入（tc/in/NNN.md）。
用法：python3 tc_prep.py NNN 词1 词2 …
材料：总表现行行、指向本词的重定向、用户已审记录、词形、本地 CST 随机 20 例（tc/kwic.jsonl）、
WikiPali 搜索缓存（snapshots/search.jsonl / search_pn.jsonl）。两者都没有样本时现场 wikipali search（每次后 sleep 2，加锁）。"""
import sys, os, re, json, subprocess, time, fcntl, unicodedata
T = os.path.dirname(os.path.abspath(__file__)); G = os.path.dirname(T)
N = lambda s: unicodedata.normalize('NFC', s.strip())
no, words = sys.argv[1], [N(w) for w in sys.argv[2:]]
W = set(words)

rows, redir = {}, {}
for l in open(G + '/master-terms.md', encoding='utf-8'):
    if re.match(r'^\| \d+ \|', l):
        p = [x.strip() for x in l.strip().strip('|').split('|')]
        rows.setdefault(p[1], []).append(p)
        if p[4] in W: redir.setdefault(p[4], []).append(p[1])

# 用户已审记录
notes = {}
def note(w, s):
    w = N(w)
    if w in W: notes.setdefault(w, []).append(s)
for w in W:
    for r in rows.get(w, []):
        if '用户' in r[10]: note(w, '总表状态：' + r[10]); break
for l in open(T + '/master_overrides.tsv', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) >= 5 and '用户' in p[4]: note(p[0], f'用户决定：{p[1] or "(空tag)"} {p[2]}→{p[3]}（{p[4]}）')
for fn, fmt in [('automatch_user_log.tsv', '自动匹配表用户审定：{1}'), ('untag_applied.tsv', '用户确认主义项「{1}」去 tag')]:
    for l in open(T + '/' + fn, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) >= 2: note(p[0], fmt.format(*p))
for fn in ['user_review_log.tsv', 'strict_user.tsv', 'variant_user.tsv']:
    for l in open(T + '/' + fn, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        for x in p[:3]:
            if N(x) in W: note(x, '用户校对记录：' + ' / '.join(p)); break

def jl(path):
    out = {}
    if os.path.exists(path):
        for l in open(path, encoding='utf-8'):
            try:
                d = json.loads(l)
                if N(d['word']) in W: out[N(d['word'])] = d
            except Exception: pass
    return out
kw = jl(T + '/tc/kwic.jsonl'); sc = jl(G + '/snapshots/search.jsonl'); sp = jl(G + '/snapshots/search_pn.jsonl')
fresh = jl(T + '/tc/search_fresh.jsonl')

def wp_search(w):
    with open('/tmp/wikipali_api.lock', 'w') as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        r = subprocess.run(['wikipali', 'search', '--lemma', w.replace(' ', ''), '--limit', '20', '--width', '240', '--json'], capture_output=True, text=True)
        time.sleep(2)
    try: d = json.loads(r.stdout)
    except Exception: d = None
    rec = {'word': w, 'time': time.strftime('%F %T'), 'result': d}
    open(T + '/tc/search_fresh.jsonl', 'a', encoding='utf-8').write(json.dumps(rec, ensure_ascii=False) + '\n')
    return rec

def clean(h):
    h = re.sub(r'<mark>(.*?)</mark>', r'【\1】', h or ''); h = re.sub(r'<[^>]+>', '', h)
    return re.sub(r'\s+', ' ', h).strip()

out = [f'# 总表校对批次 {no}\n']
for i, w in enumerate(words, 1):
    R = rows.get(w, [])
    out.append(f'\n## {i}. {w}\n')
    if R: out.append(f'词频 {R[0][7]}｜分布 {R[0][8]}｜来源 {R[0][9]}\n')
    out.append('现行行（类 | tag | 重定向 | 中文 | 简要解释）：')
    for r in R: out.append(f'- {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]}')
    if redir.get(w): out.append('指向本词的重定向：' + '、'.join(redir[w]))
    if notes.get(w):
        out.append('**用户已审过本词**：'); out += ['- ' + n for n in notes[w]]
    k = kw.get(w); n = 0
    if k and k['samples']:
        out.append(f'\n本地 CST 语料随机样本（含该词形共 {k["total"]} 处，抽 {len(k["samples"])}）：')
        for c, t in k['samples']: out.append(f'- {c}: {t.strip()}'); n += 1
    s = sc.get(w) or sp.get(w)
    if s:
        fs = s.get('forms') or []
        if fs: out.append('\n词形（WikiPali forms）：' + ', '.join(f'{a}({b})' for a, b in fs[:15]))
        for scope, v in (s.get('search') or {}).items():
            out.append(f'\nWikiPali 搜索缓存 [{scope}] 共 {v.get("count")} 处：')
            for r in v.get('rows', [])[:8]: out.append(f'- {r["coord"]} {r["book"]}: {r["text"][:220]}'); n += 1
        if s.get('variants'): out.append('异读：' + '; '.join(map(str, s['variants']))[:400])
    if n < 3:
        f = fresh.get(w) or wp_search(w)
        d = f.get('result')
        rs = (d.get('rows') or d.get('data') or []) if isinstance(d, dict) else (d or [])
        out.append(f'\nWikiPali 现场搜索（--lemma）：{len(rs)} 条')
        for r in rs[:20]:
            if isinstance(r, dict):
                c = r.get('coord') or f'{r.get("book")}-{r.get("paragraph") or r.get("para")}'
                out.append(f'- {c}: {clean(r.get("text") or r.get("highlight") or r.get("content") or "")[:220]}')
        if not rs: out.append('（无结果：可能拼写有误或是语料中不存在的词）')
TD = os.environ.get('TC_DIR', 'tc'); os.makedirs(f'{T}/{TD}/in', exist_ok=True)
open(f'{T}/{TD}/in/{no}.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(f'tc/in/{no}.md', len(words))
