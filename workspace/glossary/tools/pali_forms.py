"""巴利词形工具：由词干生成变格候选（与 WikiPali /v2/case 同算法），读本地 CST 词频索引。"""
import os,csv,glob,unicodedata
D=os.path.dirname(os.path.abspath(__file__))
CST_INDEX='/home/ubuntu/workspace/clove/pali_word/index/*.csv'
def _rows(p):
    return [l.rstrip('\n').split('\t') for l in open(p,encoding='utf-8') if l.strip() and not l.startswith('#')]
ENDING=[(a,b,float(c)) for a,b,_,_,c in _rows(D+'/case_ending.tsv')]
UNION=[(a,b) for a,b,_ in _rows(D+'/case_union.tsv')]
def norm(w): return unicodedata.normalize('NFC',w.lower().replace(' ','').replace('-',''))
def cands(base,minconf=0.2):
    out=[base];seen={base}
    for e0,e1,c in ENDING:
        if c<minconf: continue
        L=len(e0)
        if (base[-L:] if L else base)==e0:
            w=base[:len(base)-L]+e1
            for x in [w]+[w[:len(w)-len(s0)]+s1 for s0,s1 in UNION if w.endswith(s0)]:
                if x not in seen: seen.add(x); out.append(x)
    return out
def load_index(need=None):
    """返回 {词形: 词次}；need 给定时只取其中的词形。"""
    idx={}
    for f in glob.glob(CST_INDEX):
        for r in csv.reader(open(f,encoding='utf-8')):
            if len(r)>5 and (need is None or r[1] in need): idx[r[1]]=int(r[3])
    return idx

def common_prefix(a,b):
    n=0
    for x,y in zip(a,b):
        if x!=y: break
        n+=1
    return n

def load_dist_forms(path=None):
    """分布快照（snapshots/words/*.jsonl 中 src=dist）→ ({词: [词形]}, {词形: {认领它的词}})"""
    import json,collections,snap
    df={}; own=collections.defaultdict(set)
    for l in snap.lines('dist'):
        d=json.loads(l); w=norm(d['word']); fs=[norm(x) for x in d.get('forms') or []]
        df[w]=fs
        for f in fs: own[f].add(w)
    return df,own

def word_forms(w,df,own,terms):
    """词 w 的词形集合（用于匹配/抽样）。
    - 词形须与 w 共享前缀 ≥ max(2, len(w)-2)（排除代词类整体替换与别的词的变格，如 santati→santo）。
    - 去掉被别的词认领、且更可能属于那个词的形式：该形式就是那个词的词头，
      或那个词不是术语且与该形式的公共前缀不短于 w 的。别的术语同形则保留（由 tag 区分）。"""
    F={f for f in set(cands(w))|set(df.get(w,[])) if common_prefix(f,w)>=max(2,len(w)-2)}|{w}
    out=set()
    for f in F:
        if f!=w:
            bad=False
            for w2 in own.get(f,()):
                if w2==w: continue
                if f==w2 or (w2 not in terms and common_prefix(f,w2)>=common_prefix(f,w)): bad=True; break
            if bad: continue
        out.add(f)
    return out
