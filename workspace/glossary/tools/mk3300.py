import re,sys
heads=[l[4:].rstrip('\n') for l in open(sys.argv[1],encoding='utf-8') if l.startswith('### ')]
T='\t'
extra={
'anupādinnānupādāniya':['VAR'+T+'anupādinnānupādāniya'+T+'底本 anupādiṇṇaanupādāniyā；anupādinnānupādāniyā (syā.)'],
'itthībhāva':['VAR'+T+'itthībhāva'+T+'底本 itthibhāvo；itthittaṃ itthībhāvo (syā.)'],
'lālapanā':['VAR'+T+'lālapanā'+T+'底本 lālappanā；lālapanā (syā.)'],
'lālapitatta':['VAR'+T+'lālapitatta'+T+'底本 lālappitattaṃ；lālapitattaṃ (syā.)'],
'mārabalisa':['VAR'+T+'mārabalisa'+T+'底本 mārabaḷisa；mārabalisa (ka.)'],
'palāsāyanā':['VAR'+T+'palāsāyanā'+T+'底本 paḷāsāyanā；palāsāyanā (syā.)'],
'palāsāyitatta':['VAR'+T+'palāsāyitatta'+T+'底本无此词（paḷāsāyanā 后）；palāsāyitattaṃ (syā.)'],
'paṭhavīkasiṇa':['VAR'+T+'paṭhavīkasiṇa'+T+'底本 pathavīkasiṇa；paṭhavīkasiṇa (sī. syā.)'],
'paṭibhāṇapaṭisambhidā':['VAR'+T+'paṭibhāṇapaṭisambhidā'+T+'底本 paṭibhānapaṭisambhidā；paṭibhāṇapaṭisambhidā (syā.)'],
'puñcikatā':['VAR'+T+'puñcikatā'+T+'底本 pucchañjikatā；puñcikatā (syā.)，pucchikatā (sī.)'],
'samukkāpanā':['VAR'+T+'samukkāpanā'+T+'底本 samukkācanā；samukkāpanā (syā.)'],
'ukkāpanā':['VAR'+T+'ukkāpanā'+T+'底本 ukkācanā；ukkāpanā (syā.)'],
'tiracchānagāminī':['VAR'+T+'tiracchānagāminī'+T+'底本 tiracchānayonigāmī；tiracchānagāminī (syā.)'],
'viriyasambojjhaṅga':['VAR'+T+'viriyasambojjhaṅga'+T+'底本 vīriyasambojjhaṅga；viriyasambojjhaṅga (sī. syā.)'],
'yuttapaṭibhāṇa':['VAR'+T+'yuttapaṭibhāṇa'+T+'底本 yuttappaṭibhāna；yuttapaṭibhāṇa (syā.)'],
'kaṭhinarajju':['VAR'+T+'kaṭhinarajju'+T+'底本 kathinarajju；kaṭhinarajju (sī. syā.)'],
'salākodhāniya':['VAR'+T+'salākodhāniya'+T+'底本 salākaṭhāniya；salākodhāniya (sī. syā.)'],
'supaṭicchanna':['VINAYA'+T+'supaṭicchanna'+T+'律藏表只一行“善覆身”，但义注中亦作普通形容词“妥善隐藏的”（如藏物于石穴树洞），宜加 tag=非术语 行。'],
'cīvarappaṭiggahaṇa':['VINAYA'+T+'cīvarappaṭiggahaṇa'+T+'例句为“受取衣”的行为义而非学处名，宜分学处名与普通义（受衣）两行。'],
}
repl={
'pānātipāti':['ROW'+T+'pānātipāti'+T+'1'+T+''+T+'杀生者'+T+'同 pāṇātipātī，作杀生之人（区别于 pāṇātipāta 杀生行为）。'],
'asarana':['ASK'+T+'asarana'+T+'asaraṇa 字面多为“无依怙”；“无诤”应是 araṇa，现行“同 araṇa”疑为误录，语料命中仅 asarante（不忆起）同形异词。'],
'brāhmana':['ASK'+T+'brāhmana'+T+'现行两行均标类3却无非术语行，两义同译名“婆罗门”；应与正写 brāhmaṇa 的处理统一后再定类（2 或 1/3）。'],
}
out=[]
for h in heads:
    out+= repl.get(h,['KEEP'+T+h])
    out+= extra.get(h,[])
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(out)+'\n')
from collections import Counter
print(len(heads),Counter(l.split(T)[0] for l in out))
