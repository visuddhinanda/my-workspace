# kāla、bhāva 词头复查（2027-01-02）

只读调查，没有改 master-terms.md。检索：kāla 用了 8 次，bhāva 用了 6 次（count / search / phrase / get）。

---

## 一、kāla（master-terms.md 第 168–170 行）

### 1. 发现的问题

**问题 1：主义项「时间、时机；死亡」基本是普通词，不是术语义。**
- 之前 auto_match 审定时已经记录：「10/10 皆属（yasmiṃ kāle、kālo bhante、ettakaṃ kālaṃ）；但此义实为普通“时间”，疑应视作非术语」（tools/auto_match_decisions.tsv 第 33 行，结论 EXCLUDE）。后来 master_edit_log 第 1442 行又把它定成了不带 tag 的主义项，前后矛盾。
- 例句都是日常的「时候」：213:23 `kālaṃ viditvā pucchanti, kālaṃ viditvā na pucchanti`；215:2626 `yassa dāni kālaṃ maññasī`；214:391 `hemantike kāle`。
- 「死亡」只出现在 `kālaṃ karoti`（命终）这个委婉说法里，也是普通用法：215:2045 `pañcamaṃ divasaṃ seṭṭhi gahapati kālaṃ karissatī`；216:2502 `aññatarā bhikkhunī kālaṃ karontī`。词典把它列为死的同义词（9:1160 `Kālassa kiriyattā kālo, attabhāvassa antaṃ karotīti vā kālo`；21:3510 `kālo samaya maccusu`）。不必单独成行，并进非术语行就行。
- 「时间、时机；死亡」中间有分号，不符合「主词意思单一」的要求。

**问题 2：tag「律学」是领域名，不符合规则。** 应换成义项词。这个义项本身语料里确实有，而且和 vikāla 成对出现：
- 214:822（非时食戒）`Kāle vikālasaññī, āpatti dukkaṭassa. Kāle vematiko, āpatti dukkaṭassa.`
- 215:1567 `kāle paṭiggahitaṃ kāle nippakkaṃ kāle saṃsaṭṭhaṃ`；215:1565 `kāle paṭiggahetvā kāle paribhuñjitu`
- 215:1777 `yāmakālikaṃ, tadahu paṭiggahitaṃ kāle kappati, vikāle na kappati`
- 217:2013（附随）`Atthāpatti kāle āpajjati, no vikāle; atthāpatti vikāle āpajjati, no kāle`
- 另有报斋时的套语 `kālaṃ ārocāpesi – kālo, bhante, niṭṭhitaṃ bhattaṃ`（215:2149、215:1749、213:31 等，fuzzy 检索命中 2433 段），这里的 kāla 指「饭食的时候」，和戒律的「时」相关。
- 这是 kāla 最有把握的术语义，应当升为主义项（见「拿不准」第 1 条）。

**问题 3：「黑」义在语料里几乎都写作 kāḷa（卷舌 ḷ），不该挂在 kāla 下面。**
- 词频：kāḷavaṇṇa 73，kālavaṇṇa 1；kāḷakaṇṇī 93，kālakaṇṇī 4；kāḷa 一族共 293 次。
- 例：170:1108 `Seyyathāpi, āvuso, kāḷo ca balībaddo odāto ca balībaddo`；164:1245 `‘kāḷo samaṇo gotamo’ti … ‘na kāḷo samaṇo gotamo, sāmo samaṇo gotamo’`；64:1119 `tambo vā kāḷo vā seto vā`。
- 按「语料拼写优先」，「黑」应当放到 kāḷa 词头下。总表里现在**没有 kāḷa 词头**（只有 kāḷaka、kāḷasilā、kāḷanāga 等复合词），需要新建。

**问题 4：丢了人名义项。** 旧专名表 proper-names.md 第 3951–3952 行原有 `kāla | 长老 | 咖叻长老` 和 `kāla | 其他 | 咖叻 | 另有同名者多人`，合并进总表时没有带过来（总表来源一栏仍写着「论、专名」）。语料里的同名者按拼写分成两组：
- **kāla（齿音 l）**：迦罗长老，《法句经》164 偈的缘起。122:2580 `Yo sāsanan ti imaṃ dhammadesanaṃ satthā jetavane viharanto kālattheraṃ ārabbha kathesi`（品名 Kālattheravatthu）。
- **kāḷa（卷舌 ḷ）**，应归到新建的 kāḷa 词头：
  - 龙王：108:66 `kāḷassa nāma nāgarājassa bhavanaṃ pavisitvā`；204:525 `Kāḷaṃ nāma nāgarājānaṃ ānayitvā`
  - 波斯匿王的大臣（无比施故事）：122:2716 `Rañño pana kāḷo ca juṇho cāti dve amaccā ahesuṃ`；104:988 `Tassañca parisati kāḷo ca juṇho cāti dve amaccā honti`
  - 《摩鲁达本生》里的长老：110:1210 `Eko kāḷatthero nāma, eko juṇhatthero nāma … ‘bhante kāḷa, sītaṃ nāma kasmiṃ kāle hotī’`
  - 《相鹿本生》里的鹿：110:1104 `Kāḷo paccāgacchantopi … Lakkhaṇo pana …`
  - 反例：194:383 `Chavivaṇṇena so kāḷo, na nāmena`（注释明说这里的「黑」说的是肤色，不是名字）。
- 旧专名表里「咖叻长老：斯里兰卡阿拉汉」这一条没查到：检索 kālatthero / kāḷatthero 各个词形共 12 段，都不是斯里兰卡的长老。

**问题 5：语法里的「时」义没有收。** 语法书把 kāla 当作术语，指时点和时态，与 bhāva 并列：17:1960 `Kālo nāma nimesa khaṇa laya muhutta pubbaṇhādiko, bhāvo nāma kriyā … tasmiṃ kālatthe ca bhāvalakkhaṇe`；17:1797 `bhavissatikāle`。kāla 在「他」类（语法、史传等）出现 1629 次，其中有相当一部分是这个义项。

**问题 6（次要）：「正午前的进食时间」不够准确。** 戒律里的 kāla 指黎明（aruṇuggamana）到正午这一段，是和「非时」（vikāla：`majjhanhike vītivatte yāva aruṇuggamanā`）相对的时段，不只是吃饭的那一刻。

### 2. 建议的新行表

**kāla**

| 类 | tag | 中文 | 简要解释 | 依据 |
|---|---|---|---|---|
| 4 | （空） | 时 | 戒律中可进食的时段：黎明至正午，与 vikāla「非时」相对；时药（yāvakālika）等按此时段受用。 | 214:822、215:1567、215:1777、217:2013 |
| 4 | 时态 | 时 | 语法书中指时点或时态（现在、过去、未来等；kālattha 处格）。 | 17:1960、17:1797 |
| 4 | 长老 | 咖拉长老 | 舍卫城长老，因阻止女施主听法而有《法句经》164 偈。 | 122:2580 |
| 4 | 非术语 | 时间 | 普通的时间、时机、季节；kālaṃ karoti「命终」；作「黑」义时见 kāḷa。 | 213:23、215:2626、215:2045、216:2502 |

删去原来的「非术语 | 黑」行（改挂 kāḷa）。

**kāḷa（新建词头）**

| 类 | tag | 中文 | 简要解释 | 依据 |
|---|---|---|---|---|
| 4 | 龙王 | 咖拉龙王 | 恒河中的龙王，菩萨成道前放入河中的金钵沉入其宫。 | 108:66、204:525 |
| 4 | 大臣 | 咖拉 | 波斯匿王的大臣，在「无比施」时嫌布施浪费。 | 122:2716、104:988 |
| 4 | 长老 | 咖拉长老 | 《摩鲁达本生》里与 Juṇha 长老争论冷在黑月还是白月的长老。 | 110:1210 |
| 4 | 鹿 | 咖拉 | 《相鹿本生》里 Lakkhaṇa 的兄弟，提婆达多的前世。 | 110:1104 |
| 4 | 非术语 | 黑 | 黑色；作肤色时也是普通词。 | 170:1108、164:1245、64:1119 |

### 3. 拿不准的地方

1. **主义项选「戒律的时」还是「语法的时态」。** 这里按「戒律义在三藏根本里最集中、和 vikāla 配对」选了前者。如果只按词次，语法书（他 1629）里的「时」可能更多。要先定下哪一个占优势。
2. **论书里的「时间（施设）」要不要单独成行。** 67:1183 `dhammappavattiñca upādāya paññattimattaṃ kālo`（时间只是依法的生起而施设的概念），这是阿毗达摩的哲学论断；64:1476（死随念）`Kālo pi … animitto` 也是。这里暂时并入非术语行。
3. **人名音译。** 旧专名表用「咖叻」，总表 kāḷanāga 用「咖拉龙王」，kālī 用「咖莉」。这里统一写「咖拉」，请用户定。kāḷanāga 行的「大史中的龙王（即 Mahākāla）」和 108:66 的 Kāḷa 龙王是不是同一位，没有核对。
4. **mahākāla / mahākāḷa、cūḷakāḷa 等复合人名**（122:290 Mahākāḷa 长老，107:2060 `mahākālo nāma kuṭumbiko`）总表里都没有词头，不在这次范围内，只记在这里。
5. 旧专名表的「斯里兰卡阿拉汉 咖叻长老」没查到出处，建议不收。

---

## 二、bhāva（master-terms.md 第 310–312 行）

### 1. 发现的问题

**问题 1：主义项只写了「无人称态」，漏掉了语法书里同样常见的另一个 bhāva 术语——抽象名词义（bhāvataddhita，「tassa bhāvo」）。**
- 无人称（单纯动作）义：17:2705 `Bhavanaṃ bhāvo, so ca kārakantarena asaṃsaṭṭho kevalo bhavanalavanādiko dhātvattho`；17:1960 `bhāvo nāma kriyā`。
- 抽象名词义（和上面不是一回事）：17:2430（Bhāvataddhita 章）`ttatā iccete paccayā honti ‘tassa bhāvo’ iccetasmiṃ atthe`；19:1610 `alasassa bhāvo kammaṃ vā ālasyaṃ`；22:3156 `samaṇassa bhāvo sāmaññaṃ, brāhmaṇassa bhāvo brāhmaññaṃ`。
- 现在的非术语行把「tassa bhāvo」都算成非术语，语法书里的用法也被算进去了。
- 「无人称态」里的「态」只适合动词的 bhāvavācya（被动、主动以外的第三种态）。用在 kita 后缀上（17:1797 `Bhavanaṃ bhāvo. … pāko`，动作名词）就不合适了。

**问题 2：「性根」的中文和依据不准。** 注释书给 bhāva 下的定义是「性色」（bhāvarūpa），不是「根」：23:1009 `… esā itthī, eso purisoti evaṃ pavattā sadda buddhiyo etenāti bhāvo … liṅgādīni etasmiṃ satīti bhāvo. So eva rūpanti bhāvarūpaṃ`。总表 bhāvarūpa 行已经写作「性色」，bhāvadasaka 是「性十法」（23:1139 `Bhāvadasakaṃ kadāci nalabbhati napuṃsakassa`）。itthindriya、purisindriya 才叫「女根、男根」（67:300）。所以中文宜作「性」，tag 宜作「性别」。另外，单独一个 bhāvo 作这个义项的情况很少：abhidhamma 标签下抽查 30 段，只有 23:1009 这一处；auto_match 抽查 10 段里也只有 1 段。这个义义多半出现在复合词里。

**问题 3：漏掉了诗学里的「情」。** 庄严论（Subodhālaṅkāra）和它的疏把 bhāva 当作专门术语，指情感（常情 ṭhāyībhāva 等），和 rasa 相配：9:324 `kāmakodhahāsādikato cittavikāro bhāvo … So ca ṭhāyī byabhicārī sāttiko`；11:2560 `yo bhāvo ratihāsādiko tirohito na … hoti`；10:614 `bhāvo jīvita muccate`。

**问题 4：「有、存在」「意图」这几个义项语料里有，但都属于普通用法，应当写进非术语行的说明里。**
- 词典列出的义项：21:2665 `Bhāvo padatthe sattāya, madhippāya kriyāsu ca`（事物、存在、意图、动作）。
- 存在：11:2005 `Bhāvo sattā ca, abhāvo asattā ca`；24:357 `bhavati saṃvijjatīti bhāvo`。
- 意图、心意：15:933 `Bhāvoti ajjhāsayo … ‘Thīnaṃ bhāvo durājāno’`；24:287 `‘Bhāvo’ti ca adhippāyo vuccati`。
- 和「我」同义：96:1358 `Na hettha satto vā bhāvo vā attā vā upalabbhati`；192:2218 `Bhāva-saddopi attapariyāyo`。
- 「有、存在」作为轮回中的「有」是 bhava，不是 bhāva；「修习」是 bhāvanā（总表第 475 行已有），两者都不归本词头。

**问题 5（次要）：非术语行的中文「状态/本性」用了「/」。** 虽然非术语行里也有先例（sati「记得/有……时」），但最好只写一个词「状态」，其余义项放进说明。

**顺带发现（不在本次范围）：** itthibhāva 行（第 13332 行）写着词频 1、「论 1/0/0」，可是 `wikipali count itthibhāva` 得 94 次；该行类=1（总是术语）、状态「未核」，值得另行复核。

### 2. 建议的新行表

| 类 | tag | 中文 | 简要解释 | 依据 |
|---|---|---|---|---|
| 4 | （空） | 无人称 | 语法书中指不涉及施事、受事的单纯动作义（bhāve、bhāvavācaka），与 kamma、kattu 并列。 | 17:2705、17:1960、17:1797 |
| 4 | 抽象名词 | 性质 | 语法书中 taddhita 后缀所表「tassa bhāvo」（……之性质）义，如 ālasya、sāmañña。 | 17:2430、19:1610、22:3156 |
| 4 | 性别 | 性 | 女性、男性的性色（bhāvarūpa），色法之一，如性十法 bhāvadasaka。 | 23:1009、23:1139 |
| 4 | 情感 | 情 | 诗学（庄严论）中的情，如常情（ṭhāyībhāva）。 | 9:324、11:2560 |
| 4 | 非术语 | 状态 | 注释里解释抽象名词的「……的状态」（kukatassa bhāvo kukkuccaṃ）；也作存在、意图、心意、自我等普通义。 | 179:1366、96:1313、11:2005、15:933、96:1358 |

### 3. 拿不准的地方

1. **语法的两个 bhāva（无人称、抽象名词）要不要合成一行。** 两个都是语法术语，但所指不同；这里按「同名不同指分行」拆开了。如果用户认为都算「语法的 bhāva」，可以合成一行，tag 空，中文写「无人称」，在说明里附上 taddhita 义。
2. **主义项是不是语法义。** master_edit_log 第 1445 行记录「语法~45/性根~1」，本次抽样也支持语法义占优，不过这个数字主要来自「他」类书（1512 次）。如果只看三藏和注释，论藏里的「性」虽然少，却是唯一的教理术语。
3. **「性根」改成「性」或「性色」。** 「性」和 bhāvadasaka「性十法」一致；「性色」和 bhāvarūpa 行重复。这里倾向写「性」。
4. **诗学的「情」算不算本项目要收的术语。** 它只出现在庄严论这一类书里。
5. **96:1358 `satto vā bhāvo vā attā vā` 的 bhāva（实体、我）。** 它出现在《法集论》空性段落的注释里，接近教理用语，这里暂时归入非术语行。
