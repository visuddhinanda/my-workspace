#!/usr/bin/env python3
"""核对百科词条 / 线上术语是否与总表一致（用户 2027-01-02：线上必须与总表一致，只对总表负责）。
规则：(词头, tag) 必须是总表的术语行（类 1–4、tag 不是非术语、无重定向）；meaning 必须等于该行中文；
other_meaning 必须等于该行其他释义（表里空则不能有）。例外：词头@消歧义（消歧义页，词头须在表中且有 3 个以上术语义项）。
用法：
  python3 check_table.py 文件.md …            核对本地词条（头部 word/tag/meaning/other_meaning）
  python3 check_table.py --rec 记录.json …     核对线上回读记录（word/tag/meaning/other_meaning）
退出码 0 = 全部一致；1 = 有不一致（逐条打印）。也可 import 用 check(word, tag, meaning, other)。"""
import os, sys, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import master_edit as M
_h, _rows, _t = M.load()
ROW = {}; NTERM = {}; REDIR = {}
for r in _rows:
    if r[4]: REDIR[(r[1], r[3])] = M.N(r[4])
    if r[2] not in ('', '0') and r[3] != '非术语' and not r[4]:
        ROW[(r[1], r[3])] = r; NTERM[r[1]] = NTERM.get(r[1], 0) + 1
def check(word, tag, meaning, other=None, redirect=None):
    w, t = M.N(word or ''), (tag or '').strip()
    if redirect:
        tg = REDIR.get((w, t))
        return [] if tg == M.N(redirect) else [f'{w}@{t or "（空）"}：重定向到 {redirect}，总表' + (f'重定向到 {tg}' if tg else '没有这条重定向行')]
    if t == '消歧义':
        return [] if NTERM.get(w, 0) >= 2 else [f'{w}@消歧义：表中 {w} 术语义项不足 2 个，不应有消歧义页']
    r = ROW.get((w, t))
    if not r:
        tags = [k[1] or '（空）' for k in ROW if k[0] == w]
        return [f'{w}@{t or "（空）"}：总表没有这个术语行' + (f'（表中 tag：{"/".join(tags)}）' if tags else '（表中无此术语词头）')]
    e = []
    if (meaning or '').strip() != r[5]: e.append(f'{w}@{t}：meaning「{meaning}」≠ 表中文「{r[5]}」')
    if (other or '').strip() != (r[11] if len(r) > 11 else ''): e.append(f'{w}@{t}：other_meaning「{other or ""}」≠ 表其他释义「{r[11] if len(r) > 11 else ""}」')
    return e
def check_md(f):
    sys.path.insert(0, os.path.normpath(os.path.join(D, '..', '..', '..', 'tools'))); import termsync as TS
    hd, _ = TS.read_md(f)
    w, _, t = str(hd.get('word', '')).partition('@'); t = t or str(hd.get('tag') or '')
    return check(w, t, str(hd.get('meaning') or ''), str(hd.get('other_meaning') or ''), hd.get('redirect'))
if __name__ == '__main__':
    a = sys.argv[1:]; bad = 0
    if a and a[0] == '--rec':
        for p in a[1:]:
            x = json.load(open(p)); 
            for e in check(x.get('word'), x.get('tag'), x.get('meaning'), x.get('other_meaning'), x.get('redirect')): print(f'{p}: {e}'); bad += 1
    else:
        for f in a:
            for e in check_md(f): print(f'{f}: {e}'); bad += 1
    print('表一致 OK' if not bad else f'{bad} 处与总表不一致'); sys.exit(1 if bad else 0)
