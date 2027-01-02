import re
def norm(t):
    t=re.sub(r'[A-Z]\d+\.\d+','',t)
    t=re.sub(r'\(\s*[^()]*?\d[^()]*\)','',t)
    t=re.sub(r'\[[^\]]*\]','',t)
    t=t.replace('‘‘','“').replace('’’','”')
    t=re.sub(r'\s+([,.;:?!–”’])',r'\1',t)
    t=re.sub(r'([“‘])\s+',r'\1',t)
    t=re.sub(r'\s+',' ',t).strip()
    return t
