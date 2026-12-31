# glossary/tools

These are the scripts and intermediate data behind the glossary tables: the four tables, the common table and the master table `master-terms.md`. Everything in this directory used to sit in a temporary scratchpad and was moved here on 2026-12-31.

## Main scripts

| Script | What it does |
|---|---|
| `build_master.py` | Builds `../master-terms.md`, the master table. Inputs: `out/`, `../vinaya-terms.md`, the `redirects_*.tsv` files, `soft_redirects.tsv`, `freq_local.jsonl`, `../snapshots/dist.jsonl`, `dnmn_suttas.json` and `master_overrides.tsv`. |
| `master_overrides.tsv` | Corrections to the master table, one per line: `word	tag-to-match (* = every tag)	field	new value	evidence`. `field` is one of `cat`, `tag`, `redir`, `zh`, `ex`, `addrow` (value is `cat|tag|redir|zh|ex`) or `moveto` (change the main headword). Setting `cat` to `DEL` deletes the row. |
| `build.py` | Builds the old four tables plus the common table. Usage: `python3 build.py <output directory>`. |
| `spellchk.py` | Checks word frequency against the local CST index, using the same algorithm as WikiPali `/v2/case`. |
| `localfreq.py` | Generates `freq_local.jsonl`. |
| `fetch_dist.py` | Fetches each word's distribution across the corpus by calling `wikipali dist` and appends the result to `../snapshots/dist.jsonl`. It sleeps 2 seconds after every call. |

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
