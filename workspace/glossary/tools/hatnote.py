#!/usr/bin/env python3
"""有消歧义页的词，其各义项词条正文开头（{{ai}} 之后）加：
> 该词是<中文>（<简要解释首句>）。关于本词的其他义项参阅 [[词头@消歧义]]
用法：python3 hatnote.py [词条.md …]（缺省处理全部）"""
import os, re, sys, glob
D = os.path.dirname(os.path.abspath(__file__)); ENC = os.path.join(D, '..', 'encyclopedia')
sys.path.insert(0, D); import master_edit as M
h, rows, t = M.load()
R = {(r[1], r[3]): r for r in rows if not r[4]}
dis = {os.path.basename(f)[:-len('@消歧义.md')] for f in glob.glob(os.path.join(ENC, '*@消歧义.md'))}
files = sys.argv[1:] or glob.glob(os.path.join(ENC, '*.md'))
n = 0
for fn in files:
    name = os.path.basename(fn)[:-3]
    w, _, tg = name.partition('@')
    if tg == '消歧义' or w not in dis: continue
    s = open(fn, encoding='utf-8').read()
    if '其他义项参阅' in s: continue
    m = re.match(r'---\n(.*?)\n---\n', s, re.S)
    mean = re.search(r'^meaning:\s*(.+)$', m.group(1), re.M).group(1).strip()
    r = R.get((w, tg))
    ex = re.split(r'[。；;]', r[6])[0].strip() if r and r[6] else ''
    desc = f'{mean}（{ex}）' if ex and ex != mean else mean
    line = f'> 该词是{desc}。关于本词的其他义项参阅 [[{w}@消歧义]]\n\n'
    body = s[m.end():]
    body = re.sub(r'^(\{\{ai\}\}\n)', lambda x: x.group(1) + line, body, count=1) if body.startswith('{{ai}}') else line + body
    open(fn, 'w', encoding='utf-8').write(s[:m.end()] + body); n += 1
    print(name, '|', line.strip())
print('加了', n, '篇')
