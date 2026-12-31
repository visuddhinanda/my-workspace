import json,re,sys
sys.path.insert(0,'/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/encA'); from cn import name
# usage: digest.py <word> <regex> [bold|all|both] [win]
W=sys.argv[1]; rx=re.compile(sys.argv[2],re.I); which=sys.argv[3] if len(sys.argv)>3 else 'bold'; win=int(sys.argv[4]) if len(sys.argv)>4 else 300
D=f'/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/enc_work/{W}'
T=json.load(open(f'{D}/texts.json')); S=json.load(open(f'{D}/search.json'))
rows=S['bold'] if which=='bold' else S['all'] if which=='all' else S['bold']+S['all']
seen=set()
for r in rows:
    k=f"{r['book']}-{r['paragraph']}"
    if k in seen: continue
    seen.add(k); t=T.get(k,'??')
    ms=[m.start() for m in rx.finditer(t)] or [0]
    i=ms[0]
    print(f"## {k} {name(r['book'],r['paragraph'])} | {r['paliTitle']}\n {t[max(0,i-win//3):i+win]}\n")
