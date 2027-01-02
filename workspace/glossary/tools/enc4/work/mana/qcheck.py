import re,glob,sys
src=''.join(open(f).read() for f in glob.glob(sys.argv[1]+'/g_*.txt')+glob.glob(sys.argv[1]+'/ch_*.txt'))
def norm(s):
    s=s.replace('**','');s=re.sub(r'\[[MVPT]\d+\.\d+\]','',s);s=re.sub(r'<[^>]+>','',s)
    return re.sub(r'[^\w]','',s.lower()).replace('pe','')
S=norm(src)
md=open(sys.argv[2]).read()
for q in re.findall(r'“\*(.+?)\*”',md):
    print('OK ' if norm(q) in S else 'BAD', q[:70])
