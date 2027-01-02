import json,re,sys
T=json.load(open(sys.argv[2]))
md=open(sys.argv[1]).read()
bad=0
for q in re.findall(r'\*([^*]+)\*',md):
    ok=[k for k,t in T.items() if q in t]
    print('OK ' if ok else 'BAD',ok,q[:60]); bad+= not ok
print('bad',bad)
