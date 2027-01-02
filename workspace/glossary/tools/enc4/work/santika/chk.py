import re,glob,sys
def norm(s):
    s=re.sub(r'\[[A-Z]\d+\.\d+\]','',s); s=s.replace('**','')
    s=re.sub(r'^\s*\[\d+-\d+\]\s*','',s,flags=re.M)
    s=re.sub(r'\s+',' ',s)
    s=re.sub(r' ([,.;?!’”:])',r'\1',s); s=re.sub(r'([‘“]) ',r'\1',s)
    s=s.replace('‘‘','“').replace('’’','”')
    return s
src=norm(' '.join(open(f).read() for f in glob.glob('*.txt')))
md=open(sys.argv[1]).read()
for q in re.findall(r'\*([^*]+)\*',md):
    parts=[p.strip() for p in re.split(r'…\s*pe\s*…',q)]
    ok=all(norm(p) in src for p in parts)
    if not ok: print('MISS',q)
print('done')
