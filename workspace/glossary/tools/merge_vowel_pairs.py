#!/usr/bin/env python3
"""用法：python3 merge_vowel_pairs.py pairs.tsv（每行 保留词<TAB>变体[<TAB>REPL=用变体的行替换保留词的行]）。
用户 2027-01-01：只差词尾长短音、意思一样的是同一个词 → 删去变体词条（不留重定向），独有义项并入保留词。
同时把百科中的 [[变体]] / [[变体@tag]] 改成保留词，自动匹配表同步。"""
import sys,os,re,glob,fcntl,datetime
T=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,T); import master_edit as M
PAIRS=[(k,v) for k,v in [l.split('	')[:2] for l in open(sys.argv[1],encoding='utf-8').read().splitlines() if l.strip()]]
REPL={l.split('	')[0] for l in open(sys.argv[1],encoding='utf-8').read().splitlines() if l.count('	')>=2 and l.split('	')[2]=='REPL'}
ADD={'kiriya':[('语法','','动作','语法书中指动词所表的动作。')],'dhammasaṅgaṇī':[('建筑','','法集堂','阿努拉德普勒城中的建筑')]} if False else {}
lk=open('/tmp/master_edit.lock','w'); fcntl.flock(lk,fcntl.LOCK_EX)
h,rows,t=M.load(); log=[]
for keep,var in PAIRS:
    K=[r for r in rows if r[1]==keep]; V=[r for r in rows if r[1]==var]
    if not K or not V: print('缺',keep,var); continue
    for r in V: rows.remove(r)
    if keep in REPL:
        i=rows.index(K[0])
        for r in K: rows.remove(r)
        new=[['',keep]+r[2:7]+K[0][7:11] for r in V]; rows[i:i]=new; K=new
    i=rows.index(K[-1])+1
    for tg,rd,zh,ex in ADD.get(keep,[]):
        rows.insert(i,['',keep,K[0][2],tg,rd,zh,ex]+K[0][7:11]); i+=1
    log.append(f'{datetime.date.today()}\t{var}\t*\tcat\tDEL\t用户：词尾长短音变体，并入 {keep}\t{len(V)}\n')
M.save(h,rows,t); open(M.LOG,'a',encoding='utf-8').writelines(log)
mp={v:k for k,v in PAIRS}
n=0
for f in glob.glob(T+'/../encyclopedia/*.md'):
    s=open(f,encoding='utf-8').read()
    u=re.sub(r'\[\[([^\]@|]+)(@[^\]|]*)?(\|[^\]]*)?\]\]',lambda m:'[['+mp.get(m.group(1),m.group(1))+(m.group(2) or '')+(m.group(3) or '')+']]',s)
    if u!=s: open(f,'w',encoding='utf-8').write(u); n+=1
L=[l.rstrip('\n').split('\t') for l in open(T+'/auto_match_decisions.tsv',encoding='utf-8')]
have={x[0] for x in L}
L=[x if x[0] not in mp else ([mp[x[0]]]+x[1:] if mp[x[0]] not in have else None) for x in L]
open(T+'/auto_match_decisions.tsv','w',encoding='utf-8').write(''.join('\t'.join(x)+'\n' for x in L if x))
print('删变体',len(log),'百科改动文件',n)
