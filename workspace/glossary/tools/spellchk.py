#!/usr/bin/env python3
# usage: python3 spellchk.py word1 word2 ...   or  python3 spellchk.py -f file
# prints: word<TAB>corpus_total<TAB>matched_forms   (local CST index, same algorithm as WikiPali /v2/case)
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pali_forms import cands,load_index
a=sys.argv[1:]
words=[l.strip() for l in open(a[1],encoding='utf-8') if l.strip()] if a and a[0]=='-f' else a
cm={w:cands(w.lower().replace(' ','').replace('-','')) for w in words}
need=set(x for v in cm.values() for x in v)
idx=load_index(need)
for w in words:
    fs=[x for x in cm[w] if x in idx]
    print(f"{w}\t{sum(idx[x] for x in fs)}\t{','.join(fs[:5])}")
