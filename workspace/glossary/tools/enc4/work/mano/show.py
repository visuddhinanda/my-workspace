import json,re,sys
d=json.load(open(sys.argv[1]));print(d["count"])
for r in d["rows"][:int(sys.argv[2])]: print(r["book"],r["paragraph"],r["path"][0]["title"],"|",re.sub("<[^>]+>","",r.get("highlight",""))[:160])
