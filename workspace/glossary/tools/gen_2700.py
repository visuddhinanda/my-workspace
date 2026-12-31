import re,sys
words=[l[4:].strip() for l in open(sys.argv[1]) if l.startswith('### ')]
T='\t'
ov={
'aṭṭāna':['VAR\taṭṭāna\taṭṭhāne (sī. syā.)'],
'culla':['VINAYA\tculla\t律藏表单行"灶"无 tag，但经藏中 culla 常作 cūḷa（小）的异读/同形词（如 Cūḷahaṃsajātaka 标题），宜加注同形异词或补"非术语/小"一行'],
'dīghadasa':['VAR\tdīghadasa\tdīgharassāni (syā.)'],
'vīsatimaṭṭha':['VAR\tvīsatimaṭṭha\tvīsatimaṭṭaṃ (sī.)'],
'itthitta':['VAR\titthitta\titthicittaṃ (syā.)'],
'oṇatuṇṇata':[
 'ROW\toṇatuṇṇata\t3\t论\t从低至高者\t四种人之一：今卑而后高者，见《人施设论》与增支部四集',
 'ROW\toṇatuṇṇata\t3\t非术语\t高低不平处\t指地面凹凸不平，如义注偈"na cāpi oṇatuṇṇate"（不在高低不平处）'],
'suddhaka':[
 'ROW\tsuddhaka\t4\t论\t纯（不混合）\t《发趣论》中与"混色/混无色"相对的纯粹门，不与色法等混合',
 'ROW\tsuddhaka\t4\t律\t单纯（罪）\t律中指单犯某罪而未夹杂他罪，如单纯僧残、单纯巴吉帝亚（不含舍堕）',
 'ROW\tsuddhaka\t4\t非术语\t纯粹、单独、仅此\t一般语境的"仅……而已、纯的、清净的"'],
'usmāgata':[
 'ROW\tusmāgata\t3\t论\t暖性\t火界定义中的同义词之一（tejo tejogataṃ usmā usmāgataṃ），指已成暖之性',
 'ROW\tusmāgata\t3\t非术语\t发热、炽热\t一般叙述中的"变热的、炽热的"，如本生故事'],
'aḷacchinna':['VINAYA\taḷacchinna\t律藏表单行"截脚拇指者"无 tag，但本生义注有 aḷacchinno kakkaṭako（螯被截断的螃蟹），aḷa 为蟹螯，属普通义，宜补"非术语"行'],
'vatthusampatti':['VINAYA\tvatthusampatti\t律藏表单行"对象圆满（甘马五圆满之一）"，但经论义注中另指布施的"施田/受者圆满"（如 dakkhiṇāvisuddhi 四支、vimānavatthu 义注），宜分 律/经论 两义'],
'cittappassaddhi':['VAR\tcittappassaddhi\tcittapassaddhi（CST 正文；cittappassaddhi 为 syā. ka. 读法）'],
'loluppāyanā':['ROW\tloluppāyanā\t1\t\t贪求\t贪（lobha）同义词表中的一词，指贪求之相状'],
'loluppāyitatta':['ROW\tloluppāyitatta\t1\t\t贪求性\t贪（lobha）同义词表中的一词，指具贪求者的状态'],
'tandiyanā':['ROW\ttandiyanā\t1\t\t倦怠\t懒惰（tandī）同义词表中的一词，指倦怠之相状'],
'ubbilāvita':[
 'ROW\tubbilāvita\t3\t论\t踊跃\t注释书分析喜（pīti）时用语，指心因喜而上涌踊跃',
 'ROW\tubbilāvita\t3\t非术语\t欢喜踊跃的\t经中形容人欢喜得意，如 ānandino sumanā ubbilāvitā'],
'hatthisoṇḍaka':['VINAYA\thatthisoṇḍaka\t律藏表单行"象鼻着"无 tag，但经藏义注中 hatthisoṇḍakā 是一种鸟名（与天鹅、鹤并列），宜加同形异词说明或补"非术语"行'],
}
out=[]
for w in words:
    o=ov.get(w)
    if not o or all(x.startswith(('VAR','VINAYA')) for x in o):
        out.append('KEEP\t'+w)
    if o: out+= o
open(sys.argv[2],'w').write('\n'.join(out)+'\n')
print(len(words))
import collections;print(collections.Counter(l.split('\t')[0] for l in out))
