import json,re,sys,collections
d=json.load(open(sys.argv[1]))
print(json.dumps(d[0],ensure_ascii=False)[:400])
