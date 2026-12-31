import re
B='/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/batch_3100_3300.md'
O='/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/rev_3100_3300.tsv'
words=[l[4:].rstrip('\n') for l in open(B,encoding='utf-8') if l.startswith('### ')]
R={}  # word -> list of (type, fields...)
def row(w,*rows): R.setdefault(w,{}).setdefault('ROW',[]).extend(rows)
def add(w,t,txt): R.setdefault(w,{}).setdefault(t,[]).append(txt)
ask=set()
# ROW changes
row('anulomasahajātasadisa',('1','','同顺俱生','发趣论略说标记，指此处依顺分俱生段同样展开、无差别。'))
row('kathinatā',('3','论','硬性','论中指地界的坚硬特相，或分别论中心不柔软（amaddava）的同义词。'),('3','非术语','坚硬','注疏中泛指食物等物体的坚硬、粗硬。'))
row('lāpanā',('0','非术语','言谈；令说','经义注中指言说或令愚人说"我的"等，与邪命之 lapanā（谄谀）无关。'))
row('nikkhittapada',('1','','所列之句','发趣论略说中指前面已列出的各句，依之分别、展开。'))
row('paṭippassambhitatta',('1','','安息性','法集论、分别论中身/心轻安及轻安觉支的同义词之一，指止息状态。'))
row('aniyatadhamma',('2','论母','不定法','论母三法及论事中指非邪性/正性决定、趣向未定之法。'),('2','心所','不定法','论中指不固定与某类心相应的心所（如嫉、悭、恶作、慢等）。'),('2','律','不定法','律中二不定法，比库与女人独坐等、罪名待定的学处类别。'))
row('anusandhanatā',('1','','随结合','分别论中伺（vicāra）的同义词之一，指心持续连结于所缘。'))
row('niyatadhamma',('2','论母','决定法','论母三法及论事中指邪性决定、正性决定等趣向已定之法。'),('2','心所','定法','论中指固定与某类心相应的心所（相对于不定心所）。'))
row('pharusavācatā',('1','','粗恶语性','分别论释"不和颜"（asākhalya）的同义词之一，指说粗恶语的状态。'))
row('sārambhanā',('1','','争胜','分别论中"争胜"（sārambha）的同义词之一。'))
row('sukatadukkata',('1','','善行恶行','义注释为善与不善（业），见"善恶业之果报"句。'))
row('adūsanā',('3','论','不瞋','法集论中无瞋（adosa）的同义词之一（异读形）。'),('3','非术语','不败坏','律注中指不损坏、不使失效。'))
row('adūsitatta',('3','论','不瞋状态','法集论中无瞋（adosa）的同义词之一（异读形）。'),('3','非术语','未被污损','律注中指（种子等）未被损坏、未受污染。'))
row('arūpapañhā',('1','','无色问','发趣论略说中指只涉及名法（无色法）的问句，非指无色界。'))
row('hetusampayuttadhamma',('1','','因相应法','论中指与无贪等因相应之法。'))
row('pāramanuppatta',('1','','达彼岸','分别论释"度疑"：已达疑之彼岸（无疑）。'))
row('paṭisārambhanā',('1','','相争','分别论中"争胜"（sārambha）的同义词之一，指反过来争胜的方式。'))
row('paṭisārambhitatta',('1','','相争性','分别论中"争胜"（sārambha）的同义词之一，指相争的状态。'))
row('sovacassāya',('1','','易受教','法集论、人施设论中"易受教性"（sovacassatā）的同义词之一。'))
row('sovacassiya',('1','','易受教性','法集论、人施设论中"易受教性"（sovacassatā）的同义词之一。'))
row('thīyitatta',('1','','昏沉性','分别论中"昏沉"（thīna）及"心退缩"的同义词之一。'))
# VINAYA
add('parisadosa','VINAYA','经义注中 parisadoso 为普通义"会众（眷属）的过失/丑事"，律藏表宜加非术语行。')
add('pañcapatika','VINAYA','例句均为本生"有五夫之女"（pañcapatikā），律中"画饰"义应为 pañcapaṭika，词头拼写疑误，宜改词头并另立普通义。')
add('apesi','VINAYA','经中 apesi 多为动词 apeti 的过去式"离去"（同形异词），律藏表宜注明。')
add('ganthika','VINAYA','经中另有"诵习经典的比库"（ganthika）与"编结物"义；律中义注作 gaṇṭhika（钮），宜注同形或拼写。')
add('iriyāpathavikopana','VINAYA','经中（如威仪等首者）指"改变威仪/姿势"，非律中"劫持"义，宜加区分。')
add('loṇasakkharikā','VINAYA','义注释 loṇasakkharikāya chindituṃ 为"以剃刀割"，宜改"盐晶状小刀/割刀"，非"粒盐"。')
add('vedikāvātapāna','VINAYA','义注释为"形如塔之栏楯的窗"，解释"形如通风孔"宜改。')
add('paghana','VINAYA','义注释为寺门两侧伸墙、出入时脚踏之处（门廊），解释"连接各走廊的通道"宜改。')
add('pattakuṇḍolikā','VINAYA','义注释为广口盆状的器物（钵托），非"钵囊"，宜改。')
add('piṭṭhamadda','VINAYA','义注释为 piṭṭhakhali（面糊），用于粉刷墙面，宜改"面糊"；经中另有"抹面糊"普通义。')
add('cakkavaṭṭaka','VINAYA','与 karakaṭaka 同译"辘轳"，宜区分（如"转轮汲水器"）。')
add('nāḷikāgabbha','VINAYA','义注释为长为宽二三倍的长形房，解释"面积较大"宜改。')
# VAR
add('pakuṭṭa','VAR','pakuḍḍaṃ (sī.)')
add('uddosita','VAR','udositaṃ（底本）, uddositaṃ (sī. syā.)')
add('kathinatā','VAR','kaṭhinatā（底本）, kathinatā (syā. ka.)')
add('lālapa','VAR','lālappo lālappanā（底本）, lālapo lālapanā (syā.)；lālapanti 另有 sallapanti (sī.)')
add('paṭippassambhitatta','VAR','paṭipassambhitattaṃ（底本）, paṭippassambhitattaṃ (sī. syā.)')
add('uṇṇāma','VAR','unnāmo/unnamo（底本）, uṇṇāmo (syā. ka.)')
add('ganthika','VAR','bandhikā（底本）, vandikā (sī.), ganthikā (syā.), sandikā (pī.)；gaṇṭhika（pācityādiyojanā）')
add('mukhapuñchanacoḷaka','VAR','mukhapuñchanacolaṃ (syā.), mukhapuñjanacoḷaṃ (ka.)')
add('makkhiyanā','VAR','makkhāyanā（底本）, makkhiyanā (sī. ka.), makkhīyanā (sī.)')
add('paṭhavīdhātu','VAR','pathavīdhātu（底本）, paṭhavīdhātu (sī. syā. kaṃ. pī.)')
add('sukatadukkata','VAR','sugataduggate（底本）, sukatadukkate (pī.)；义注引作 sukatadukkaṭa')
add('thīnamiddhanīvaraṇa','VAR','thinamiddhanīvaraṇaṃ（底本）, thīnamiddhanīvaraṇaṃ (syā.)')
add('thīyanā','VAR','thiyanā（底本）, thīyanā (sī. syā.)')
add('viriyindriya','VAR','vīriyindriyaṃ（底本）, viriyindriyaṃ (sī. syā.)')
add('cīvaracetāpana','VAR','cīvaracetāpannaṃ（底本）, cīvaracetāpanaṃ (syā.)')
add('piṭṭhamadda','VAR','piṭṭhamaṇḍena（底本）, piṭṭhamaddena (sī. syā. pī.)')
add('adūsanā','VAR','adussanā（底本）, adūsanā (syā.)')
add('adūsitatta','VAR','adussitattaṃ（底本）, adūsitattaṃ (syā.)')
add('āsiṃsitatta','VAR','āsisitattaṃ/āsīsitattaṃ（底本）, āsiṃsitattaṃ (sī. syā.)')
add('avisāhatamānasatā','VAR','avisāhaṭamānasatā（底本）, avisāhatamānasatā (syā. ka.)')
add('makkhiyitatta','VAR','makkhāyitattaṃ（底本）, makkhiyitattaṃ (sī. ka.), makkhīyitattaṃ (sī.)')
add('sammatideva','VAR','sammutidevā（底本）, sammatidevā (syā.)')
add('thīyitatta','VAR','thiyitattaṃ（底本）, thīyitattaṃ (sī. syā.)')
add('thullakumārīgocara','VAR','thūlakumārīgocaro (syā. ka.)')
add('viriyabala','VAR','vīriyabalaṃ（底本）, viriyabalaṃ (sī. syā. kaṃ. pī.)')
# ASK
add('garuka kamma','ASK','律注（vinayālaṅkāra）中 garukakamma 与 lahukakamma 对举，似指律中重的处置/罪，与经论"重业"不同，是否拆为类 2 需确认。')
add('panīta','ASK','语料无命中，疑为 paṇīta 的误拼，建议删除或改为重定向。')
add('sarana','ASK','语料无命中，疑为 saraṇa 的误拼，建议删除或改为重定向。')
add('lena','ASK','词形展开无任何例句，无法依语料复核现行类 3 划分。')
for w in ask: pass
out=[]
for w in words:
    d=R.get(w,{})
    if 'ROW' in d:
        for c,t,zh,ex in d['ROW']: out.append('\t'.join(['ROW',w,c,t,zh,ex]))
    elif 'ASK' not in d:
        out.append('KEEP\t'+w)
    for t in ('VINAYA','VAR','ASK'):
        for x in d.get(t,[]): out.append(f'{t}\t{w}\t{x}')
missing=[w for w in R if w not in words]
assert not missing, missing
open(O,'w',encoding='utf-8').write('\n'.join(out)+'\n')
import collections
c=collections.Counter(l.split('\t')[0] for l in out)
print(c, 'changed words', len({l.split('\t')[1] for l in out if l.startswith('ROW')}))
covered={l.split('\t')[1] for l in out}
print(len(covered))
