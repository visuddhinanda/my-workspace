import json,sys,os
B=json.load(open('/mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/tools/books.json'))
def title(bk,pa):
  c=[e for e in B if e['book']==bk and e['paragraph']<=pa]
  c.sort(key=lambda e:e['paragraph']); return c[-1]['title'] if c else '?'
if __name__=='__main__':
  for a in sys.argv[1:]:
    b,p=map(int,a.split('-')); print(a,title(b,p))
