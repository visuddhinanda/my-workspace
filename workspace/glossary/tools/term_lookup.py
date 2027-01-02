#!/usr/bin/env python3
"""写百科用：查出一批引文段落的巴利原文里出现的术语，列出它们在总表里的全部行（含「非术语」行）。
用法：python3 term_lookup.py 74-1668 130-1206 …      （坐标 book-para，可多个；也可 --md 词条.md 取其中全部 {{para}}）
巴利原文经 wikipali get 取（每次最多 20 段，加锁、调用后 sleep 2），缓存在 tools/para_cache/。
匹配：词形反查表 term_forms_all.tsv（python3 build_form_index.py --all 生成）；精确 + 去附语（ti/pi/ca/va/eva/hi…）；复合词不拆。
输出：每个命中词头的全部总表行（类 | tag | 中文 | 简要解释），以及命中的词形和段落。"""
import os, re, sys, json, subprocess, time, collections, unicodedata, fcntl
D = os.path.dirname(os.path.abspath(__file__)); G = os.path.dirname(D)
sys.path.insert(0, D)
from pali_forms import norm
args = sys.argv[1:]
cache = D + '/para_cache'; os.makedirs(cache, exist_ok=True)
ids = []
if '--md' in args:
    t = open(args[args.index('--md') + 1], encoding='utf-8').read()
    ids += re.findall(r'\{\{para\|id=(\d+)-(\d+)', t)
ids += [tuple(a.replace(':', '-').split('-')) for a in args if re.fullmatch(r'\d+[-:]\d+', a)]
ids = sorted(set(ids), key=lambda x: (int(x[0]), int(x[1])))
need = [f'{b}:{p}' for b, p in ids if not os.path.exists(f'{cache}/{b}-{p}.txt')]
for i in range(0, len(need), 20):
    with open('/tmp/wikipali_api.lock', 'w') as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        out = subprocess.run(['wikipali', 'get', '--json', *need[i:i + 20]], capture_output=True, text=True).stdout
        time.sleep(2)
    try: data = json.loads(out)
    except Exception: sys.exit('get 失败：' + out[:300])
    rows = data if isinstance(data, list) else data.get('rows') or data.get('data') or []
    by = collections.defaultdict(list)
    for r in rows:
        b = r.get('book'); p = r.get('paragraph', r.get('para')); t = r.get('content') or r.get('text') or ''
        if b is not None: by[(b, p)].append(t)
    for (b, p), ts in by.items(): open(f'{cache}/{b}-{p}.txt', 'w', encoding='utf-8').write('\n'.join(ts))
F = collections.defaultdict(set)
for l in open(D + '/term_forms_all.tsv', encoding='utf-8'):
    if l.startswith('#'): continue
    f, m = l.split('\t')[:2]; F[f].add(m)
rows = collections.defaultdict(list); red = collections.defaultdict(set)
for l in open(G + '/master-terms.md', encoding='utf-8'):
    if re.match(r'^\| \d+ \|', l):
        p = [x.strip() for x in l.strip().strip('|').split('|')]
        if not p[4]: rows[norm(p[1])].append(p)
        else: red[norm(p[4]).split('@')[0]].add(norm(p[1]))
dec = {}
for l in open(D + '/auto_match_decisions.tsv', encoding='utf-8'):
    x = l.rstrip('\n').split('\t')
    if len(x) >= 2: dec[norm(x[0])] = x[1]
ENC = ['ti', 'pi', 'ca', 'va', 'eva', 'hi', 'api', 'iti']
def strip(w):
    for e in ENC:
        if w.endswith(e) and len(w) > len(e) + 2:
            yield w[:-len(e)]
            if w[:-len(e)].endswith(('ā', 'ī', 'ū')): yield w[:-len(e) - 1] + {'ā': 'a', 'ī': 'i', 'ū': 'u'}[w[-len(e) - 1]]
hit = collections.defaultdict(lambda: {'paras': set(), 'forms': set()})
miss = []
for b, p in ids:
    fp = f'{cache}/{b}-{p}.txt'
    if not os.path.exists(fp): miss.append(f'{b}-{p}'); continue
    raw = re.sub(r'<[^>]+>|\{\{[^}]*\}\}', ' ', open(fp, encoding='utf-8').read())
    for tok in re.findall(r"[a-zāīūṃṅñṭḍṇḷ]+", unicodedata.normalize('NFC', raw.lower())):
        for cand in ([tok], list(strip(tok))):
            ms = set().union(*[F.get(c, set()) for c in cand]) if cand else set()
            for m in ms: hit[m]['paras'].add(f'{b}-{p}'); hit[m]['forms'].add(tok)
            if ms: break
print(f'# 引文中的术语（{len(ids)} 段，命中词头 {len(hit)} 个）\n')
if miss: print('未取到原文：' + ', '.join(miss) + '\n')
print('标记规则：只能用下表的词头和 tag。tag 空的术语行是主义项，写 `[[词头]]`；其他术语行写 `[[词头@tag]]`。'
      '**tag 为「非术语」的行说明这个词的普通用法：引文里按普通义使用时不要标记。**'
      '「多为普通义」的词只在上下文明确是术语义时才标。'
      '引文拼写是某个重定向词头时，可以用那个重定向词头作标记，与语料拼写保持一致。\n')
print('| 词头 | 类 | 行（tag：中文｜简要解释） | 引文词形 | 段落 |\n|---|---|---|---|---|')
for m in sorted(hit, key=lambda m: (-len(hit[m]['paras']), m)):
    R = rows.get(m, [])
    if not R: continue
    h = hit[m]; note = '（多为普通义）' if dec.get(m) == 'EXCLUDE' else ''
    sens = '<br>'.join(f"{r[3] or '（空）'}：{r[5]}｜{r[6]}" for r in R)
    rs = [x for x in sorted(red.get(m, ())) if any(f == x or f.startswith(x[:-1]) for f in h['forms'])]
    if rs: note += '（重定向词头：' + '、'.join(rs) + '，与引文拼写一致时可写 [[' + rs[0] + ']]）'
    ps = sorted(h['paras']); print(f"| {m}{note} | {R[0][2]} | {sens} | {', '.join(sorted(h['forms'])[:4])} | {', '.join(ps[:4])}{' …' if len(ps) > 4 else ''} |")
