import json
B=json.load(open('/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/enc_work/books.json'))
CN={'vinayapitaka':'律藏','samantapāsādikā':'一切善见律注','sāratthadīpanī-ṭīkā':'精义明灯','vajirabuddhi-ṭīkā':'金刚觉',
'vimativinodanī-ṭīkā':'除疑','pātimokkhapāḷi':'巴帝摩卡','vinayasaṅgaha-aṭṭhakathā':'律摄','vinayālaṅkāra-ṭīkā':'律庄严复注',
'pācityādiyojanā':'巴吉帝亚等文法解','vinayavinicchayo':'律抉择','uttaravinicchayo':'后抉择','vinayavinicchaya-ṭīkā':'律抉择复注',
'uttaravinicchaya-ṭīkā':'后抉择复注','khuddasikkhā':'戒训精要','mūlasikkhā':'根本学处','visuddhimagga':'清净道论',
'papañcasūdanī':'破斥犹疑','sāratthappakāsinī':'显扬心髓','sumaṅgalavilāsinī':'吉祥悦意','manorathapūraṇī':'满足希求',
'mohavicchedanī':'断痴论','līnatthappakāsanā':'显隐义复注','sādhuvilāsinī':'善妙义复注','visuddhimagga-mahāṭīkā':'清净道论大复注',
'dhammasaṅgaṇī-aṭṭhakathā':'殊胜义','vibhaṅga-aṭṭhakathā':'迷惑冰消','kathāvatthu-aṭṭhakathā':'论事义注','mūlaṭīkā':'根本复注','anuṭīkā':'随复注','tikanipāta-ṭīkā':'增支部三集复注','dukanipāta-ṭīkā':'增支部二集复注','navakanipāta-ṭīkā':'增支部九集复注','aṭṭhakanipāta-ṭīkā':'增支部八集复注','sattakanipāta-ṭīkā':'增支部七集复注','nettivibhāvinī':'导论释显','mahāniddesa-aṭṭhakathā':'正法光明','mahāniddesapāḷi':'大义释','abhidhānappadīpikāṭīkā':'名词灯明复注','udāna-aṭṭhakathā':'自说义注','itivuttaka-aṭṭhakathā':'如是语义注','dhammapada-aṭṭhakathā':'法句义注','suttanipāta-aṭṭhakathā':'经集义注','apadāna-aṭṭhakathā':'譬喻义注','jātaka-aṭṭhakathā':'本生义注','khuddakapāṭha-aṭṭhakathā':'小诵义注','paṭisambhidāmagga-aṭṭhakathā':'无碍解道义注','nettippakaraṇa-aṭṭhakathā':'导论义注','therīgāthā-aṭṭhakathā':'长老尼偈义注','theragāthā-aṭṭhakathā':'长老偈义注','vimānavatthu-aṭṭhakathā':'天宫事义注','petavatthu-aṭṭhakathā':'饿鬼事义注','dhammasaṅgaṇī-aṭṭhakathā':'殊胜义','ekakanipāta-ṭīkā':'增支部一集复注'}
def name(bk,p):
    if bk==213: return '律藏·经分别'
    if bk==214: return '律藏·比库尼分别' if p>=2162 else '律藏·经分别'
    if bk==215: return '律藏·大品'
    if bk==216: return '律藏·小品'
    if bk==217: return '律藏·附随'
    c=[e for e in B if e['book']==bk and e['paragraph']<=p]; c.sort(key=lambda e:e['paragraph']); t=c[-1]['title']
    if bk==212: return '度疑古复注' if p<=670 else '度疑新复注'
    if bk==207: return '巴帝摩卡' if p<1215 else '度疑'
    if bk==203:
        return {3:'戒训精要',1620:'戒训精要古复注',2361:'戒训精要新复注',3100:'根本学处',3481:'根本学处复注'}[c[-1]['paragraph']]
    return CN.get(t,t)
