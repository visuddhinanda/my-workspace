# Task: decide which homograph words go into the automatic term-matching list

## Background
An LLM will later read the Pali quotations in encyclopedia entries and mark terms with `[[headword]]` / `[[headword@tag]]`. It gets a candidate list of terms found in those quotations. Words whose non-term (普通词) usage far outweighs their term usage are noise in that list and lead the LLM into misjudgements. Such words must stay out of the automatic list; a human will mark them by hand.

Categories in the master table (`../master-terms.md`, columns 序号 | 巴利 | 类 | tag | 重定向 | 中文 | 简要解释 | 词频 | 分布 | 来源 | 状态):
- 1: always a term, no ambiguity
- 2: always a term, ambiguous (tag distinguishes senses)
- 3: sometimes a term, no ambiguity
- 4: sometimes a term, ambiguous

A row with tag 非术语 describes the non-term usage.

## Input
`{PART}`: one JSON line per word, `{word, total, samples}`. `samples` holds 10 random occurrences from the CST corpus, each `[book-para, snippet]`, with the matched form in 【】. Forms shared with a more likely other lemma have already been filtered out, but some samples may still really be a different word. Count those as non-term.

For each word, look up its rows in `../master-terms.md` (grep `^| N | word |`).

## Decide per word
Count how many of the 10 samples use a term sense, and which term sense (tag). Then:
- **AUTO**: term senses make up ≥7/10. List the term tags that actually occur in the samples; rare senses that never occur are left out. Example: rājā 国王 common, 夜叉 rare → keep only the dominant sense.
- **EXCLUDE**: term senses ≤2/10. Non-term usage dominates, so the word is not auto-matched.
- **ASK**: 3–6/10. Also ASK when you suspect the 非术语 row is itself really a term sense (e.g. rājā "国王" might deserve marking), or when the samples are too few (total < 10) to judge.
- If `total` is 0, write EXCLUDE and note "语料无".

Be quick and concrete. Judge each sample by its snippet; do not call the wikipali API.

## Output
Append TSV lines to `auto_match_decisions.tsv`, with no header:
`word<TAB>AUTO|EXCLUDE|ASK<TAB>term-sample count (e.g. 8/10)<TAB>tags to keep (comma-separated; empty string for an untagged term row; "-" for EXCLUDE)<TAB>short Chinese note (which senses were seen, why)`

For ASK items, make the note self-contained enough that the user can decide without opening anything: give the term sense(s), the non-term sense, the counts and one typical snippet.

Finish with a count of AUTO / EXCLUDE / ASK. Only write to `auto_match_decisions.tsv`; edit nothing else.
