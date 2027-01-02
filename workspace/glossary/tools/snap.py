"""搜索快照：snapshots/words/<巴利拼写>.jsonl，一个拼写一个文件。
每行一条记录，src 标明来源：search（经律论例句）/ search_pn（专名例句）/ dist（分布）/ fresh（总表校对时现场 search）。"""
import os, json, glob
G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(G, 'snapshots', 'words')

def path(word): return os.path.join(DIR, word + '.jsonl')

def lines(kind):
    """按来源逐行给出 json 文本（不含 src），按原 <kind>.jsonl 行序（_n），新追加的按时间排在后面。"""
    out = []
    for f in glob.glob(os.path.join(DIR, '*.jsonl')):
        for l in open(f, encoding='utf-8'):
            if not l.strip(): continue
            d = json.loads(l)
            if d.pop('src', None) == kind:
                n = d.pop('_n', None)
                out.append(((0, n) if n is not None else (1, d.get('time') or ''), json.dumps(d, ensure_ascii=False)))
    out.sort(key=lambda x: x[0])
    for _, l in out: yield l

def records(kind):
    for l in lines(kind): yield json.loads(l)

def get(word, kind=None):
    p = path(word)
    if not os.path.exists(p): return []
    out = []
    for l in open(p, encoding='utf-8'):
        if not l.strip(): continue
        d = json.loads(l); s = d.pop('src', None); d.pop('_n', None)
        if kind is None or s == kind: out.append(d if kind else {'src': s, **d})
    return out

def done(kind): return {d['word'] for d in records(kind)}

def append(kind, rec):
    os.makedirs(DIR, exist_ok=True)
    with open(path(rec['word']), 'a', encoding='utf-8') as f:
        f.write(json.dumps({'src': kind, **rec}, ensure_ascii=False) + '\n')
