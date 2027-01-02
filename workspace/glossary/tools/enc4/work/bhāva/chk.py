import re,sys
def norm(s):
    s=s.replace('**','').replace('‘','').replace('’','').replace("'",'')
    s=re.sub(r'\[[A-Z]\d\.\d+\]','',s)
    s=re.sub(r'\[\d+-\d+\]','',s)
    s=re.sub(r'\s+',' ',s)
    s=re.sub(r' ([,.;?!–])',r'\1',s)
    return s.lower()
src=norm(open(sys.argv[1]).read())
for f in sys.argv[2:]:
    for q in re.findall(r'\*([^*]+)\*',open(f).read()):
        if not re.search(r'[āīūṃṅñṭḍṇḷ]|[a-z]{4}',q): continue
        ok=norm(q) in src
        print('OK ' if ok else 'BAD', f.split('/')[-1], q[:70])
