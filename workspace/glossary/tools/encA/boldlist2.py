import json,re,sys,collections,os
sys.path.insert(0,'/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/encA'); from cn import name
# usage: boldlist.py <word> ; replaces <<BOLDLIST>> in draft.md with grouped list of bold hits not yet cited
W=sys.argv[1]; D=f'/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/enc_work/{W}'
s=open(f'{D}/draft.md').read(); S=json.load(open(f'{D}/search.json'))
used=set(re.findall(r'\{\{p\|(\d+-\d+)\}\}',s))
g=collections.OrderedDict()
rows=sorted(S['bold']+(S['all'] if os.environ.get('ALL') else []),key=lambda r:(r['book'],r['paragraph']))
for r in rows:
    k=f"{r['book']}-{r['paragraph']}"
    if k in used: continue
    used.add(k)
    g.setdefault(name(r['book'],r['paragraph']),collections.OrderedDict()).setdefault(r['paliTitle'] or '—',[]).append(k)
out=[]
for b,chs in g.items():
    parts=[f"{ch}{''.join('{{p|%s}}'%k for k in ks)}" for ch,ks in chs.items()]
    out.append(f"- 《{b}》：" + '；'.join(parts) + '。')
n=sum(len(ks) for chs in g.values() for ks in chs.values())
s=s.replace('<<BOLDLIST>>','\n'.join(out)); s=s.replace('<<BOLDN>>',str(n))
open(f'{D}/draft2.md','w').write(s); print('listed',n)
