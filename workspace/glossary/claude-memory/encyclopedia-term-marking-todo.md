---
name: encyclopedia-term-marking-todo
description: TODO（以后再处理）：百科生成后用引文巴利词→原型→术语表，交 LLM 加术语标记 [[pali@tag]]
metadata:
  type: project
---

TODO（2026-12-31 记录，尚未开始）：百科正文的人名、地名、术语、书名都要使用术语标记 `[[巴利词头]]`，有重名时写 `[[词头@tag]]`，没有重名的不写 tag。

用户的思路，代替汉字反向替换：
1. 百科生成后，提取每个 `{{para|id=book-para}}`，取出该段的巴利原文。
2. 拆出巴利原文中的每个词，查到它的词典原型（lemma）。
3. 用程序拿这些原型去查术语总表 master-terms，得到本词条涉及的候选术语，包括 tag 和简要解释。
4. 把候选术语和第一次生成的百科一起交给 LLM：由它直接替换，或者输出一张替换表，再由程序应用。

**Why:** 汉字替换容易出错、遗漏；把 1 万条的词表放进提示词也太大。改从引文巴利出发，候选清单就只有本词条用到的那些。生成百科时 LLM 照常输出中文，不带标记。

**How to apply:** 以后处理术语标记时按这个流程来。书名还可以由 `{{para}}` 的书号确定，第 212 号书按段号区分古复注和新复注。相关：[[glossary-master-table-plan]]。

另有两件用户已同意的事：
- WikiPali 全部书名整批加入总表，类 1，tag 为「书名」；书名有重名时写成 `词@书名`。
- 经名只标长部、中部的，其他经名暂时保留《》写法。

**How to find the lemma fast:** don't look up a lemma for every word. Work backwards instead. Build a form → term reverse index: forms come from the forms field in snapshots/dist.jsonl, or from `wikipali forms`. Then look up each word of the quoted Pali in that index. For compounds, also do a substring match on term stems of 4+ letters. False hits are fine, because the LLM decides by context. Use `wikipali word` (one API call per word) only for the few leftover words that look like terms.

**User decisions (2027-01-01):**
- Do not split compounds. A compound that is not in the table is skipped.
- The reverse index ignores class-0 words and headwords with frequency below 5.
- The junk proper-name rows ti, na and tassa were deleted.

**Auto-match list filter (user, 2027-01-01):** a word whose non-term usage far outweighs its term usage (e.g. tatha: almost always "thus/true", only rarely a paccekabuddha name) gets an encyclopedia entry but must not go into the auto-match list given to the LLM. It is noise and needs human marking. Rare senses of ambiguous words are dropped too: for rājā give only 国王, not the yakkha. Watch most closely the words that have a 非术语 row. When unsure, output a table for the user.

**Implementation:**
- tools/kwic_sample.py takes 10 random local corpus samples per word.
- An agent then judges each word (AUTOMATCH_PROMPT.md) and writes auto_match_decisions.tsv with AUTO (and the tags to keep), EXCLUDE or ASK.
- The CST sentence corpus is all lowercase, so capitalization cannot be used to detect names.

**Master table vs auto-match table (user, 2027-01-01):** these are two separate concepts, and the auto-match table is always a subset of the master table. Handle the 387 pending words 20 per page, one per line, numbered. The user names the ones to exclude and the rest go into the auto-match table; this gives a first version. Remaining pending words get a manual pass later, 500 at a time. rājā (king) is definitely a term, so the master row needs fixing.

**Book titles (user, 2027-01-01):** in encyclopedia text, book-title term marks always use the full title, e.g. `[[vibhaṅgapāḷi]]`, not vibhaṅga. When the books are batch-added to the master table, use the full title as the headword (the pāḷi / aṭṭhakathā / ṭīkā form).
**Review table format (user, 2027-01-01):** 15 rows per page, with columns # | Pali | kept sense (Chinese + tag) | brief explanation (its own column) | usage in the 10 samples. Never write a bare tag into the meaning column (misleading).

**Dominant sense gets no tag (user, 2027-01-01):** when one term sense covers the great majority of uses and the rest are rare (e.g. rājā: king in almost every case, rarely a personal name), the dominant sense's row drops its tag and is written plain `[[rājā]]`; only the rare senses keep `[[w@tag]]`. This was screened over the top 3000 words (kwic_multi.jsonl, 20 samples per word), and the proposed changes are listed for the user to review.

**Direct marking at write time (trial, user 2027-01-01):** the encyclopedia flow is search → `tools/term_lookup.py <coords>`, which finds the terms in the cited Pali through term_forms_all.tsv (`build_form_index.py --all`) and prints all their master rows, 非术语 rows included. The LLM then writes the entry with the marks already in (ENC3_PROMPT.md, run_enc3.sh), and `tools/check_marks.py` validates the marks. **A redirect headword is a valid mark** when the corpus spells the word that way; keep marks consistent with the corpus spelling (user). check_marks checks the tag against the redirect's target.
