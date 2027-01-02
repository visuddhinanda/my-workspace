# glossary/tools

These are the scripts and intermediate data behind the glossary tables: the four tables, the common table and the master table `master-terms.md`. Everything in this directory used to sit in a temporary scratchpad and was moved here on 2026-12-31.

## 2027-01-01 起：总表是唯一工作表

- 以后只在 `../master-terms.md` 上工作、修改。原四表（律藏、佛学、论藏、专名）和 `out/`、`master_overrides.tsv`、`build_master.py` 都只是存档。
- 改总表用 `master_edit.py edits.tsv`（格式同原 overrides：`巴利 / tag匹配 / 字段 / 新值 / 依据`，另有字段 `status`），每条修改记入 `master_edit_log.tsv`。
- `build_master.py` 已加保护，不带 `--force` 不会运行；重跑会覆盖对总表的直接修改。

## Main scripts (archived build)

| Script | What it does |
|---|---|
| `build_master.py` | Builds `../master-terms.md`, the master table. Inputs: `out/`, `../vinaya-terms.md`, the `redirects_*.tsv` files, `soft_redirects.tsv`, `freq_local.jsonl`, `../snapshots/dist.jsonl`, `dnmn_suttas.json` and `master_overrides.tsv`. |
| `master_overrides.tsv` | Corrections to the master table, one per line: `word	tag-to-match (* = every tag)	field	new value	evidence`. `field` is one of `cat`, `tag`, `redir`, `zh`, `ex`, `addrow` (value is `cat|tag|redir|zh|ex`) or `moveto` (change the main headword). Setting `cat` to `DEL` deletes the row. |
| `build.py` | Builds the old four tables plus the common table. Usage: `python3 build.py <output directory>`. |
| `spellchk.py` | Checks word frequency against the local CST index, using the same algorithm as WikiPali `/v2/case`. |
| `localfreq.py` | Generates `freq_local.jsonl`. |
| `snap.py` | Reads and writes the corpus snapshots in `../snapshots/words/<word>.jsonl`, one file per Pali spelling. Each line has `src`: `search`, `search_pn`, `dist` or `fresh`. `lines(kind)` returns them in the original order. |
| `fetch_dist.py` | Fetches each word's distribution across the corpus by calling `wikipali dist` and appends the result to `../snapshots/words/<word>.jsonl` (src=dist, via `snap.py`). It sleeps 2 seconds after every call. |

## External dependencies (not in this repo)

- `/home/ubuntu/workspace/mint/api-v13/app/Tools/CaseEnding.php`: the case-ending table.
- `/home/ubuntu/workspace/clove/pali_word/index/*.csv`: the local CST word-frequency index.

## Data directories

- `in/`, `out/`, `val/`: inputs to and outputs from the table-review agents. `out/<table>/*.tsv` holds the source rows.
- `reports/`: evidence reports from each review batch.
- `*_PROMPT.md`, `SPEC.md`: prompts for the review and encyclopedia agents, and the table specification.
- Decision records:
  - `user_review_log.tsv`, `variant_*.tsv`, `strict_*.tsv`: earlier review and variant decisions.
  - `review871_resolved.tsv`: how the 179 issues found while writing the 871 entries were resolved.
  - `enc_name_fixes.tsv`: name changes still to be made in encyclopedia text.

## Term marking (trial)

| File | What it does |
|---|---|
| `export_case_ending.py` | Exports the case-ending table and the sandhi table from mint's `CaseEnding.php` into `case_ending.tsv` and `case_union.tsv`. The first line of each file records the mint commit it came from. |
| `pali_forms.py` | Shared module. Generates inflected forms (same algorithm as `/v2/case`) and reads the local CST index. |
| `build_form_index.py` | Builds the reverse index `term_forms.tsv` (form → main headword, class, tag) from the master table. Rows with class 0 or tag 非术语 are left out. Headwords with no form in the corpus are listed in `term_forms_missing.txt`. |
| `term_candidates.py` | Takes the Pali text of an encyclopedia entry's `{{para}}` citations and lists the term candidates it contains, as exact, enclitic-stripped and compound matches. The Pali text is cached in `para_cache/`, which git ignores. |
