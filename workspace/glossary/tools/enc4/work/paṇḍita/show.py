import json,re,sys
for f in sys.argv[1:]:
  for r in json.load(open(f)):
    t=re.sub('<[^>]+>','',r.get('content',''))
    print('==',r.get('book'),r.get('paragraph'), '\n',t[:int(__import__('os').environ.get('W','1500'))])
