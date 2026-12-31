import json,re,sys
W='/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/enc_work'
def lj(p):
    s=open(p).read(); i=min([x for x in (s.find('{'),s.find('\n[')+1 if s.find('\n[')>=0 else -1, 0 if s.startswith('[') else -1) if x>=0]); return json.JSONDecoder().raw_decode(s[i:])[0]
books=lj(W+'/books.json')
B=books['rows'] if isinstance(books,dict) and 'rows' in books else books
def bookinfo(bk,para):
    c=[e for e in B if e['book']==bk and e['paragraph']<=para]
    if not c: return (None,None)
    c=max(c,key=lambda e:e['paragraph'])
    return c['title'],c.get('related_name')

def clean(s):
    s=re.sub(r'<[^>]+>','',s)
    s=re.sub(r'[VMPTA]\d+\.\d+','',s)
    s=re.sub(r'\[[^\]]*\]','',s)
    s=re.sub(r'\(\s*[a-zāīūṃṅñṭḍṇḷ]+\.[^)]*\)','',s)
    s=re.sub(r'\(\s*[a-zāīūṃṅñṭḍṇḷ][^()]*?\.[^()]*?\)','',s)
    s=s.replace('‘‘','“').replace('’’','”')
    s=re.sub(r'\s+',' ',s).strip()
    return s
def getrows(w):
    d=lj(f'{W}/{w}/get.json')
    rows=d['rows'] if isinstance(d,dict) else d
    return rows

def paras(w):
    from collections import OrderedDict
    g={}
    for r in getrows(w):
        g.setdefault((r['book'],r['paragraph']),[]).append(r)
    out={}
    for k,v in g.items():
        v.sort(key=lambda r:r['word_start'])
        out[k]=clean(' '.join(r['content'] for r in v))
    return out
