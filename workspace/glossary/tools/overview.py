import json,sys,re
w=sys.argv[1]; pat=sys.argv[2] if len(sys.argv)>2 else w[:-1]
p=json.load(open(f'enc_work/{w}/paras.json')); m=json.load(open(f'enc_work/{w}/meta.json'))
for k,v in m.items():
    t=p.get(k,'')
    i=t.lower().find(pat.lower())
    print(('B ' if v['bold'] else '  ')+k, v['doc'],'|',v['chapter'],'|',t[max(0,i-200):i+300])
