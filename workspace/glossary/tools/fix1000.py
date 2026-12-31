import glob,re
STY=[('布萨','伍波萨他'),('比丘','比库'),('优婆塞','近事男'),('优婆夷','近事女'),('提婆达多','天赐')]
def sty(s):
    for a,b in STY: s=s.replace(a,b)
    return s
R={}
for l in open('c1000_review.tsv',encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if len(p)>=2 and p[1]!='OK': R[p[0]]=(p[1],sty(p[2] if len(p)>2 else ''))
def senses(d):
    out=[]
    for x in re.split('；',d):
        if ':' in x: t,z=x.split(':',1); out.append((t.strip(),z.strip()))
    return out
log=[]
for d in ['abhi','bud','pn']:
    for f in sorted(glob.glob(f'out/{d}/*.tsv')):
        rows=[l.rstrip('\n').split('\t') for l in open(f,encoding='utf-8')]
        cnt={}
        for p in rows: cnt[p[0]]=cnt.get(p[0],0)+1
        out=[]
        for p in rows:
            w=p[0]
            if w not in R or p[1]!='1' or cnt[w]!=1: out.append(p); continue
            v,det=R[w]; ex=p[4]
            if w=='pañcavokāra': out.append([w,'1','','五蕴有',ex]); log.append((d,w,'fix')); continue
            if v=='非术语':
                z=p[3] if w not in('rūpassa','siyanti','sava','balakkāra') else det.split('"')[1] if '"' in det else det
                if w=='sava': z='流出'
                if w=='balakkāra': z='强迫'
                out.append([w,'0','非术语',z,'普通词，不是术语。'])
            elif v=='有时术语':
                nz=det.split('（')[0]
                out.append([w,'3','专名' if d=='pn' else '',p[3],ex]); out.append([w,'3','非术语',nz,f'泛指{nz}时不是术语。'])
            elif v in('有歧义','有时术语且有歧义'):
                ss=senses(det); nt=[s for s in ss if s[0]=='非术语']; tm=[s for s in ss if s[0]!='非术语']
                if d=='pn' or len(tm)<2:
                    if nt and d=='pn':
                        out.append([w,'3','专名',p[3],ex]); out.append([w,'3','非术语',nt[0][1],f'泛指{nt[0][1]}时不是术语。'])
                    else: out.append(p); log.append((d,w,'skip')); continue
                else:
                    c='4' if nt else '2'
                    for t,z in tm: out.append([w,c,t,z,ex if z==p[3] else f'{t}义：{z}。'])
                    for t,z in nt: out.append([w,c,'非术语',z,f'泛指{z}时不是术语。'])
            log.append((d,w,v))
        open(f,'w',encoding='utf-8').write(''.join('\t'.join(p)+'\n' for p in out))
import collections
print(collections.Counter((a,c) for a,b,c in log))
print([x for x in log if x[2]=='skip'])
