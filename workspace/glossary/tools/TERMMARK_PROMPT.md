# Task: add term marks to one encyclopedia entry

You are editing one Chinese encyclopedia entry: `{ENTRY}`. Replace Chinese renderings of glossary terms with term marks. A term mark is written `[[巴利词头]]`, or `[[巴利词头@tag]]` when the headword has several senses. When the page is shown, the glossary supplies the Chinese name for each mark.

## Inputs
- The entry: `{ENTRY}`.
- The candidate list: `{CAND}`. These are the glossary terms found in the Pali text this entry quotes. Each row gives:
  - the main headword;
  - its senses, written as `tag：中文｜简要解释` (`—` means no tag);
  - the Pali forms seen in the quotes;
  - the paragraphs the forms come from.

  Only these headwords may be marked. The candidates come from the auto-match table, a subset of the master glossary that leaves out words whose usage is mostly non-technical.
- To look up a headword's rows (类 = category, tag, 中文, 简要解释), run: `grep -P '^\| \d+ \| HEADWORD \|' ../master-terms.md`.

## What to mark
1. **Prose and summary.** This covers the body text and the `summary:` line in the frontmatter. Mark every place where the Chinese wording renders one of the candidate terms in its technical sense. The wording need not match the glossary's 中文 column.
2. **Chinese translations of quotations.** This is the Chinese text in brackets or quotation marks right after a Pali quote. Mark the Chinese there in the same way.
3. **The category decides the mark:**
   - 类 1: mark as `[[w]]`.
   - 类 2: choose the tag that fits the context and write `[[w@tag]]`.
   - 类 3: mark as `[[w]]` only where the word is used as a term. If it is used in its ordinary sense (the 非术语 row), do not mark it.
   - 类 4: first decide whether this use is a term. If it is, write `[[w@tag]]` with the right tag.
   - Never mark a 非术语 sense.

   A term row with an empty tag is the dominant default sense: write `[[w]]` for it; only the other senses take `[[w@tag]]`.
   The mark must name an existing table row exactly: `[[w]]` only for the untagged row; if the only term row carries a tag, write `[[w@tag]]`.
4. **Pali in brackets after a mark.** When Chinese is immediately followed by its Pali in brackets, e.g. `贪忧（abhijjhādomanassa）`, replace the whole thing with `[[abhijjhādomanassa]]` and drop the bracketed Pali. Exception: keep the brackets when the bracketed Pali is a different inflected or compound form that the sentence is discussing.
4b. **Chinese followed by a bracketed mark.** `诸天（[[deva]]）` or `毗摩质多罗（[[vepacitti]]）` is wrong (user rule 2027-01-02). Replace the Chinese name and the bracket with the mark alone: `诸[[deva]]`, `[[vepacitti]]`; keep grammar words like 诸、之、的. Fix every such case you see, including marks that were already in the entry.
5. **Marks already in the entry.** Keep any existing `[[...]]`. If one carries a tag that doesn't exist in the master table, fix it to a tag that exists. Do not remove existing marks.
6. **Repeats.** Mark each occurrence, not only the first. Inside a sentence whose subject is the entry's own headword, you may leave the headword unmarked.
7. **When unsure,** leave the text unmarked. A missed mark is better than a wrong one.

## Never change
- Pali text, whether in *italics* or in quotes.
- `{{para|...}}` templates, `{{ai}}`, `{{toc}}`, headings' structure, or links.
- The frontmatter fields `word`, `meaning`, `quality` and `content_type`.
- Facts, wording or the order of sentences. Change only the term words themselves, and add or remove as little grammar around them as the sentence needs to read naturally.
- Book titles in 《》. Leave them for now; they will be handled separately.

## Output
- Edit `{ENTRY}` in place.
- Write a replacement log to `{LOG}` as TSV with the columns `原文片段<TAB>替换后<TAB>理由（类/tag 选择）`, one line per distinct replacement type.
- If you found a term used in a sense that is ambiguous but missing from the master table, add a line `MISSING<TAB>headword<TAB>sense found<TAB>book-para` to the log.
- Do not edit any other file. Do not call the wikipali API.
