你修订已写好的百科词条（/home/ubuntu/workspace/my-workspace/workspace/glossary/encyclopedia/<词>.md），只改下列问题，其余不动。规范照 /home/ubuntu/.claude/plugins/cache/wikipali/wikipali-workspace/0.5.0/skills/encyclopedia/SKILL.md：任何论断须有语料出处（巴利原文 + 中译 + {{para}}），引文须来自 `wikipali get` 全文；需要新检索时一次只调一个 wikipali 命令、每次后 `sleep 2`。术语表的「解释」不能作为内容来源。

1. bhagavā、cittasamuṭṭhāna、samaṇa、sikkhāpada、viññāṇa：摘要（summary）和开头定义段里有疑似直接取自术语表解释的句子（如 sikkhāpada「狭义指……七灭诤以外」、samaṇa「出家修行者」、viññāṇa「缘起第三支」、bhagavā「佛陀的称号」、cittasamuṭṭhāna「由心生起的」）。逐句核对：正文里有语料出处支持的保留并确保摘要与正文一致；无出处的删去或改写成有出处的表述。
2. adinnādāna：摘要中「离偷盗是五学处之一」、导言「十不善业道之一」两句补出处（检索语料），找不到就删。
3. paṭiccasamuppāda、vesāli：只用了部分命中却未注明。paṭiccasamuppāda 末尾补「本词条基于前 N / 共 M 条命中撰写」（N、M 用 `wikipali search --lemma` 的 count 与实际工作集数）；vesāli 的「相关经文」节末补「工作集共 N 部相关经文，此处列出 M 部」。
4. anottappa：黑体命中 15 条只引了 8 条，补引其余黑体命中（`wikipali search --lemma anottappa --bold`）。
5. abhibhāyatana：摘要把义注说的「内无色想（ajjhattaṃ arūpasaññī）只是导师说法的变化」误写成「内有色想」，按 193-502、184-206 原文改正。
6. saṅkhatadhamma：关于《法句》70 异读 saṅkhātadhamma「指人」的说法是作者自己的语法判断，无注释依据：找注释出处，找不到就只保留原文与异读事实，删去该判断。
7. sekkha：补查异读 sekha（语料中 sekha 拼法常见），把 sekha 拼法的黑体命中补入并在开头注明异读。

每改一个文件后用程序核对引文是原文子串。只改这些文件和你自己的工作目录 /home/ubuntu/workspace/my-workspace/workspace/glossary/tools/enc_work/_fix/。不留后台进程（不要动主会话的后台抓取任务）。完成后报告每个文件改了什么。
