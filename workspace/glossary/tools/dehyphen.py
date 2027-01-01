#!/usr/bin/env python3
"""用户 2027-01-01：所有词头一律不要连字符。去掉词头里的 '-'：
- 去连字符后的词头已存在：连字符词头若只是重定向或内容被覆盖则删除；若有对方没有的义项（按 tag+中文）则补进对方。
- 不存在：直接改名。重定向指向去连字符后等于自身的，删除。
同步：百科标记、auto_match_decisions.tsv、tc_redo/queue.txt。"""
import sys,os,re,glob,fcntl,datetime
T=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,T); import master_edit as M
lk=open('/tmp/master_edit.lock','w'); fcntl.flock(lk,fcntl.LOCK_EX)
h,R,t=M.load(); log=[]; mp={}
heads={r[1] for r in R}
for w in sorted({r[1] for r in R if '-' in r[1]}):
    nw=w.replace('-',''); mp[w]=nw
    O=[r for r in R if r[1]==w]; X=[r for r in R if r[1]==nw]
    if X:
        have={(r[3],r[5]) for r in X}
        add=[r for r in O if not r[4] and (r[3],r[5]) not in have]
        for r in O: R.remove(r)
        if add:
            i=R.index(X[-1])+1
            for r in add: r[1]=nw; r[2]=X[0][2] if X[0][2] else r[2]
            R[i:i]=add
        log.append((w,'merge',nw,len(add)))
    else:
        for r in O: r[1]=nw
        log.append((w,'rename',nw,0))
for r in list(R):
    if r[4] and '-' in r[4]: r[4]=r[4].replace('-','')
    if r[4] and r[4].split('@')[0]==r[1]: R.remove(r)
M.save(h,R,t)
open(M.LOG,'a',encoding='utf-8').writelines(f'{datetime.date.today()}\t{a}\t*\tdehyphen-{b}\t{c}\t用户：词头一律不要连字符（补入义项 {n}）\t1\n' for a,b,c,n in log)
c=0
for f in glob.glob(T+'/../encyclopedia/*.md'):
    s=open(f,encoding='utf-8').read()
    u=re.sub(r'\[\[([^\]@|]+)((?:@[^\]|]*)?(?:\|[^\]]*)?)\]\]',lambda m:'[['+m.group(1).replace('-','')+m.group(2)+']]' if '-' in m.group(1) else m.group(0),s)
    if u!=s: open(f,'w',encoding='utf-8').write(u); c+=1
for fn in ['auto_match_decisions.tsv','tc_redo/queue.txt']:
    p=T+'/'+fn; L=open(p,encoding='utf-8').read().splitlines()
    out=[]; seen=set()
    for l in L:
        x=l.split('\t'); x[0]=x[0].replace('-','')
        if x[0] in seen: continue
        seen.add(x[0]); out.append('\t'.join(x))
    open(p,'w',encoding='utf-8').write('\n'.join(out)+'\n')
import collections
print(collections.Counter(b for a,b,c,n in log),'补义项',sum(n for *_,n in log),'百科文件',c)
