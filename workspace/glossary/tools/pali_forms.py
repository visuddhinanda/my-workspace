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
