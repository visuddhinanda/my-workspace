#!/bin/bash
# usage: se.sh name N [search args...]   (search, top N shown, 170 chars)
n=$1; k=$2; shift 2
wikipali search --json --width 220 "$@" > "q_$n.json" 2>"q_$n.err"; sleep 2
python3 - "$n" "$k" <<'PY'
import json,re,sys
try: d=json.load(open(f'q_{sys.argv[1]}.json'))
except Exception as e: print('ERR',open(f'q_{sys.argv[1]}.err').read()[:300]); sys.exit()
rows=d['rows']
print('##',sys.argv[1],d.get('count'))
for r in rows[:int(sys.argv[2])]:
    h=' '.join(re.sub(r'<[^>]+>','',r.get('highlight') or '').split())
    t=r['path'][0]['title'] if r.get('path') else ''
    print(f"{r['book']}-{r['paragraph']} [{t[:22]}|{(r.get('paliTitle') or '')[:22]}] {h[:190]}")
PY
