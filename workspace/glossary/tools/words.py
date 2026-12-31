import csv,re,json
D='/home/ubuntu/workspace/clove/dict_text/'
G='/home/ubuntu/workspace/my-workspace/workspace/glossary/vinaya-terms.md'
words=set()
for d in ['vi/abhi-terms-paper','en/buddhist-paper','en/proper-names-paper']:
    for r in list(csv.reader(open(D+d+'/index.csv',encoding='utf-8')))[1:]:
        words.add(r[4].strip().lower())
for line in open(G,encoding='utf-8'):
    if line.startswith('| ') and not line.startswith('| 巴利'):
        words.add(line.split('|')[1].strip().lower())
words.discard('')
out=open('/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/allwords.txt','w')
for w in sorted(words): out.write(w+'\n')
print(len(words))
