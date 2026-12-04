# 律藏书名术语表（根本 / 义注 / 复注）

> 草稿，2026-12-04。书号、起始段、巴利书名、缩写取自 `wikipali books --json`（WikiPali 书目，tag 含 vinaya 的全部条目）。
> 「现用中文名」统计自 `encyclopedia/` 下全部词条里「《中文（Pali）》」的写法，括号里是出现次数。另一个来源是插件 encyclopedia skill 的 `references/book-names.md`，标为「skill 表」。
> **「巴利拼写」「定名」两栏是 Claude 的建议，由用户改定。** 定名后再统一替换词条正文，并同步 skill 表。

## 说明

- **book 号与书不是一一对应**：一个 book 可以装几部书，按起始段落位。例如 207 号，1215 段以前是巴蒂摩卡本文，1215 段起是《疑惑度脱》。
- **层次**：
  - 「根本」：律藏五部，加巴蒂摩卡本文；
  - 「义注」：注释根本典的书；
  - 「复注」：注释义注的书；
  - 「手册」：律学纲要、抉择类著作及其注释。WikiPali 的 tag 把这类都标作 ṭīkā，这里单列，以免和复注混淆。
- 已有的不一致都列在「现用中文名」里，「问题」栏有简短说明。
- **以第一章名称代指整卷**：巴利书名常用第一章（第一篇）的名称代指整卷，这是常见现象，不算名实不符。例如《巴拉基咖巴利》（pārājikapāḷi）收到尼萨耆篇为止，《普端严·巴拉基咖注》（pārājikakaṇḍa-aṭṭhakathā）也注到尼萨耆篇。写词条时照实说明各卷范围即可，不必称为“不一致”。

### 建议的取舍原则

- **巴利拼写**：
  - 取 WikiPali 章节名（toc）的写法，去掉 (VN)、(SP)、(SAD) 这类前缀，一律小写。
  - 以 -o 结尾的主格改成词干，比如 Vinayavinicchayo 写作 Vinayavinicchaya。
  - 复注保留连字符 -ṭīkā，和 WikiPali、现用写法一致。
  - 有多种写法时，取现用最多的那一种，以减少改动。
- **定名**：
  - 优先沿用现用最多的译名。
  - 书名本身就是专名的，不加“复注”，比如《精髓义灯》《除疑》。
  - 巴利名里带 -ṭīkā 的才加“复注”，比如《金刚觉复注》。
  - 同一部书的旧注、新注，用“旧复注 / 新复注”成对区分。
  - 巴利拼写以 pāḷi 结尾的（根本典），定名后面加“巴利”，如“小品巴利”。
- **律藏各部**：不加“律藏·”前缀。只有在律藏以外的上下文里可能混淆时，才写成《律藏·大品》。

## 一、根本（mūla）

| book:起始段 | WikiPali 书名 | 章节名（toc） | 缩写 | 现用中文名 | 巴利拼写 | 别名 | 定名 | 问题 |
|---|---|---|---|---|---|---|---|---|
| 213:3 | vinayapiṭaka | (VN)Pārājikapāḷi | vin1 | 《律藏·经分别（Pārājikapāḷi）》(1)；《经分别（Suttavibhaṅga）》(2) | pārājikapāḷi |  | 巴拉基咖巴利 | Pārājikapāḷi 是书名，Suttavibhaṅga 是分部名，两者混用。书名加“巴利”，避免与罪名“巴拉基咖”同形 |
| 214:3 | vinayapiṭaka | (VN)Pācittiyapāḷi | vin2 | — | pācittiyapāḷi |  | 巴吉帝亚巴利 | 同上 |
| 214:2162 | (VN)Bhikkhunīvibhaṅgo | (VN)Bhikkhunīvibhaṅgo | vin2 | 《比库尼分别（Bhikkhunīvibhaṅga）》(1) | bhikkhunīvibhaṅga |  | 比库尼分别 | 是《巴吉帝亚巴利》的后半部分，不是独立的一本书 |
| （分部名） | — | — | — | 《经分别（Suttavibhaṅga）》(2) | suttavibhaṅga |  | 经分别 | 语料中多指对戒经（论母）的逐词分别（209:2409、210:2784）；统称两部时注释书多用 ubhatovibhaṅga |
| （分部名） | — | — | — | — | ubhatovibhaṅga |  | 两分别 | 比库分别（大分别）与比库尼分别的合称，收在《巴拉基咖巴利》《巴吉帝亚巴利》两书（139:1466、216:2694）；用户 2026-12-04 加 |
| 215:3 | vinayapiṭaka | (VN)Mahāvaggapāḷi | vin3 | 《大品（Mahāvaggapāḷi）》(4)；《律藏·大品（Mahāvaggapāḷi）》(3) | mahāvaggapāḷi@律藏 |  | 大品巴利 | 有无“律藏·”前缀 |
| 216:3 | vinayapiṭaka | (VN)Cūḷavaggapāḷi | vin4 | 《小品（Cūḷavaggapāḷi）》(8)；《律藏·小品（Cūḷavaggapāḷi）》(1) | cūḷavaggapāḷi |  | 小品巴利 | 同上 |
| 217:3 | vinayapiṭaka | (VN)Parivārapāḷi | vin5 | 《附随（Parivāra）》(31)；《附随（Parivārapāḷi）》(17) | parivārapāḷi |  | 附随巴利 | 括注拼写两种；建议统一用 Parivārapāḷi，与其余四部的写法一致 |
| 207:3 | pātimokkhapāḷi | Bhikkhupātimokkhapāḷi | vin6 | 《比库巴蒂摩卡（Bhikkhupātimokkha）》(3) | bhikkhupātimokkha |  | 比库巴蒂摩卡 | 与术语 bhikkhupātimokkha 同名 |
| 207:524 | pātimokkhapāḷi | Bhikkhunīpātimokkhapāḷi | vin6 | — | bhikkhunīpātimokkha |  | 比库尼巴蒂摩卡 |  |

## 二、义注（aṭṭhakathā）

| book:起始段 | WikiPali 书名 | 章节名（toc） | 缩写 | 现用中文名 | 巴利拼写 | 别名 | 定名 | 问题 |
|---|---|---|---|---|---|---|---|---|
| （全书） | samantapāsādikā | — | — | 《普端严（Samantapāsādikā）》(57)；skill 表：一切善见（律注） | samantapāsādikā |  | 普端严 | 普端严 / 一切善见 |
| 138:3 | samantapāsādikā | Pārājikakaṇḍa-aṭṭhakathā | vin1 | 《普端严·巴拉基咖注（Pārājikakaṇḍa-aṭṭhakathā）》(1) | pārājikakaṇḍa-aṭṭhakathā |  | 普端严·巴拉基咖注 | 分卷名，只在需要指明某一卷时用 |
| 139:3 | samantapāsādikā | (SP) Pācittiya-aṭṭhakathā | vin2 | — | pācittiya-aṭṭhakathā |  | 普端严·巴吉帝亚注 |  |
| 139:925 | samantapāsādikā | Bhikkhunīvibhaṅgavaṇṇanā | vin2 | — | bhikkhunīvibhaṅgavaṇṇanā |  | 普端严·比库尼分别注 |  |
| 140:3 | samantapāsādikā | (SP) Mahāvagga-aṭṭhakathā | vin3 | 《普端严·大品注（Mahāvagga-aṭṭhakathā）》(1) | mahāvagga-aṭṭhakathā |  | 普端严·大品注 |  |
| 141:3 | samantapāsādikā | (SP) Cūḷavagga-aṭṭhakathā | vin4 | 《普端严·小品注（Cūḷavagga-aṭṭhakathā）》(1) | cūḷavagga-aṭṭhakathā |  | 普端严·小品注 |  |
| 142:3 | samantapāsādikā | (SP) Parivāra-aṭṭhakathā | vin5 | 正文里写作“《普端严》附随注” | parivāra-aṭṭhakathā |  | 普端严·附随注 |  |
| 207:1215 | kaṅkhāvitaraṇī | Kaṅkhāvitaraṇī-aṭṭhakathā | vin6 | 《疑惑度脱（Kaṅkhāvitaraṇī）》(81)；skill 表：疑惑度脱（戒本注） | kaṅkhāvitaraṇī |  | 疑惑度脱 |  |

**已佚古注**：只在义注、复注里被引用，WikiPali 没有收这些书。

| 现用中文名 | 巴利拼写 | 别名 | 定名 | 问题 |
|---|---|---|---|---|
| 《大义注（Mahāaṭṭhakathā）》(2) | mahāaṭṭhakathā |  | 大义注 |  |
| 《大疏（Mahāpaccarī）》(2)；也有保留巴利原名的 | mahāpaccarī |  | 大筏注 | paccarī 意为“筏”，“大疏”没有译出这层意思。也可以保留巴利原名 |
| 保留巴利原名 | kurundī |  | 古伦地注 | 书名来自 Kurundivallivihāra（204:120，“据说”）或 Kurundīvallivihāra（209:128）寺；原写 Kurundavelu 与语料不符，已改。音译用字待定，也可以保留巴利原名 |

## 三、复注（ṭīkā）

| book:起始段 | WikiPali 书名 | 章节名（toc） | 缩写 | 注释对象 | 现用中文名 | 巴利拼写 | 别名 | 定名 | 问题 |
|---|---|---|---|---|---|---|---|---|---|
| 204:3 | sāratthadīpanī-ṭīkā | Sāratthadīpanī-ṭīkā (paṭhamo bhāgo) | vin1 | 普端严 | 《精髓义灯（Sāratthadīpanī-ṭīkā）》(47)；《精髓义灯（Sāratthadīpanī）》(2)；《显扬心义复注（Sāratthadīpanī-ṭīkā）》(2)；skill 表：显扬心义复注 | sāratthadīpanī-ṭīkā |  | 精髓义灯 | 精髓义灯 / 显扬心义复注两种并存。另外经藏有一部 Sāratthappakāsinī（显扬真义），中文名要拉开距离 |
| 205:3 | sāratthadīpanī-ṭīkā | (SAD) Pārājika-ṭīkā | vin1 | 同上 | （同上） | 同上 |  | 同上 |  |
| 206:3 | sāratthadīpanī-ṭīkā | (SAD) Pācittiya-ṭīkā | vin2 | 同上 | （同上） | 同上 |  | 同上 | 206 还含大品（717）、小品（1753）、附随（2154）各卷 |
| 209:3 | vajirabuddhi-ṭīkā | Vajirabuddhi-ṭīkā | vin1 | 普端严 | 《金刚觉复注（Vajirabuddhi-ṭīkā）》(22)；skill 表同 | vajirabuddhi-ṭīkā |  | 金刚觉复注 |  |
| 210:3 | vimativinodanī-ṭīkā | Bhikkhuvibhaṅgavaṇṇanā | vin1 | 普端严 | 《除疑（Vimativinodanī-ṭīkā）》(32)；《疑惑度脱新注（Vimativinodanī-ṭīkā）》(1)；skill 表：疑惑度脱新注 | vimativinodanī-ṭīkā |  | 除疑 | skill 表译名有误：Vimativinodanī 不是《疑惑度脱》的注，容易和 212 号的书混淆（skill 表已改为“除疑”，2026-12-04） |
| 212:2 | kaṅkhāvitaraṇī | Kaṅkhāvitaraṇīpurāṇa-ṭīkā | vin6 | 疑惑度脱 | 《疑惑度脱旧复注（Kaṅkhāvitaraṇīpurāṇa-ṭīkā）》(21)；《疑惑度脱旧复注（Kaṅkhāvitaraṇī-purāṇaṭīkā）》(1) | kaṅkhāvitaraṇīpurāṇa-ṭīkā |  | 疑惑度脱旧复注 | 括注拼写两种，取多数 |
| 212:671 | kaṅkhāvitaraṇī | Kaṅkhāvitaraṇī-abhinavaṭīkā | vin6 | 疑惑度脱 | 《疑惑度脱新复注（Kaṅkhāvitaraṇī-abhinavaṭīkā）》(56) | kaṅkhāvitaraṇī-abhinavaṭīkā | vinayatthamañjūsā（212:2517 尾题；同句又称 līnatthappakāsanī，与 uttaravinicchaya-ṭīkā 的自题名同形） | 疑惑度脱新复注 |  |
| 211:3 | vinayālaṅkāra-ṭīkā | Vinayālaṅkāra-ṭīkā | vin7 | 律摄义注 | 《律庄严复注（Vinayālaṅkāra-ṭīkā）》(13)；skill 表同 | vinayālaṅkāra-ṭīkā |  | 律庄严复注 |  |
| 202:3 | pācityādiyojanā | Pācityādiyojanā | vin2 | 普端严（巴吉帝亚巴利以下各卷） | 《巴吉帝亚等文法解（Pācityādiyojanā）》(7)；《巴吉帝亚等义疏（Pācityādiyojanā）》(3)；skill 表：波逸提等文法解 | pācityādiyojanā |  | 巴吉帝亚等注释义 | 用户定为复注（2026-12-04）。书前偈说明本书是对《普端严》巴吉帝亚以下各卷的释读：“*Mahākāruṇikaṃ nāthaṃ, abhinatvā samāsato; Pācityādivaṇṇanāya, karissāmatthayojanaṃ*”（礼敬大悲怙主后，我将简要地为巴吉帝亚等注作义的连结）(202:5–6)；书末：“*Iti bhadantajāgarattherena katā Pācityādivaṇṇanāya yojanā samattā*”（如是，贾伽拉长老所作的巴吉帝亚等注之连结完毕）(202:2991–2992)。各节题为“…sikkhāpada-atthayojanā”。即：对象是义注（戒律书），方法是逐句连结词义、说明格位，不是文法书。“文法解”不妥；skill 表还用旧译“波逸提” |

## 四、律学手册及其注释

| book:起始段 | WikiPali 书名 | 章节名（toc） | 缩写 | 现用中文名 | 巴利拼写 | 别名 | 定名 | 问题 |
|---|---|---|---|---|---|---|---|---|
| 208:3 | vinayasaṅgaha-aṭṭhakathā | Vinayasaṅgaha-aṭṭhakathā | vin7 | 《律摄义注（Vinayasaṅgaha-aṭṭhakathā）》(15)；skill 表同 | vinayasaṅgaha-aṭṭhakathā |  | 律摄义注 | 名为义注，实为律学纲要（Pālimuttakavinayavinicchayasaṅgaha） |
| 200:2 | vinayavinicchayo | Vinayavinicchayo | vin8 | 《律抉择（Vinayavinicchaya）》(12)；skill 表同 | vinayavinicchaya |  | 律抉择 |  |
| 201:2 | vinayavinicchaya-ṭīkā | Vinayavinicchaya-ṭīkā | vin8 | 《律抉择复注（Vinayavinicchaya-ṭīkā）》(40) | vinayavinicchaya-ṭīkā | vinayatthasārasandīpanī（201:4266、5110 书末自题） | 律抉择复注 |  |
| 200:10176 | uttaravinicchayo | Uttaravinicchayo | vin9 | 《上抉择（Uttaravinicchaya）》(20)；《后抉择（Uttaravinicchaya）》(2)；skill 表：后抉择 | uttaravinicchaya |  | 答抉择 | 用户定名 2026-12-04。复注释书名：uttara 是“答”——附随本为问答体，本书略去问题、只以解答作抉择（201:151、201:154；本书 200:10228–10229）。“上”只是偈中双关（200:13255、201:4290），“后”无原文依据 |
| 201:4270 | uttaravinicchaya-ṭīkā | Uttaravinicchaya-ṭīkā | vin9 | 《上抉择复注（Uttaravinicchaya-ṭīkā）》(20) | uttaravinicchaya-ṭīkā | līnatthapakāsanī（201:5111 书末自题） | 答抉择复注 | 随上一行 |
| 203:3 | khuddasikkhā | Khuddasikkhā | vin10 | 《小学（Khuddasikkhā）》(6)；《小学处（Khuddasikkhā）》(1)；skill 表：小学处 | khuddasikkhā |  | 戒训精要 | 用户定名 2026-12-04（原拟 小学 / 小学处） |
| 203:1620 | khuddasikkhā | Khuddasikkhā-purāṇaṭīkā | vin10 | 《小学复注（Khuddasikkhā-purāṇaṭīkā）》(2)；《小学处旧复注（Khuddasikkhā-purāṇaṭīkā）》(1) | khuddasikkhā-purāṇaṭīkā |  | 戒训精要旧复注 | 与“疑惑度脱旧复注 / 新复注”成对 |
| 203:2361 | khuddasikkhā | Khuddasikkhā-abhinavaṭīkā | — | 《小学新复注（Khuddasikkhā-abhinavaṭīkā）》(2) | khuddasikkhā-abhinavaṭīkā |  | 戒训精要新复注 |  |
| 203:3100 | mūlasikkhā | Mūlasikkhā | — | 《根本学（Mūlasikkhā）》(3)；skill 表：根本学处 | mūlasikkhā |  | 戒训基础 | 用户定名 2026-12-04（原拟 根本学 / 根本学处），与“戒训精要”成对 |
| 203:3481 | mūlasikkhā | Mūlasikkhā-ṭīkā | vin11 | 《根本学复注（Mūlasikkhā-ṭīkā）》(2) | mūlasikkhā-ṭīkā |  | 戒训基础复注 |  |


## 待定事项（汇总）

1. Samantapāsādikā：建议用“普端严”，不用“一切善见”。分卷名统一写成“普端严·X注”。
2. Sāratthadīpanī-ṭīkā：建议用“精髓义灯”，不用“显扬心义复注”。
3. Vimativinodanī-ṭīkā：建议用“除疑”。skill 表里的“疑惑度脱新注”已改为“除疑”。
4. Uttaravinicchaya：已定为“答抉择”（2026-12-04），复注为“答抉择复注”。
5. Khuddasikkhā 已定为“戒训精要”，两部复注为“戒训精要旧复注 / 新复注”。Mūlasikkhā 已定为“戒训基础”，其复注为“戒训基础复注”。
6. Pācityādiyojanā：已定为“巴吉帝亚等注释义”，归入复注（2026-12-04）。
7. 律藏五部：
   - 不加“律藏·”前缀；
   - 括注一律用 -pāḷi 形，比如 Parivārapāḷi；
   - 巴利拼写以 pāḷi 结尾的，定名后面一律加“巴利”，如“巴拉基咖巴利”“大品巴利”“附随巴利”，也借此与罪名区分。
8. 已佚古注 Mahāpaccarī、Kurundī：意译还是保留巴利原名？
9. 定名后，同步插件 `wikipali-workspace` 的 `skills/encyclopedia/references/book-names.md`。
