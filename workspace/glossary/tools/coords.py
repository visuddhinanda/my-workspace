import json,sys
w=sys.argv[1]
seen=[]
for f in ['bold','search']:
    for r in json.load(open(f'{w}/{f}.json'))['rows']:
        c=f"{r['book']}:{r['paragraph']}"
        if c not in seen: seen.append(c)
print(' '.join(seen))
