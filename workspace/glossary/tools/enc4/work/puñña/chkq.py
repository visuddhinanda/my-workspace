import json,re,sys
d=json.load(open('/mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/tools/enc4/work/puñña/clean.json'))
s=open(sys.argv[1]).read()
bad=0
for m in re.finditer(r'\*([^*]+)\*',s):
    q=m.group(1).strip()
    # find following para id
    rest=s[m.end():m.end()+2000]
    ids=re.findall(r'para\|id=(\d+-\d+)',rest)[:3]
    ok=any(q in d.get(i,'') for i in ids) or any(q in v for v in d.values())
    if not ok: bad+=1; print('NOT FOUND:',q[:100],ids)
print('quotes bad',bad)
