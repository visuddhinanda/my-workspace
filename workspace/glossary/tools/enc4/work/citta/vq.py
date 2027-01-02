import re,sys,os,unicodedata
W='/mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/tools/enc4/work/citta/txt/'
C='/mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/tools/para_cache/'
def src(pid):
    for d in (W,C):
        f=d+pid+'.txt'
        if os.path.exists(f): return open(f).read()
    return None
def norm(t):
    t=re.sub(r'[MVPT]\d+\.\d+','',unicodedata.normalize('NFC',t)).lower()
    t=re.sub(r'\[[^\]]*\]','',t); t=re.sub(r'\([^)]*\)','',t)
    t=re.sub(r'[^a-zāīūṅñṭḍṇḷṃ]+',' ',t)
    return ' '.join(t.split())
bad=0
for f in sys.argv[1:]:
    s=open(f).read()
    # cleanup spacing inside italics
    def fix(m):
        q=m.group(1)
        q=re.sub(r'\s+([,.;:?!’])',r'\1',q); q=re.sub(r'([‘“])\s+',r'\1',q)
        q=q.replace('‘‘','“').replace('’’','”'); q=re.sub(r'\s{2,}',' ',q)
        q=re.sub(r'”\s+ti\b','” ti',q)
        return '*'+q+'*'
    s=re.sub(r'\*([^*\n]+)\*',fix,s); open(f,'w').write(s)
    for m in re.finditer(r'\*([^*\n]+)\*',s):
        q=m.group(1); rest=s[m.end():]
        n=re.search(r'\{\{para\|id=(\d+-\d+)',rest)
        if not n: print(f,'NO CITE',q[:50]); bad+=1; continue
        pid=n.group(1); t=src(pid)
        if t is None: print(f,'NO SRC',pid); bad+=1; continue
        T=norm(t)
        for seg in re.split(r'…\s*pe\s*…|…|\.\.\.',q):
            sg=norm(seg)
            if len(sg)<4: continue
            if sg not in T:
                # try any cited para in file
                alt=[p for p in set(re.findall(r'id=(\d+-\d+)',s)) if src(p) and sg in norm(src(p))]
                print(f,'MISS',pid,'|',seg[:70],'| found in',alt); bad+=1
print('bad',bad)
