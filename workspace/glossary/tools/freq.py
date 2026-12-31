import json,urllib.request,urllib.parse,threading,os,time,sys
from concurrent.futures import ThreadPoolExecutor
S='/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/'
API='https://next.wikipali.cc/api/v2/case/'
done={}
if os.path.exists(S+'freq.jsonl'):
    for l in open(S+'freq.jsonl',encoding='utf-8'):
        try: x=json.loads(l); done[x['q']]=x
        except: pass
todo=[w.strip() for w in open(S+'allwords.txt',encoding='utf-8') if w.strip() and w.strip() not in done]
lock=threading.Lock(); out=open(S+'freq.jsonl','a',encoding='utf-8')
def get(w):
    q=w.replace(' ','')
    for t in range(3):
        try:
            with urllib.request.urlopen(API+urllib.parse.quote(q),timeout=60) as r:
                d=json.load(r)
            rows=(d.get('data') or {}).get('rows') or []
            pick=next((x for x in rows if x.get('word')==q),rows[0] if rows else None)
            res={'q':w,'lemma':pick.get('word') if pick else None,
                 'total':sum(int(c.get('count') or 0) for c in (pick.get('case') or [])) if pick else 0,
                 'exact':bool(pick and pick.get('word')==q)}
            with lock: out.write(json.dumps(res,ensure_ascii=False)+'\n'); out.flush()
            return
        except Exception as e:
            time.sleep(2+t*3)
    with lock: print('FAIL',w,file=sys.stderr)
with ThreadPoolExecutor(4) as ex: list(ex.map(get,todo))
print('done',len(todo))
