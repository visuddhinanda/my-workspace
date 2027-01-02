#!/usr/bin/env python3
"""直接修改术语总表 ../master-terms.md（2027-01-01 起总表是唯一工作表，原四表与 build_master.py 只作存档）。

用法：python3 master_edit.py edits.tsv [--dry]
edits.tsv 每行：巴利<TAB>tag匹配（* = 全部行，空 = tag 为空的行）<TAB>字段<TAB>新值<TAB>依据
字段：cat / tag / redir / zh / ex / status
      other   其他释义（线上 other_meaning），多个意思用英文逗号分隔
      addrow  新值 = 类|tag|重定向|中文|解释（词频、分布、来源、状态沿用该词已有行；新词则词频等留空）
      cat 写 DEL = 删除匹配行
      moveto  新值 = 新主词头：原词行改到新词头下，原词留一行重定向
每条修改追加到 master_edit_log.tsv（带日期）。
"""
import sys, os, re, datetime, unicodedata
T = os.path.dirname(os.path.abspath(__file__)); G = os.path.dirname(T)
MD = os.path.join(G, 'master-terms.md'); LOG = os.path.join(T, 'master_edit_log.tsv')
N = lambda s: unicodedata.normalize('NFC', s.strip())
ROW = re.compile(r'^\| \d+ \|')
FI = {'cat': 2, 'tag': 3, 'redir': 4, 'zh': 5, 'ex': 6, 'status': 10, 'other': 11}
NCOL = 12  # 第 12 列「其他释义」= 线上 other_meaning，多个意思用英文逗号分隔
esc = lambda s: (s or '').replace('|', '／').strip()

def load():
    head, rows, tail = [], [], []
    for l in open(MD, encoding='utf-8'):
        if ROW.match(l):
            r = [x.strip() for x in l.rstrip('\n').strip().strip('|').split('|')]
            rows.append(r + [''] * (NCOL - len(r)))
        elif rows: tail.append(l)
        else: head.append(l)
    return head, rows, tail

def save(head, rows, tail):
    head = [re.sub(r'共 \d+ 行', f'共 {len(rows)} 行', h) for h in head]
    head = [re.sub(r'由 (\S+) 生成（[\d-]+）', r'由 \1 生成（' + datetime.date.today().isoformat() + '）', h) for h in head]
    out = [f'| {i} | ' + ' | '.join(esc(x) for x in r[1:]) + ' |\n' for i, r in enumerate(rows, 1)]
    tmp = MD + '.tmp'
    open(tmp, 'w', encoding='utf-8').write(''.join(head) + ''.join(out) + ''.join(tail))
    os.replace(tmp, MD)  # 原子替换：并行读取的进程不会读到半个文件

def match(r, w, t):
    return r[1] == w and (t == '*' or r[3] == t)

def apply(rows, w, t, f, v):
    """返回受影响行数。"""
    w = N(w)
    if f == 'addrow':
        p = v.split('|')
        if len(p) > 5: raise SystemExit(f'addrow 字段多于 5 个（类|tag|重定向|中文|解释）：{w} {v}')
        p = (p + [''] * 5)[:5]
        idx = [i for i, r in enumerate(rows) if r[1] == w]
        base = rows[idx[0]] if idx else ['', w, '', '', '', '', '', '', '', '', '未核']
        new = ['', w] + p + base[7:11] + ['']
        pos = idx[-1] + 1 if idx else len(rows)
        rows.insert(pos, new); return 1
    if f == 'moveto':
        v = N(v); n = 0
        for r in rows:
            if match(r, w, t): r[1] = v; n += 1
        if n:
            src = next(r for r in rows if r[1] == v)
            i = next(i for i, r in enumerate(rows) if r[1] == v)
            rows.insert(i + n, ['', w, '', '', v, '', '异体拼写，见 ' + v] + src[7:10] + ['未核', ''])
        return n
    hit = [r for r in rows if match(r, w, t)]
    if f == 'cat' and v == 'DEL':
        for r in hit: rows.remove(r)
        return len(hit)
    for r in hit: r[FI[f]] = v
    return len(hit)

if __name__ == '__main__':
    import fcntl
    _lk = open('/tmp/master_edit.lock', 'w'); fcntl.flock(_lk, fcntl.LOCK_EX)  # 与 retag.py 及并行的落表程序互斥
    dry = '--dry' in sys.argv
    head, rows, tail = load(); log = []; bad = 0
    for l in open(sys.argv[1], encoding='utf-8'):
        if not l.strip() or l.startswith('#'): continue
        p = l.rstrip('\n').split('\t') + ['']
        w, t, f, v, ev = p[:5]
        if f not in FI and f not in ('addrow', 'moveto'): print('BAD FIELD', l.strip()); bad += 1; continue
        n = apply(rows, w, t, f, v)
        if not n: print('MISS', l.strip()); bad += 1
        log.append(f'{datetime.date.today()}\t{w}\t{t}\t{f}\t{v}\t{ev}\t{n}\n')
    print(f'{len(log)} 条，未命中/错误 {bad}')
    if not dry:
        save(head, rows, tail); open(LOG, 'a', encoding='utf-8').writelines(log)
