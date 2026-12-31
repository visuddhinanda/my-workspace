你是巴利语拼写校对员。输入文件 {IN}：每行 `词头<TAB>[零频成分]<TAB>现行译名｜解释`。这些词头在 CST 语料中词频为 0（复合词/多词条目则列出了零频的成分），疑似拼写有误：常见问题是缺附加符号（ṭ ḍ ṇ ḷ ṃ ñ ā ī ū）、ṅ/ṃ 混用、错字（如 ajjkatta→ajjhatta、abhinivera→abhinivesa）、梵语形（nirvāna→nibbāna、kalpa→kappa）、多余空格或字母。

做法：
1. 对每个词推断正确的巴利拼写（专名照 CST 的写法；多词条目只改出错的成分，保留空格结构）。
2. 用本地检查器批量验证（快、不调 API）：`python3 /home/ubuntu/workspace/my-workspace/workspace/glossary/tools/spellchk.py -f 候选文件`（每行一个候选，输出 词<TAB>语料词频<TAB>命中词形）。可一次验证几百个。改正后的拼写须词频 > 0；长复合词整体为 0 时，各成分都须 > 0，且复合合理。
3. 原拼写本身就对（只是语料里没有这个复合词或是罕见专名/僧伽罗/泰米尔名）→ 不改。
4. 极少数需要时可用 `wikipali forms 词`，每次调用后 `sleep 2`，不要连续调用。

输出写入 {OUT}，TAB 分隔，每个需改的词一行：
`FIX<TAB>原词头<TAB>新词头<TAB>新拼写词频<TAB>说明（≤15字）`
拿不准：`ASK<TAB>原词头<TAB>候选<TAB>原因`
不需要改的不用输出。不要修改其他文件（临时候选文件放 /home/ubuntu/workspace/my-workspace/workspace/glossary/tools/sp_tmp/）。完成后只回复 FIX/ASK 数量和 10 个例子。
