#!/usr/bin/env python3
"""从本地 CST 句子库为每个词随机抽样 N 条上下文（KWIC），用于估计术语用法占比。
用法：python3 kwic_sample.py 词表文件 N > 结果.jsonl   （每行 {word, total, samples:[[book-para, 片段]]}）
词形取 dist.jsonl 的 forms（无则本地生成）；随机种子固定，可复现。"""
import sys,os,re,glob,csv,json,collections,unicodedata,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pali_forms import cands,norm
D=os.path.dirname(os.path.abspath(__file__)); G=os.path.dirname(D)
words=[norm(l.strip()) for l in open(sys.argv[1],encoding='utf-8') if l.strip()]; N=int(sys.argv[2])
from pali_forms import load_dist_forms,word_forms
import re as _re
df,own=load_dist_forms(G+'/snapshots/dist.jsonl')
terms=set()
for l in open(G+'/master-terms.md',encoding='utf-8'):
    if _re.match(r'^\| \d+ \|',l):
        p=[x.strip() for x in l.strip().strip('|').split('|')]
        if p[2] not in ('','0') and p[3]!='非术语': terms.add(norm(p[1]))
fmap=collections.defaultdict(set)
for w in words:
    for f in word_forms(w,df,own,terms): fmap[f].add(w)
rnd=random.Random(42); seen=collections.Counter(); res=collections.defaultdict(list)
TOK=re.compile(r"[a-zāīūṃṅñṭḍṇḷ]+")
for f in sorted(glob.glob('/home/ubuntu/workspace/clove/pali_sentence/data/x*')):
    for r in csv.reader(open(f,encoding='utf-8')):
        if len(r)<9: continue
        t=unicodedata.normalize('NFC',r[8].lower())
        for m in TOK.finditer(t):
            for w in fmap.get(m.group(0),()):
                seen[w]+=1; k=seen[w]
                s=(f'{r[1]}-{r[2]}', t[max(0,m.start()-60):m.start()]+'【'+m.group(0)+'】'+t[m.end():m.end()+60])
                if len(res[w])<N: res[w].append(s)
                else:
                    j=rnd.randrange(k)
                    if j<N: res[w][j]=s
for w in words: print(json.dumps({'word':w,'total':seen[w],'samples':res[w]},ensure_ascii=False))
