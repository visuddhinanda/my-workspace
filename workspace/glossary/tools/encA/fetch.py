import json,subprocess,sys,time,os
# usage: fetch.py <word> <lemma-or-forms> [N] [mode=lemma|forms] [extra search args...]
W=sys.argv[1]; L=sys.argv[2]; N=int(sys.argv[3]) if len(sys.argv)>3 else 60
mode=sys.argv[4] if len(sys.argv)>4 else 'lemma'
extra=sys.argv[5:]
D=f'/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/enc_work/{W}'; os.makedirs(D,exist_ok=True)
def run(args):
    r=subprocess.run(['wikipali']+args,capture_output=True,text=True); time.sleep(2)
    try: return json.loads(r.stdout)
    except Exception: print('ERR',args,r.stderr[:300]); return None
key=['--lemma',L] if mode=='lemma' else [L]
if not os.path.exists(f'{D}/dist.json'):
    json.dump(run(['dist']+key+['--json','--limit','40']),open(f'{D}/dist.json','w'),ensure_ascii=False)
bold=[];off=0
while True:
    j=run(['search']+key+['--bold','--json','--limit','50','--offset',str(off)]+extra)
    if not j: break
    bold+=j['rows']; off+=50
    if off>=j['count'] or not j['rows'] or off>=400: break
print('bold',len(bold),'count',j and j['count'])
j=run(['search']+key+['--json','--limit',str(N)]+extra)
allr=j['rows'] if j else []
print('all count',j and j['count'],'got',len(allr))
json.dump({'bold':bold,'all':allr,'allcount':j and j['count']},open(f'{D}/search.json','w'),ensure_ascii=False)
