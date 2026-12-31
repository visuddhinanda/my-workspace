import sys,re
# add Pali in parentheses at first mention of certain Chinese book names in draft.md
p=sys.argv[1]; s=open(p).read()
M={'律抉择复注':'Vinayavinicchaya-ṭīkā','后抉择复注':'Uttaravinicchaya-ṭīkā','增支部三集复注':'Tikanipāta-ṭīkā','增支部一集复注':'Ekakanipāta-ṭīkā','巴吉帝亚等文法解':'Pācityādiyojanā','律庄严复注':'Vinayālaṅkāra-ṭīkā','度疑古复注':'Kaṅkhāvitaraṇī-purāṇaṭīkā','度疑新复注':'Kaṅkhāvitaraṇī-abhinavaṭīkā','戒训精要古复注':'Khuddasikkhā-purāṇaṭīkā','戒训精要新复注':'Khuddasikkhā-abhinavaṭīkā','律抉择':'Vinayavinicchaya','名词灯明复注':'Abhidhānappadīpikāṭīkā','大义注':'Mahāaṭṭhakathā','安达义注':'Andhakaṭṭhakathā','古伦地义注':'Kurundaṭṭhakathā','大复注句解':'Mahāgaṇṭhipada','略义注':'Saṅkhepaṭṭhakathā'}
body_start=s.index('{{ai}}')
for cn,pa in M.items():
    k='《%s》'%cn
    i=s.find(k,body_start)
    if i<0: continue
    after=s[i+len(k):i+len(k)+3]
    if after.startswith('（') : continue
    s=s[:i]+'《%s（%s）》'%(cn,pa)+s[i+len(k):]
open(p,'w').write(s)
