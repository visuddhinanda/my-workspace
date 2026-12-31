import json,subprocess,sys,time,os
# usage: fetch2.py <word> <lemma1+lemma2> [N]
W=sys.argv[1]; LS=sys.argv[2].split('+'); N=int(sys.argv[3]) if len(sys.argv)>3 else 60
D=f'/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/enc_work/{W}'; os.makedirs(D,exist_ok=True)
def run(args):
    for t in range(3):
        r=subprocess.run(['wikipali']+args,capture_output=True,text=True); time.sleep(2)
        try: return json.loads(r.stdout)
        except Exception: print('ERR',args,r.stderr[:200],flush=True); time.sleep(5)
    return None
dist=[];bold=[];allr=[];cnt=0
for L in LS:
    key=['--lemma',L]
    dist.append(run(['dist']+key+['--json','--limit','40']))
    off=0
    while True:
        j=run(['search']+key+['--bold','--json','--limit','100','--offset',str(off),'--width','10'])
        if not j: break
        bold+=j['rows']; off+=100
        if off>=j['count'] or not j['rows']: break
    j=run(['search']+key+['--json','--limit',str(N),'--width','10'])
    if j: allr+=j['rows']; cnt+=j['count']
seen=set(); b2=[]
for r in bold:
    k=(r['book'],r['paragraph'])
    if k not in seen: seen.add(k); b2.append(r)
json.dump(dist,open(f'{D}/dist.json','w'),ensure_ascii=False)
json.dump({'bold':b2,'all':allr,'allcount':cnt},open(f'{D}/search.json','w'),ensure_ascii=False)
print(W,'bold',len(b2),'all',len(allr),'count',cnt,flush=True)
