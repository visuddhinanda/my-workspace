# Task: encyclopedia entries and table checks for a batch of master-table words (processed one after another)

This batch has {N} words, listed at the end of this document together with their current master-table rows. **Handle the words one at a time, in order.** Finish one word completely — all its entry files written, all its verdict lines appended, its self-check passed — before you start the next. Do not research several words at once. Each word gets the same standard of retrieval, citation and self-check as if it were the only word. If a word is running long, still finish it before moving on.

In the rules below, `{WORD}` means the word you are currently working on, and "its rows" means that word's rows in the list at the end.


Master-table columns: 序号 | 巴利 | 类 | tag | 重定向 | 中文 | 简要解释 | 词频 | 分布 | 来源 | 状态.
Categories:
- 1: always a term, unambiguous
- 2: always a term, ambiguous
- 3: sometimes a term, unambiguous
- 4: sometimes a term, ambiguous

A row with tag 非术语 describes the word's ordinary-language use. **Every row is a preliminary guess.** Your job is to settle them from the corpus.

## Read first
- The skill: `/home/ubuntu/.claude/plugins/cache/wikipali/wikipali-workspace/0.5.0/skills/encyclopedia/SKILL.md` and its `references/` (entry-types, citation, book-names, taxonomy). Follow its retrieval flow, citation rules and self-check.
- Style examples: any 2 files in `/home/ubuntu/workspace/my-workspace/workspace/glossary/encyclopedia/`, for example `abhijjhādomanassa.md` and `vesāli.md`.

## Hard rules
- The table's 简要解释 is only a hint for picking senses and filtering hits. Never copy it into an entry. Every sentence, including the summary, must come from corpus evidence and carry a `{{para|id=book-para|title=…|style=reference}}` citation. If there is no evidence, do not write the sentence.
- For term claims, quote the Pali with a Chinese translation and a citation. Check every quote as an exact substring of `wikipali get` output, using a program.
- Narratives about people, places and heavenly realms may be told in descriptive Chinese, but each event still needs its citation. For persons and Buddhas, check the Khuddaka books (Buddhavaṃsa, Apadāna, Thera-/Therīgāthā and their commentaries) for a chapter on them, and state whether one exists.
- Chinese names come from the glossary: `grep -P '^\| \d+ \| WORD \|' ../master-terms.md`. Book names follow the glossary; in prose, write a book as a term mark with its full title, e.g. `[[vibhaṅgapāḷi]]`.
- Mark other terms as `[[headword]]`, or as `[[headword@tag]]` when the headword has two or more term senses. Use only headwords and tags that exist in master-terms. When unsure, leave the word unmarked.
- **Rows with an empty tag.** A term row whose tag is empty is the dominant default sense: write it as `[[w]]`, without a tag. Only the other senses take `[[w@tag]]`.
- Use the user's style: 比库、比库尼、甘马、伍波萨他、巴帝摩卡、阿拉汉、沙马内拉、巴拉基咖、桑咖地谢沙、沙瓦提、韦萨离、拘萨罗、巴谢那地、沙利子、摩嘎喇那.
- When there are many hits and you used only part of them, end the entry with 「本词条基于前 N / 共 M 条命中撰写」.
- Call the wikipali CLI one call at a time, with `sleep 2` after each call. Never make parallel calls or tight loops.
- Only write the files listed below. Do not copy from other projects.

## Decide the senses first (from the corpus)
Sample the hits across sutta, vinaya and abhidhamma, and across mūla, aṭṭhakathā and ṭīkā. For each real sense, note its approximate share and 1–2 citations. Then choose one case:
- **Single term sense:** write one entry, `../encyclopedia/{WORD}.md`.
- **Two or more term senses (ambiguous):**
  - Write one entry per sense, `../encyclopedia/{WORD}@<tag>.md`.
  - Also write a disambiguation page, `../encyclopedia/{WORD}@消歧义.md`. It lists each sense as `[[{WORD}@tag]]`, with a one-line sourced description.
  - Reuse the existing tags when they fit. Create a new tag only for a sense that is clearly real but missing from the table.
- **No term use at all (ordinary word):** write no entry, and record NONTERM with the evidence.
- In **every** case, state whether a non-term use exists and give evidence.

## Frontmatter of each entry
```
---
word: <巴利 or 巴利@tag>
meaning: <中文>
summary: <one-paragraph summary, sourced>
quality: draft
content_type: markdown-e2
---
```
The body starts with `{{ai}}`. Put intermediate files in `enc_work/{WORD}/`.

## Table verdict (required)
Append TSV lines to `enc_verdicts.tsv`, one per finding, without a header:
`{WORD}<TAB>FIELD<TAB>current<TAB>proposed<TAB>evidence (book-para, short Pali)<TAB>confidence HIGH|LOW`

FIELD is one of:
- `CAT` (category)
- `TAG` (rename a tag)
- `ADDSENSE` (a missing sense; proposed = `cat|tag|zh|简要解释`)
- `DELSENSE` (a sense with no corpus support)
- `ZH` (wrong or non-user-style Chinese)
- `EX` (wrong 简要解释)
- `NONTERM` (the word is not a term)
- `VARIANT` (another spelling of this word; proposed = the main headword by frequency)
- `OK` (the rows are confirmed as they are)

Always write at least one line. Write `OK` when nothing needs to change.

## Finish
After the last word, reply only with one line per word: the word, the files written, the sense decision, and the number of verdict lines.

## The words and their current rows
{WORDLIST}
