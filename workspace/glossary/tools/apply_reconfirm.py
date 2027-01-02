#!/usr/bin/env python3
"""用户再确认（TC_DIR=tc_redo 处理重做的）：python3 apply_reconfirm.py 同意的序号,…   （序号同 show_reconfirm.py）
同意的条目按「建议」行集替换总表该词全部行，状态设为「用户已审」；决定记入 tc/reconfirm_decisions.tsv。"""
import sys,os,fcntl,datetime
T=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,T); import master_edit as M
C=T+'/'+os.environ.get('TC_DIR','tc')
L=[l.rstrip('\n').split('\t') for l in open(C+'/reconfirm.tsv',encoding='utf-8')]
ok=[int(x) for x in sys.argv[1].split(',') if x]
lk=open('/tmp/master_edit.lock','w'); fcntl.flock(lk,fcntl.LOCK_EX)
h,rows,t=M.load(); log=[]
for i in ok:
    p=L[i-1]; w=p[1]
    new=[]
    for l in open(f'{C}/out/{p[0]}.tsv',encoding='utf-8'):
        q=l.rstrip('\n').split('\t')
        if q[0]=='ROW' and M.N(q[1])==w:
            if len(q)==9 and q[4]=='': del q[4]
            new.append(q[2:7])
    old=[r for r in rows if r[1]==w]
    if not old: print('缺',w); continue
    k=rows.index(old[0]); base=old[0]
    for r in old: rows.remove(r)
    rows[k:k]=[['',w]+[y.strip() for y in x]+base[7:10]+['用户已审'] for x in new]
    log.append(f'{datetime.date.today()}\t{i}\t{w}\t同意\t{p[3]}\n')
M.save(h,rows,t); open(C+'/reconfirm_decisions.tsv','a',encoding='utf-8').writelines(log)
print(len(log))
