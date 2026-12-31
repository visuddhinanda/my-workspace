import re,sys
src='/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/batch_3600_4516.md'
out='/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/rev_3600_4516.tsv'
R={}
def r(w,*rows): R.setdefault(w,[]).extend(rows)
def one(w,zh,ex): r(w,('1','',zh,ex))
one('katattārūpa','业所造色','《发趣论》"由已作业之故"而生的色，即业生色。')
one('kāyasucaritasamangī','具身善行者','正具足身善行（离杀、盗、邪淫）的人。')
one('kilesasampayuttadhamma','与烦恼相应法','论母烦恼双法之一，与烦恼同时相应生起的心与心所。')
one('kilesavippayuttadhamma','与烦恼不相应法','论母烦恼双法之一，不与烦恼相应的心、心所及色、涅槃。')
one('kulamacchriya','家悭','五悭之一，悭惜所亲近的施主家，不愿他人得其供养。')
one('maggasamangī','具道者','正处于道心刹那、具足圣道的人。')
one('makkhayanā','覆','《分别论》释"覆"（makkha，抹杀他人恩德）的同义词之一。')
one('manoviññāna','意识','六识之一，依意门生起、能知一切所缘的识。')
r('marana',('3','论','死','缘起"老死"支、苦谛等语境中指诸蕴的断灭、命根的中断。'),
           ('3','非术语','死亡','叙事中一般的死、死去，不作术语。'))
one('muṭṭhitassati','失念者','念忘失、不能忆持所作所说的人，与具念者相对。')
one('nīvaraṇasampayuttadhamma','与盖相应法','论母盖双法之一，与诸盖相应生起的心与心所。')
one('nīvaraṇavippayuttadhamma','与盖不相应法','论母盖双法之一，不与诸盖相应的法。')
one('nīvaraniyadhamma','盖所缘法','论母盖双法之一，可为诸盖所缘的法（一切世间法）。')
one('omannanā','卑慢','《分别论》释卑慢（omāna）的同义词之一，自觉卑劣而起的慢。')
one('paccuppalakkhanā','观察','《法集论》释慧的同义词之一，同 paccūpalakkhaṇā。')
one('paccuppannārammana','现在所缘','论母三法"现在所缘法"，以现在法为所缘的心与心所。')
one('palāsāhāra','跋扈','《分别论》释跋扈（palāsa，与人争胜不让）的同义词之一。')
r('pallanka',('2','坐姿','结跏趺坐','"结跏趺坐"等语境中两足交叠的坐姿，同 pallaṅka。'),
             ('2','卧具','高广雕饰座','高广大床之列中雕有猛兽形的座椅，比库不得用。'))
one('parāmāsasampayuttadhamma','与执取相应法','论母执取双法之一，与邪见执取相应的心与心所。')
one('parāmāsavippayuttadhamma','与执取不相应法','论母执取双法之一，不与邪见执取相应的法。')
one('parāmaṭṭhadhamma','执取所缘法','论母执取双法之一，可为邪见执取所缘的法（一切世间法）。')
one('parikkhatiya','狡诈','《分别论》释谄（sāṭheyya）的同义词之一。')
one('paṭikkhanta','后退','正知四种中"前进、后退"的后退，即返回、退步的动作。')
one('paṭisankhā','省察','如理省察（如受用四资具前先作省察），同 paṭisaṅkhā。')
one('photthabbāyatana','触处','十二处之一，身所触知的地、火、风三界。')
one('pubbenivāsānussatiñāna','宿住随念智','三明、六通之一，忆念过去诸生的智。')
one('rūpīdhamma','色法','论母二法"有色法"，与无色法（心、心所、涅槃）相对。')
one('samanantāra','等无间','等无间缘的简称，前心无间隔地令后心生起。')
one('sāmapatti','等至','入定，指禅那、果等至、灭尽等至等，同 samāpatti。')
one('sammatthaniyata','正性决定','论母三法之一，必定证果的出世间道，同 sammattaniyata。')
one('sampavankatā','倾向','《法集论》释恶友性的同义词之一，倾心亲近恶友。')
one('saṃvattakappa','坏劫','世界坏灭的阶段，四阿僧祇劫之一。')
r('sangaha',('3','论','摄','《界论》等中某法被蕴、处、界所含摄。'),
            ('3','非术语','摄受','一般的摄受、帮助、汇集，不作术语。'))
one('sangahita','所摄','《界论》中被蕴、处、界含摄的法。')
one('saṅganikārāmatā','乐于群聚性','喜好与人群聚的状态，障碍修行。')
one('sankhārapaccaya','行缘','缘起中"缘行有识"之行作为缘。')
one('sankhata','有为','由因缘造作的法，与无为（涅槃）相对，同 saṅkhata。')
one('sankilesika','杂染所缘','可为烦恼所缘的法，同 saṅkilesika。')
one('saṅkilesikadhamma','杂染所缘法','论母烦恼双法之一，可为烦恼所缘的法（一切世间法）。')
one('sankilittha','杂染','为烦恼所染污的法，同 saṅkiliṭṭha。')
one('saṅkiliṭṭhadhamma','杂染法','论母烦恼双法之一，为烦恼所染污的法（不善心心所）。')
one('sankilitthasankilesika','杂染杂染所缘','论母三法之一，同 saṅkiliṭṭhasaṅkilesika。')
one('saññojanasampayuttadhamma','与结相应法','论母结双法之一，与诸结相应生起的心与心所。')
one('saññojanavippayuttadhamma','与结不相应法','论母结双法之一，不与诸结相应的法。')
one('saññojaniyadhamma','结所缘法','论母结双法之一，可为诸结所缘的法（一切世间法）。')
one('sārammana','有所缘','论母二法"有所缘法"，即心与心所。')
one('sīlassaṃvara','戒律仪','以戒防护身语，同 sīlasaṃvara。')
one('sotaviññāna','耳识','五识之一，依耳净色、缘声生起的识。')
one('sudassadeva','善现天','色界四禅净居天第四天（Sudassā）。')
one('sudassīdeva','善见天','色界四禅净居天第五天（Sudassī）。')
one('tinnavicikiccha','度疑者','已度越疑惑者，指入流以上的圣者。')
one('tintināyanā','贪求','《分别论》释贪求（tintiṇa）的同义词之一。')
one('tintināyitatta','贪求性','《分别论》释贪求（tintiṇa）的同义词之一。')
one('upādānasaṃpayutta','与取相应','与四取相应的心与心所。')
one('upādānasampayuttadhamma','与取相应法','论母取双法之一，与四取相应生起的心与心所。')
one('upādānavippayuttadhamma','与取不相应法','论母取双法之一，不与四取相应的法。')
one('upanahanā','恨','《分别论》释恨（upanāha，怀怨不舍）的同义词之一。')
one('upanāhitatta','恨性','《分别论》释恨（upanāha）的同义词之一。')
one('upāyasitatta','恼性','《分别论》释恼（upāyāsa，极度忧苦）的同义词之一。')
one('upekkhaṭṭhāniya','舍处','能生舍受的所缘，同 upekkhaṭṭhānika。')
one('vicikicchānīyaraṇa','疑盖','五盖之一，对佛法僧等的疑惑。')
one('vīmaṃsādhipāti','观增上','四增上之一，以观为主导的心，同 vīmaṃsādhipati。')
one('viññāṇañcāyatanakiriyā','识无边处唯作','阿拉汉所入的识无边处禅唯作心。')
one('vipākāvarana','异熟障','三障之一，无因或二因结生者此生不能证禅与道果。')
one('viriyādhipati','精进增上','四增上之一，以精进为主导的心。')
one('vitakkavicāranā','寻伺','寻与伺，初禅禅支，二禅以上平息。')
one('kāma-loka','欲界','欲望所支配的生存界，含四恶趣、人间与六欲天。')
r('vimamsā',('3','论','观','四神足、四增上中的"观"，以慧审察。'),
            ('3','非术语','考察','一般的考察、审察、试验，不作术语。'))
VAR={
 'vigatathīnamiddhi':'vigatathinamiddho ~ vigatathīnamiddho (sī. syā. kaṃ. pī.)',
 'assattharana':'assattharaṃ ~ assattharaṇaṃ (sī. ka. pī.)',
 'hatthattharana':'hatthattharaṃ ~ hatthattharaṇaṃ (sī. ka. pī.)',
 'rathattharana':'rathattharaṃ ~ rathattharaṇaṃ (sī. ka. pī.)',
}
VIN={'pallanka':'律藏表已分卧具、威仪两行，与此结论一致，无需改。'}
VIN={}
words=[l[4:].rstrip('\n') for l in open(src,encoding='utf-8') if l.startswith('### ')]
used=set()
with open(out,'w',encoding='utf-8') as f:
  for w in words:
    if w in R:
      used.add(w)
      for c,t,zh,ex in R[w]: f.write(f'ROW\t{w}\t{c}\t{t}\t{zh}\t{ex}\n')
    else: f.write(f'KEEP\t{w}\n')
    if w in VAR: f.write(f'VAR\t{w}\t{VAR[w]}\n')
print(len(words), set(R)-used, set(VAR)-set(words))
