import json,subprocess,sys,time,os
# usage: get.py <word> [extra coords b:p ...]  -> fetches coords of search.json + extras into get_N.json
W=sys.argv[1]; D=f'/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/enc_work/{W}'
s=json.load(open(f'{D}/search.json'))
co=[f"{r['book']}:{r['paragraph']}" for r in s['bold']+s['all']]+sys.argv[2:]
have=set()
import glob
for f in glob.glob(f'{D}/get*.json'):
    for r in json.load(open(f)): have.add(f"{r['book']}:{r['paragraph']}")
co=[c for c in dict.fromkeys(co) if c not in have]
i=len(glob.glob(f'{D}/get*.json'))
for k in range(0,len(co),40):
    r=subprocess.run(['wikipali','get']+co[k:k+40]+['--json'],capture_output=True,text=True); time.sleep(2)
    j=json.loads(r.stdout)
    rows=j if isinstance(j,list) else j.get('rows',j)
    json.dump(rows,open(f'{D}/get_{i}.json','w'),ensure_ascii=False); i+=1
print('fetched',len(co))
