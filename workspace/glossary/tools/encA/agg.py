import json,subprocess,sys,time,os
W=sys.argv[1]; L=sys.argv[2]
D=f'/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/enc_work/{W}'
rows=[];off=0
while True:
    r=subprocess.run(['wikipali','search','--lemma',L,'--json','--limit','100','--offset',str(off),'--width','10'],capture_output=True,text=True); time.sleep(2)
    j=json.loads(r.stdout); rows+=j['rows']; off+=100
    print(off,len(j['rows']),j['count'],flush=True)
    if off>=j['count'] or not j['rows']: break
json.dump(rows,open(f'{D}/allhits.json','w'),ensure_ascii=False)
