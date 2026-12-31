import sys; sys.path.insert(0,'/home/ubuntu/workspace/my-workspace/workspace/glossary/tools'); from lib import *
w=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 60
d=lj(f'{W}/{w}/dist.json')
print('DIST:', '; '.join(f"{r['paliTitle']}({r['book']}):{r['count']}" for r in d['rows'][:25]))
for f in ['bold','all']:
    d=lj(f'{W}/{w}/{f}.json'); print(f'--{f} count={d["count"]}')
    for r in d['rows'][:n]:
        hl=re.sub('<[^>]+>','',r['highlight'])[:150]
        print(f"{r['book']}-{r['paragraph']} [{r['path'][0]['title']}] {r['paliTitle'][:40]} | {hl}")
