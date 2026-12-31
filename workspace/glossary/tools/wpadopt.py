import json,collections,re,glob,random,sys
wp=collections.defaultdict(list)
for x in json.load(open('terms_all.json')):
    if x['meaning'] and x['meaning'].strip() not in wp[x['word'].lower()]:
        wp[x['word'].lower()].append(x['meaning'].strip())
rows=[]
for f in sorted(glob.glob('out/pn/*.tsv')):
    for l in open(f):
        p=l.rstrip('\n').split('\t')
        if len(p)==5: rows.append(p)
nterm=collections.Counter(w for w,c,t,z,e in rows if t!='非术语')
# transliteration chars: from zh names w/o meaning
TR=set('阿巴咖达拉迦那提帝萨沙玛马摩卡加嘎吉基利里鲁卢布耶亚瓦婆毗维韦苏须舍尸尼努奴迪底德多陀杜度喀科哥古伽班潘般桑桑坦塔塔哈汉胡乌优伍奥欧埃艾伊因安昂朗兰蓝林伦龙罗洛波颇菩普珀帕帕巴拔跋钵弥米蜜密莫牟穆梵凡瞿乔娑婆罗耶闍阇荼瑜唎黎梨叉差遮车查若嘉迦揭羯翅只祇树'.replace(' ',''))
BAD=re.compile(r'[，,、；;：:（()/？?。]|无法|不确定|不详|待考|释义|信息|一种|一位|的')
def suf(s): return s[-1:] if s else ''
def ok(w,c,t,z):
    m=wp.get(w.lower().replace(' ',''),[])
    if len(m)!=1: return None
    v=m[0]
    if v==z or BAD.search(v) or len(v)>12: return None
    if suf(v)==suf(z) and not all(ch in TR for ch in z[-1]) : return v  # same type suffix (经/品/城/王...)
    if nterm[w]==1 and c=='1' and len(v)>=2 and sum(ch in TR for ch in v)/len(v)>=0.75 and sum(ch in TR for ch in z)/len(z)>=0.75: return v  # both transliterations
    return None
adopt={}
for w,c,t,z,e in rows:
    if t=='非术语': continue
    v=ok(w,c,t,z)
    if v: adopt[(w,t)]=(z,v)
if __name__=='__main__':
    print(len(adopt))
    random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 2)
    for k in random.sample(list(adopt),60): print(k,adopt[k])
