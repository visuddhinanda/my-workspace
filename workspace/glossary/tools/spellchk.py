#!/usr/bin/env python3
# usage: python3 spellchk.py word1 word2 ...   or  python3 spellchk.py -f file
# prints: word<TAB>corpus_total<TAB>matched_forms   (local CST index, same algorithm as WikiPali /v2/case)
import re,csv,glob,sys
S='/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/'
php=open('/home/ubuntu/workspace/mint/api-v13/app/Tools/CaseEnding.php',encoding='utf-8').read()
endpart,unionpart=php.split('public $union')
ending=[(m[0],m[1],float(m[2])) for m in re.findall(r"\['([^']*)',\s*'([^']*)',\s*'[^']*',\s*'[^']*',\s*([\d.]+)\]",endpart)]
union=[(m[0],m[1]) for m in re.findall(r"\['([^']*)',\s*'([^']*)',\s*'[^']*'\]",unionpart)]
def cands(base):
    out=[base];seen={base}
    for e0,e1,c in ending:
        if c<0.2: continue
        L=len(e0)
        if (base[-L:] if L else base)==e0:
            w=base[:len(base)-L]+e1
            for x in [w]+[w[:len(w)-len(s0)]+s1 for s0,s1 in union if w.endswith(s0)]:
                if x not in seen: seen.add(x); out.append(x)
    return out
a=sys.argv[1:]
words=[l.strip() for l in open(a[1],encoding='utf-8') if l.strip()] if a and a[0]=='-f' else a
cm={w:cands(w.lower().replace(' ','').replace('-','')) for w in words}
need=set(x for v in cm.values() for x in v)
idx={}
for f in glob.glob('/home/ubuntu/workspace/clove/pali_word/index/*.csv'):
    for r in csv.reader(open(f,encoding='utf-8')):
        if len(r)>5 and r[1] in need: idx[r[1]]=int(r[3])
for w in words:
    fs=[x for x in cm[w] if x in idx]
    print(f"{w}\t{sum(idx[x] for x in fs)}\t{','.join(fs[:5])}")
