#!/usr/bin/env python3
"""检查百科里的术语标记是否合总表：python3 check_marks.py 词条.md …
- [[词头@tag]]：词头存在，且有该 tag 的术语行（不能是「非术语」）。
- [[词头]]：词头存在，且有 tag 为空的术语行（主义项）；只有带 tag 的义项时必须写 @tag。
- 重定向词头可以用（用户：保持与语料拼写一致），tag 按它指向的主词头检查。
- 带 tag 的重定向行（简写@tag → 复合词，用户 2027-01-02）：[[简写@tag]] 按目标词头检查。
- 书名（…pāḷi/aṭṭhakathā/ṭīkā 等）暂不在总表，只提示不报错。"""
import os, sys,re,os,collections,unicodedata
D=os.path.dirname(os.path.abspath(__file__)); G=os.path.dirname(D)
N=lambda s:unicodedata.normalize('NFC',s.strip())
T=collections.defaultdict(set); RED={}
for l in open(G+'/master-terms.md',encoding='utf-8'):
    if re.match(r'^\| \d+ \|',l):
        p=[x.strip() for x in l.strip().strip('|').split('|')]
        if p[4]: RED[(N(p[1]),p[3])]=p[4]
        elif p[2] not in ('','0') and p[3]!='非术语': T[N(p[1])].add(p[3])
import json
BOOKS={N(b['title']).lower().replace(' ','') for b in json.load(open(D+'/books.json',encoding='utf-8'))}
BOOK=re.compile(r'(pāḷi|aṭṭhakathā|ṭīkā|vilāsinī|pūraṇī|sūdanī|pakāsinī|dīpanī|magga|vaṃsa|saṅgaho|vinicchayo|pāṭha)$')
BT={}
if os.path.exists(D+'/book_titles.tsv'):
    for l in open(D+'/book_titles.tsv',encoding='utf-8'):
        x=l.rstrip('\n').split('\t')
        if len(x)>=2 and x[0] and x[1]: BT[x[0].strip()]=x[1].strip()
bad=0
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    for m in re.finditer(r'\[\[([^\]@|]+)(?:@([^\]|]*))?(?:\|[^\]]*)?\]\]',s):
        w,t=N(m.group(1)),m.group(2)
        k=(w,t or '')
        if k in RED and t:   # 带 tag 的重定向行（如 paduma@地狱 → padumaniraya）：按目标词头及其 tag 检查
            tg,_,t0=N(RED[k]).partition('@'); w,t=tg,(t0 or None)
        elif (w,'') in RED and w not in T:   # 重定向词头可以用（语料拼写就是这样）；按主词头检查 tag
            tg,_,t0=N(RED[(w,'')]).partition('@'); t=t if t is not None else (t0 or None); w=tg
        if w not in T:
            if BOOK.search(w) or w.lower() in BOOKS: continue
            print(f'{f}: [[{m.group(0)[2:-2]}]] 总表无此术语词头'); bad+=1; continue
        if t is None and '' not in T[w]: print(f'{f}: [[{w}]] 没有主义项（空 tag），须写 @{"/".join(sorted(T[w]))}'); bad+=1
        if t=='消歧义' and os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','encyclopedia',f'{w}@消歧义.md')): continue
        if t is not None and t not in T[w]: print(f'{f}: [[{w}@{t}]] tag 不存在，可用：{"/".join(sorted(x or "（空）" for x in T[w]))}'); bad+=1
    for m in re.finditer(r'([\u4e00-\u9fff]{1,8})（(\[\[[^\]]+\]\])）',s):
        print(f'{f}: 「{m.group(0)}」中文名与标记并写，应只写标记（如 诸天（[[deva]]）→ 诸[[deva]]）'); bad+=1
    for m in re.finditer(r'\{\{para\|[^}]*\|title=[^}]*\}\}',s):
        print(f'{f}: 「{m.group(0)[:60]}」para 模板不要 title 参数，写 {{{{para|id=…|style=reference}}}}'); bad+=1
    _i = s.find('\n---\n', 4) + 5 if s.startswith('---\n') else 0
    _b = s[_i:]
    for m in re.finditer(r'(?:\{\{para\|[^{}]*\}\})+', _b):
        if not (m.start() > 0 and _b[m.start()-1] in '(（' and m.end() < len(_b) and _b[m.end()] in ')）'):
            print(f'{f}: 「{m.group(0)[:50]}」出处模板两端要加括号 ({{{{para|…}}}})'); bad+=1
    for m in re.finditer(r'《([^《》]{1,40}?)(?:（[^（）《》]{1,80}）)?》', s):
        if m.group(1).strip() in BT: print(f'{f}: 「{m.group(0)}」书名要写术语标记 [[{BT[m.group(1).strip()]}]]'); bad+=1
print('OK' if not bad else f'{bad} 处问题')
sys.exit(1 if bad else 0)
