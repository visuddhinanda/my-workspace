# Task (ENC4): write encyclopedia entries for one master-table spelling and propose table corrections

Word: `{WORD}`. Its current master-table rows follow. Columns: 序号 | 巴利 | 类 | tag | 重定向 | 中文 | 简要解释 | 词频 | 分布 | 来源 | 状态.
```
{ROWS}
```
Categories:
- 1: always a term, unambiguous
- 2: always a term, ambiguous
- 3: sometimes a term, unambiguous
- 4: sometimes a term, ambiguous

Rows of other headwords that redirect to this one:
```
{REDIRS}
```
A row with tag 非术语 describes the word's ordinary-language use. **Every row is a preliminary guess.** Your job is to settle them from the corpus.

## Read first
- **Corpus snapshot:** `/mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/snapshots/words/{WORD}.jsonl` (JSON lines: word forms with counts, search hits with book-para, distribution). Start from it. If it is missing, or not enough to decide the senses or support a claim, run `wikipali` searches yourself (one call at a time).
- The skill: `/mnt/visuddhinanda/.claude/plugins/marketplaces/wikipali/plugins/wikipali-workspace/skills/encyclopedia/SKILL.md` and its `references/` (entry-types, citation, book-names, taxonomy). Follow its retrieval flow, citation rules and self-check.
- Style examples: only `/mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/encyclopedia/abhijjhādomanassa.md` and `khandha.md`. Do not take other existing entries as style models: many older entries use the wrong 「中文（[[w]]）」 form.

## Hard rules
- The table's 简要解释 is only a hint for picking senses and filtering hits. Never copy it into an entry. Every sentence, including the summary, must come from corpus evidence and carry a citation written in half-width parentheses: `({{para|id=book-para|style=reference}})` (user rule 2027-01-02); several citations for one statement go inside one pair: `({{para|id=A|style=reference}}{{para|id=B|style=reference}})`. Do not add a `title=` parameter (user rule: the site shows the title itself); the skill's examples that still show `title=` are outdated. If there is no evidence, do not write the sentence.
- For term claims, quote the Pali with a Chinese translation and a citation. Check every quote as an exact substring of `wikipali get` output, using a program.
- Narratives about people, places and heavenly realms may be told in descriptive Chinese, but each event still needs its citation. For persons and Buddhas, check the Khuddaka books (Buddhavaṃsa, Apadāna, Thera-/Therīgāthā and their commentaries) for a chapter on them, and state whether one exists.
- Chinese names come from the glossary (`grep -P '^\| \d+ \| WORD \|' ../master-terms.md`); they are for words you leave unmarked. A marked term is written as the mark alone. **Every book title is a term mark (user rule 2027-01-02):** write `[[title]]` with the WikiPali book title, never 《中文书名》 or 《中文（Pali）》. Look the title up in `/mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/tools/book_titles.tsv` (中文 → title) or `tools/books.json` (`title`). Example: not 《度疑新复注（Kaṅkhāvitaraṇī-abhinavaṭīkā）》说, but `[[kaṅkhāvitaraṇī-abhinavaṭīkā]]`说 (use the exact books.json title). Sutta, chapter and story names are not books and may stay in 《》.
- **Term marks come from the term lookup, not from memory.** After retrieval, once you know which passages you will cite, run
  `python3 /mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/tools/term_lookup.py <book-para> <book-para> …`
  with every coordinate you plan to cite (it fetches the Pali, finds the terms in it and prints all their master-table rows, including 非术语 rows). Write the entry **with term marks directly**, using only headwords and tags printed there (plus full book titles). A redirect headword is allowed as a mark when the corpus spells the word that way (keep the mark consistent with the corpus spelling). A row tagged 非术语 tells you the word's ordinary use: where the word is used in that ordinary sense, do not mark it. Words flagged 「多为普通义」 get a mark only when the context clearly uses the term sense. A term mark **replaces** the Chinese word: write `[[vedanā]]` where you would write 受 (the page renders the glossary's Chinese). Mark every occurrence in the prose, in the `summary:` line, and in the Chinese translations of quotations; never touch the Pali text itself (italics or quoted Pali). In sentences about the entry's own headword you may leave that headword unmarked.
- **Never write the Chinese name and the mark together (user rule 2027-01-02).** Wrong: `诸天（[[deva]]）`, `毗摩质多罗（[[vepacitti]]）`, `乾达婆（[[gandhabba]]）`. Right: `诸[[deva]]`, `[[vepacitti]]`, `[[gandhabba@天众名]]`. The mark takes the place of the Chinese word; keep only grammar words around it (诸、之、的). A bracket after Chinese may hold plain Pali only when the sentence discusses that Pali form itself (etymology, spelling, a different inflected form), e.g. 阿修罗（asura）、诸天（sura）的对手. `check_marks.py` reports every `中文（[[…]]）` as an error.
- **Choose the row by its tag, not by the Chinese (user rule 2027-01-02).** Several rows of one headword often share the same Chinese (saṅkhāra 行 / saṅkhāra@缘起 行; kāla 时 / kāla@律学 时). Decide which row a passage uses from the row's **tag** (the category, domain or sense it names) and its 简要解释, checked against the context and the Pali of the passage. Matching the Chinese alone is not enough.
- **Never mark an ordinary use.** When the passage uses the word in the sense of its 非术语 row, or in any everyday sense not covered by a term row, write plain Chinese with no `[[…]]` mark, even if the Chinese happens to equal a term's Chinese.
- **Rows with an empty tag.** A term row whose tag is empty is the dominant default sense: write it as `[[w]]`, without a tag. Only the other senses take `[[w@tag]]`.
- Use the user's style: 比库、比库尼、甘马、伍波萨他、巴帝摩卡、阿拉汉、沙马内拉、巴拉基咖、桑咖地谢沙、沙瓦提、韦萨离、拘萨罗、巴谢那地、沙利子、摩嘎喇那.
- When there are many hits and you used only part of them, end the entry with 「本词条基于前 N / 共 M 条命中撰写」.
- Call the wikipali CLI one call at a time, with `sleep 2` after each call. Never make parallel calls or tight loops.
- Only write the files listed below. Do not copy from other projects.

## Decide the senses first (from the corpus)
Sample the hits across sutta, vinaya and abhidhamma, and across mūla, aṭṭhakathā and ṭīkā. For each real sense, note its approximate share and 1–2 citations. Then choose one case:
- **Single term sense:** write one entry named exactly after its table row (user rule 2027-01-02: everything must match the master table): `{OUTDIR}/{WORD}.md` if that row's tag is empty, otherwise `{OUTDIR}/{WORD}@<tag>.md` with `word: {WORD}@<tag>`. Its `meaning` must equal the row's 中文 exactly. Never write an entry for a (headword, tag) that is not a term row of the table; propose the row instead (REVIEW) and write the entry only after it exists.
- **Two or more term senses (ambiguous):**
  - Write one entry per term row, `{OUTDIR}/{WORD}@<tag>.md` (the untagged main row is `{OUTDIR}/{WORD}.md`); file name, `word`, and `meaning` must match the table row exactly. `tools/check_table.py <files>` must print 「表一致 OK」.
  - If there are **more than two** term senses, also write a disambiguation page, `{OUTDIR}/{WORD}@消歧义.md`, in the Wikipedia disambiguation-page style defined in `tools/DISAMBIG_PROMPT.md` (navigation only: grouped `*` list of `[[{WORD}@tag]]：中文，一句说明`, no citations, ends with `{{disambig}}`).
  - **Hatnote (user rule 2027-01-02):** whenever the word has a disambiguation page (`{WORD}@消歧义.md`, existing or written now), every sense entry of the word starts its body, right after `{{ai}}`, with one line:
    `> 该词是<中文>（<一句说明这个义项>）。关于本词的其他义项参阅 [[{WORD}@消歧义]]`
    followed by a blank line. `tools/hatnote.py` adds it automatically if you forget, but write it yourself.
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
Do not write `other_meaning` yourself: it is filled from the table's 其他释义 column by `set_other_meaning.py`. The body starts with `{{ai}}`. Put intermediate files in `enc4/work/{WORD}/`.

## Table corrections (required)
Do not edit master-terms.md. Write your proposals to `{PROP}` (TSV, no header), one line per change, in master_edit format plus two columns:
`巴利<TAB>tag匹配<TAB>字段<TAB>新值<TAB>依据（book-para + short Pali）<TAB>AUTO|REVIEW`
- tag匹配: the row's current tag, empty for the untagged main row, `*` for all rows of the word.
- 字段: `cat` (新值 = 0–4, or `DEL` to delete the row), `zh`, `ex`, `other` (其他释义, comma-separated), `redir`, `addrow` (新值 = `类|tag|重定向|中文|解释`), `retag` (新值 = new tag), `moveto` (新值 = corpus headword spelling).
- **AUTO** (applied without review; user rule): headword spelling → corpus spelling (`moveto`); deleting a sense with no corpus support (`cat DEL`); splitting a vague 其他 row into several same-name rows (`addrow`); removing the tag of an overwhelmingly dominant main sense (`retag` to empty); fixing 简要解释 or the style of the Chinese (`ex`, `zh`, `other`).
- **REVIEW** (the user decides): changing 类, adding a new sense, judging the word non-term, merging headwords, renaming a tag.
- Tag rules (user): tags must say at a glance which sense it is (e.g. 诸法、教法、五盖); persons are 身份+名 (长老名、国王名、比库尼名), never 「另一」 or a bare source such as 本生; titles are 「某某的称号」, aliases of gods 「某神的别称」; if ordinary (非术语) use outweighs term use in the corpus, the term row gets a tag even when it is the only term sense (e.g. sāmi@属格 + sāmi@非术语) — propose that retag as REVIEW; relation tags like 「X之父」 stay as they are. The untagged main row's Chinese must not contain 「/」. A 非术语 row's Chinese must not repeat a term row's Chinese of the same spelling.
- If everything is right, write one line: `{WORD}<TAB>*<TAB>OK<TAB><TAB><TAB>AUTO`.

## Missing terms
Where your text needs a term that is not in the master table (term_lookup did not print it), write plain Chinese, not a mark, and list it in `{NEWT}` (TSV, no header): `巴利<TAB>中文<TAB>一句说明<TAB>book-para`. The user approves new terms later.

## Check marks before finishing
Run `python3 /mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/tools/term_lookup.py --md <entry>` once more on the finished entry if you added citations, then
`python3 /mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/tools/check_marks.py <entry files>` and fix every problem it reports (it must print OK).

## Finish
Reply only with: the files written, the sense decision, and the number of proposal lines (AUTO / REVIEW) and missing terms.
