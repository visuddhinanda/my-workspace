# usage: s.sh out forms [extra args]
out=$1; shift
wikipali search "$@" --json > $out; sleep 2
python3 - $out <<'P'
import json,re,sys
d=json.load(open(sys.argv[1]));print('count',d['count'])
for r in d['rows']:
  h=re.sub('<[^>]+>','',r.get('highlight',''))
  print(r['book'],r['paragraph'],r['path'][0]['title'][:28],'|',r.get('paliTitle','')[:25],'|',h[:200].replace('\n',' '))
P
