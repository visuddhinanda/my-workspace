#!/usr/bin/env python3
# usage: v.py WORD < lines "FIELD|||current|||proposed|||evidence|||CONF"
import sys
w=sys.argv[1]; n=0
with open('/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/enc_verdicts.tsv','a',encoding='utf-8') as f:
    for l in sys.stdin:
        l=l.rstrip('\n')
        if not l.strip(): continue
        p=[x.replace('\t',' ').strip() for x in l.split('|||')]
        assert len(p)==5 and p[4] in('HIGH','LOW') and p[0] in('CAT','TAG','ADDSENSE','DELSENSE','ZH','EX','NONTERM','VARIANT','OK'),l
        f.write('\t'.join([w]+p)+'\n'); n+=1
print('appended',n)
