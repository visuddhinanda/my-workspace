#!/bin/bash
# usage: sb.sh name limit book
wikipali search --lemma khandha --book $3 --json --limit $2 --width 220 2>/dev/null | sed -n '/^{/,$p' > b_$1.json; sleep 2
python3 - "$1" <<'PY'
import json,re,sys
d=json.load(open(f'b_{sys.argv[1]}.json'))
print('==',sys.argv[1],d.get('count'))
for r in d['rows']: print(r['book'],r['paragraph'],r.get('paliTitle'),'|',re.sub(r'<[^>]+>','',r['highlight'])[:200])
PY
