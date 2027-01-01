#!/bin/bash
# usage: ph.sh name N words...   (fuzzy phrase search, top N shown)
n=$1; k=$2; shift 2
wikipali phrase --mode fuzzy --json --limit 12 --width 200 "$@" > "p_$n.json" 2>"p_$n.err"; sleep 2
python3 - "$n" "$k" <<'PY'
import json,re,sys
try: d=json.load(open(f'p_{sys.argv[1]}.json'))
except Exception as e: print('ERR',open(f'p_{sys.argv[1]}.err').read()[:300]); sys.exit()
rows=d['rows'] if isinstance(d,dict) else d
print('##',sys.argv[1],len(rows))
for r in rows[:int(sys.argv[2])]:
    h=' '.join(re.sub(r'<[^>]+>','',r.get('highlight') or r.get('content') or '').split())
    t=r['path'][0]['title'] if r.get('path') else ''
    print(f"{r['book']}-{r['paragraph']} [{t}|{(r.get('paliTitle') or '')[:25]}] {h[:170]}")
PY
