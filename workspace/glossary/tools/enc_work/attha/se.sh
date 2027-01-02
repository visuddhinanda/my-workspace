#!/bin/bash
# usage: se.sh name limit forms [extra args]
n=$1; l=$2; f=$3; shift 3
wikipali search "$f" --json --limit $l --width 300 "$@" > q_$n.json 2> q_$n.err; sleep 2
python3 - "$n" <<'PY'
import json,re,sys
d=json.load(open(f'q_{sys.argv[1]}.json'))
print('==',sys.argv[1],d.get('count'))
for r in d['rows']:
    print(r['book'],r['paragraph'],r['path'][0]['title'] if r.get('path') else '','|',r.get('paliTitle'),'|',re.sub(r'<[^>]+>','',r.get('highlight',''))[:280])
PY
