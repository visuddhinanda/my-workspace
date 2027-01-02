#!/bin/bash
# usage: ph.sh name limit words...
n=$1; l=$2; shift 2
wikipali phrase "$@" --mode fuzzy --json --limit $l --width 260 > p_$n.json 2> p_$n.err; sleep 2
python3 - "$n" <<'PY'
import json,re,sys
d=json.load(open(f'p_{sys.argv[1]}.json'))
rows=d['rows'] if isinstance(d,dict) else d
print('==',sys.argv[1],d.get('count') if isinstance(d,dict) else '')
for r in rows:
    print(r['book'],r['paragraph'],r['path'][0]['title'] if r.get('path') else '','|',r.get('paliTitle'),'|',re.sub(r'<[^>]+>','',r.get('highlight',''))[:240])
PY
