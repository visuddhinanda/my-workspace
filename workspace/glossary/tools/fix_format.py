#!/usr/bin/env python3
"""百科格式统一（用户 2027-01-02）：
1. 出处模板两端加半角括号：相邻的一串 {{para|…}} 合成一组，写成 ({{para|…}}{{para|…}})；
2. 书名一律用术语标记：《中文书名》或《中文书名（Pali）》→ [[title]]（对照表 tools/book_titles.tsv，title 取 books.json）。
用法：python3 fix_format.py [文件…]（缺省全部百科）"""
import os, re, sys, glob
D = os.path.dirname(os.path.abspath(__file__))
BT = {}
p = os.path.join(D, 'book_titles.tsv')
if os.path.exists(p):
    for l in open(p, encoding='utf-8'):
        x = l.rstrip('\n').split('\t')
        if len(x) >= 2 and x[0] and x[1]: BT[x[0].strip()] = x[1].strip()
RUN = re.compile(r'(?<![(（])((?:\{\{para\|[^{}]*\}\})+)(?![)）])')
BOOK = re.compile(r'《([^《》]{1,40}?)(?:（[^（）《》]{1,80}）)?》')
def fix(s):
    i = s.find('\n---\n', 4) + 5 if s.startswith('---\n') else 0
    head, body = s[:i], s[i:]
    def wrap(m):
        a, b = m.start(), m.end()
        if a > 0 and body[a-1] in '(（' and b < len(body) and body[b] in ')）': return m.group(0)
        return '(' + m.group(0) + ')'
    body = re.sub(r'(?:\{\{para\|[^{}]*\}\})+', wrap, body)
    body = re.sub(r'《(\[\[[^\]]+\]\])》', r'\1', body)  # 标记外不再套书名号
    def bk(m):
        t = BT.get(m.group(1).strip())
        return f'[[{t}]]' if t else m.group(0)
    if BT:
        body = BOOK.sub(bk, body)
        head = re.sub(r'^(summary: .*)$', lambda m: BOOK.sub(bk, m.group(1)), head, count=1, flags=re.M)
    return head + body
if __name__ == '__main__':
    files = sys.argv[1:] or glob.glob(os.path.join(D, '..', 'encyclopedia', '*.md'))
    n = 0
    for f in files:
        s = open(f, encoding='utf-8').read(); s2 = fix(s)
        if s2 != s: open(f, 'w', encoding='utf-8').write(s2); n += 1
    print(f'改 {n} 个文件（书名对照 {len(BT)} 条）')
