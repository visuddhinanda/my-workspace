#!/bin/bash
# usage: ph.sh <limit> words...
L=$1; shift
wikipali phrase "$@" --mode fuzzy --json --limit $L --width 300 | python3 -c "
import json,sys,re;j=json.load(sys.stdin);print('count',j.get('count'))
for r in j['rows']: print(r.get('book'),r.get('paragraph'),r.get('title') or r.get('paliTitle'),re.sub('<[^>]+>','',r.get('highlight') or r.get('content',''))[:300]);print()"
sleep 2
