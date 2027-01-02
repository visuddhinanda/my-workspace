# Task: judge candidate new terms from the corpus and draft master-table rows

ENC4 encyclopedia workers found these words used as terms but missing from the master table. Columns: 巴利 | worker's 中文 | one-line note | book-para where seen | found while writing (headword).
```
{ITEMS}
```

For each candidate, check the WikiPali corpus (`wikipali` CLI, one call at a time, `sleep 2` after each; snapshot files may exist at `/mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/snapshots/words/<word>.jsonl`). Decide:
- the **headword spelling** as the corpus uses it (the stem / dictionary form, lower case, with diacritics);
- whether it is already in the table under another spelling: `grep -P '^\| \d+ \| <word> \|' /mnt/visuddhinanda/workspace/my-workspace/workspace/glossary/master-terms.md` (then write a redirect row instead);
- the **category**: 1 always a term, unambiguous; 2 always a term, ambiguous; 3 sometimes a term, unambiguous; 4 sometimes a term, ambiguous; 0 not a term at all (ordinary word);
- one row per term sense, plus a 非术语 row if the word also has an ordinary use.

Table rules (user): tags say at a glance which sense it is; persons are 身份+名 (长老名、国王名…); no 「另一」; the untagged main row is the dominant term sense and its Chinese has no 「/」; a 非术语 row's Chinese must not repeat a term row's Chinese; use the user's style (比库、比库尼、甘马、阿拉汉、沙马内拉、沙利子、摩嘎喇那…); a compound that is unambiguous is the main headword for its short form.

Write `{OUT}` (TSV, no header), one line per row:
`巴利<TAB>类<TAB>tag<TAB>重定向<TAB>中文<TAB>简要解释<TAB>依据（book-para + short Pali）`
For category 0 write one line with 类 = 0 and the evidence. Do not edit any other file.
Reply only with the number of lines written.
