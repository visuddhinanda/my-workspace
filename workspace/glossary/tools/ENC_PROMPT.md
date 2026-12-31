# 百科词条写作任务（单 worker）

为术语表里已经用户审核过的公共术语写中文百科词条，只生成本地文件，不上传。

## 必读
- 技能说明：/home/ubuntu/.claude/plugins/cache/wikipali/wikipali-workspace/0.5.0/skills/encyclopedia/SKILL.md 及其 references/（entry-types.md、citation.md、book-names.md、taxonomy.md）。检索流程、引用规范、自检照此执行。
- 范例（本仓库已有的同类词条，照它的 frontmatter 与行文风格）：/home/ubuntu/workspace/my-workspace/workspace/projects/patimokkha/encyclopedia/garubhaṇḍa.md 、 gantha/bhikkhunīvibhaṅga.md

## 输入
{BATCH}：每行 `序号<TAB>巴利<TAB>中文译名<TAB>解释<TAB>来源表`。译名用表里的「中文译名」作 meaning，不要另起译名。
**表里的「解释」只用来判断是哪个义项、筛选检索结果，绝不能写进百科（summary 和正文都不行）。百科内容一律由技能流程从语料生成，每一句都要有语料出处；摘要和导言里的概括句也不例外，找不到出处就不写。**

## 输出
每词一个文件：/home/ubuntu/workspace/my-workspace/workspace/glossary/encyclopedia/<巴利>.md（巴利小写，保留附加符号）。
frontmatter：
```
---
word: <巴利>
meaning: <中文译名>
summary: <一段话摘要，术语首次出现可写 [[巴利]] 链接>
quality: draft
content_type: markdown-e2
---
```
（不要 channels 字段——暂不上传。）正文从 `{{ai}}` 开始，结构按技能说明。中间产物放 /home/ubuntu/workspace/my-workspace/workspace/glossary/tools/enc_work/<巴利>/。

## 类型与写法
- 来源含「专名」且是人名、佛名、地名、天界名：按技能的人名／地名模板。
  - **叙事部分用描述性中文转述，不必引巴利原文和逐句译文，但每个事件句末必须保留出处模板 {{para|id=…|title=…|style=reference}}。**
  - **人名、佛名必须查小部的《佛种姓》（Buddhavaṃsa）、《譬喻》（Apadāna）、《长老偈》（Theragāthā，女性查《长老尼偈》Therīgāthā）及其义注有没有该人的章节**（用 `wikipali search <词形> --book <书>` 或 `wikipali toc` 定位）。有就单列「小部中的记载」一节，逐章给出处；没有就在该节写明「三书未见专章」。
  - 同名多人按技能要求处理（消歧）。
  - 大城、大人物相关经文成百上千时，「相关经文」只列有代表性的，并在该节末写明「工作集共 N 部相关经文，此处列出 M 部」。
- 其余（术语、法数、律学名目、书名等）：义项分析型，论断句照技能引用规范给巴利原文 + 中译 + 出处。
- 译名风格：比库、比库尼、甘马、伍波萨他、巴帝摩卡、阿拉汉、近事男、近事女、天赐、达上、沙马内拉；引用其他术语用 [[巴利]]。
- 文中提到其他术语时，中文名先查 /home/ubuntu/workspace/my-workspace/workspace/glossary/ 下的 vinaya-terms.md、common-terms.md、abhi-terms.md、buddhist-terms.md、proper-names.md（`grep -E '^\| [0-9]+ \| 巴利 '`），有就用表里的译名，没有才自拟；自拟的书名、章节名首次出现必须括注巴利原名。
- 篇幅适中：术语条目一般 3–6 个小节、8–20 条出处；名目性的小词（如「非X缘」、「X之一」）可以短，但仍须有出处。
- 若 /home/ubuntu/workspace/my-workspace/workspace/projects/patimokkha/encyclopedia/ 下（含子目录）已有同名**术语**词条（tag 不是「十七特征」之类的专项）：复制过来，删去 channels 字段和 {{ai}} 后的空行，核对 meaning 与表一致，并把正文里与 meaning 不同的旧译名统一成 meaning（如「僧始终」→「桑咖地谢沙」），其余不重写。**人名、地名、天界名不复制，一律按人名／地名模板新写**（patimokkha 里的是律学专项写法）。

- 命中很多、只用了一部分时，按技能「诚实性」一节，在词条末尾注明「本词条基于前 N / 共 M 条命中撰写」。

## 调用纪律
- 一次只调一个 wikipali 命令，每次调用后 `sleep 2`；不要并行、不要连续不停地调用。
- 引文必须来自 `wikipali get` 的全文，按技能自检第 4 条用程序核对子串。

## 完成后
只回复：每个词的文件名、类型、出处条数；以及跳过或拿不准的词与原因。
