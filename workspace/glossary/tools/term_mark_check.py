#!/usr/bin/env python3
"""校验术语标记：python3 term_mark_check.py 原文件 新文件
检查：斜体巴利、{{...}} 模板、frontmatter 非 summary 字段不变；新增的 [[w]]/[[w@tag]] 存在于总表（tag 存在）。退出码 0=通过。"""
import sys,re,os,collections,unicodedata
D=os.path.dirname(os.path.abspath(__file__))
N=lambda s:unicodedata.normalize('NFC',s)
a=N(open(sys.argv[1],encoding='utf-8').read()); b=N(open(sys.argv[2],encoding='utf-8').read())
err=[]
def fm(t):
    m=re.match(r'---\n(.*?)\n---\n',t,re.S); return m.group(1) if m else ''
for k in ('word','meaning','quality','content_type'):
    fa=re.search(rf'^{k}:.*$',fm(a),re.M); fb=re.search(rf'^{k}:.*$',fm(b),re.M)
    if (fa and fa.group(0))!=(fb and fb.group(0)): err.append(f'frontmatter {k} 改变')
for pat,name in [(r'\{\{[^}]*\}\}','模板'),(r'\*[^*\n]+\*','斜体巴利')]:
    if collections.Counter(re.findall(pat,a))!=collections.Counter(re.findall(pat,b)): err.append(name+'改变')
M=collections.defaultdict(set)
for l in open(D+'/../master-terms.md',encoding='utf-8'):
    if re.match(r'^\| \d+ \|',l):
        p=[x.strip() for x in l.strip().strip('|').split('|')]
        M[N(p[1])].add(p[3])
bad=[]
old=set(re.findall(r'\[\[([^\]|]+?)\]\]',a))
for m in re.findall(r'\[\[([^\]|]+?)\]\]',b):
    if m in old: continue
    w,_,t=m.partition('@')
    if w not in M: bad.append(m+'（无此词头）')
    elif t and t not in M[w]: bad.append(m+'（无此 tag）')
if bad: err.append('标记不在总表：'+'、'.join(sorted(set(bad))[:20]))
na=len(re.findall(r'\[\[',a)); nb=len(re.findall(r'\[\[',b))
print(f'标记 {na} → {nb}')
if err: print('FAIL：'+'；'.join(err)); sys.exit(1)
print('PASS')
