import sys,re,unicodedata
N=lambda s:unicodedata.normalize('NFC',s)
G='/home/ubuntu/workspace/my-workspace/workspace/glossary/'
ws=set(N(w) for w in sys.argv[1:])
for l in open(G+'master-terms.md',encoding='utf-8'):
    p=[x.strip() for x in l.strip().strip('|').split('|')]
    if len(p)>=11 and N(p[1]) in ws:
        print(' | '.join([p[1],p[2],p[3],p[4],p[5],p[6],p[7],p[10]]))
