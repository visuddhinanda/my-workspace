#!/bin/bash
# usage: get.sh name coord...
n=$1; shift
wikipali get "$@" --json > g_$n.json 2> g_$n.err; sleep 2
python3 - "$n" <<'PY'
import json,re,sys,os
n=sys.argv[1]
d=json.load(open(f'g_{n}.json'))
P=json.load(open('paras.json')) if os.path.exists('paras.json') else {}
new={}
for r in d:
    k=f"{r['book']}-{r['paragraph']}"
    new.setdefault(k,[]).append(re.sub(r'<[^>]+>','',r.get('content') or ''))
for k,v in new.items():
    P[k]=' '.join(v); print(k, P[k][:int(os.environ.get('W','1500'))]); print()
json.dump(P,open('paras.json','w'),ensure_ascii=False,indent=0)
PY
