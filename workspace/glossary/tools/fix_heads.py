#!/usr/bin/env python3
"""把 YAML 头部不合法（如 summary 以 [[ 开头）的百科文件，按逐行 key: value 重写成合法 YAML。"""
import glob, yaml, sys
ENC = sys.argv[1] if len(sys.argv) > 1 else '../encyclopedia'
n = 0
for fn in sorted(glob.glob(ENC + '/*.md')):
    s = open(fn, encoding='utf-8').read()
    if not s.startswith('---\n'): continue
    e = s.find('\n---', 4)
    raw = s[4:e + 1]
    try:
        h = yaml.safe_load(raw) or {}
        if all(isinstance(h.get(k, ''), (str, list)) for k in ('word', 'tag', 'meaning', 'summary')) and \
           all(isinstance(h.get(k, ''), str) for k in ('word', 'tag', 'meaning', 'summary')): continue
    except Exception: pass
    d = {}
    for l in raw.splitlines():
        k, _, v = l.partition(':')
        if k and not k.startswith(' '): d[k.strip()] = v.strip()
    head = yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=10 ** 6)
    open(fn, 'w', encoding='utf-8').write('---\n' + head + s[e + 1:])
    yaml.safe_load(head); n += 1; print('fixed', fn)
print(n)
