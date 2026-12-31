import json,re,sys
w=sys.argv[1]; doc_map=json.loads(sys.argv[2])
P=json.load(open(f'enc_work/{w}/paras.json')); M=json.load(open(f'enc_work/{w}/meta.json'))
g=json.load(open(f'enc_work/{w}/extra.json'))
paras={}
for s in g: paras.setdefault(f"{s['book']}-{s['paragraph']}",[]).append(s)
for k,ss in paras.items():
    ss.sort(key=lambda s:s['word_start'])
    P[k]=' '.join(re.sub(r'\s+',' ',re.sub(r'[A-Z]\d+\.\d+','',re.sub(r'<[^>]+>','',s['content']))).strip() for s in ss)
    if k not in M: M[k]={'bold':False,'rank':None,'doc':doc_map[k.split('-')[0]],'chapter':'(extra get)','path':[doc_map[k.split('-')[0]]]}
json.dump(P,open(f'enc_work/{w}/paras.json','w'),ensure_ascii=False,indent=0)
json.dump(M,open(f'enc_work/{w}/meta.json','w'),ensure_ascii=False,indent=0)
print(len(P),len(M))
