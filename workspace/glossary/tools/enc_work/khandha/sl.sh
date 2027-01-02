#!/bin/bash
# usage: sl.sh name limit tags
n=$1; l=$2; t=$3
wikipali search --lemma khandha --tags "$t" --json --limit $l --width 260 > s_$n.json 2> s_$n.err; sleep 2
python3 - "$n" <<'PY'
import json,re,sys
d=json.load(open(f's_{sys.argv[1]}.json'))
print('==',sys.argv[1],d.get('count'))
for r in d['rows']:
    print(r['book'],r['paragraph'],r['path'][0]['title'] if r.get('path') else '','|',r.get('paliTitle'),'|',re.sub(r'<[^>]+>','',r.get('highlight',''))[:240])
PY
