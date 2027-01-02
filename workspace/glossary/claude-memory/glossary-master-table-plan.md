---
name: glossary-master-table-plan
description: 用户 2026-12-31 定的术语总表方案：宽收、按词频 500 一组、以百科（语料）定分类/tag/异读/中文
metadata:
  node_type: memory
  type: project
  originSessionId: 96871480-c65d-458b-a60c-9e438616d78d
  modified: 2026-12-31T03:51:29.833Z
---

用户决定（2026-12-31）：先写完已审公共术语前 871 条的百科，之后改用「总表」取代 common-terms。

- 列：巴利（语料存在的拼写）| 类 0–4 | tag | 重定向 | 中文 | 简要解释 | 词频 | 分布（经/律/论 × 根本/义注/复注）| 来源（收录它的原表：律/佛学/论/专名）| 状态（未核 / 百科已核 / 用户已审）。
- tag = 消歧字段：同一词是术语但有歧义（同名多人等）时用来区分义项。
- 收词：四表并集，术语标准放宽（不确定就当术语）；专名只收语料中能找到的，找不到先修正拼写（X sutta 可能实为 xsuttaṃ 等），实在找不到放弃。
- 经名：专名表里的「X sutta」类条目一律不进总表；改为从 WikiPali 长部（34 经）、中部（152 经）目录提取经名收入。其他经名暂不收（2026-12-31 用户定）。
- 按词频 500 一组逐组做，先做前 3000 高频；低频专名可做轻量核查，术语和重要专名写完整百科。
- 原来的分类、歧义、tag、异读、中文都只是初步猜测，最终以百科（语料）为准：确定有两个歧义义项就写两条百科；确定不是术语或某场合不是术语的，要标记并输出证据供人工校对。
- 用户已审的 800 多条仍有效（状态「用户已审」）。公共术语改为从总表按类别过滤得到。

**Why:** 用户自己也无法预先判断很多词是否术语，要靠查语料、写百科才能定，避免猜测。
**How to apply:** 总表流程中每条百科都要结构化回填类/tag/歧义/异读/中文及「非术语证据」；不要沿用旧分类当结论。相关：[[term-four-categories]]、[[common-terms-exclude]]。

**Review rule (2026-12-31):** For table discrepancies found while writing entries, fix 中文/解释 directly when corpus evidence shows the table is wrong; only ask the user about items still undecidable after checking the corpus. Present review items 5 at a time.
**Why:** user said "凡是有证据证明原表中文或者解释错误的，不用问我，直接改".
**How to apply:** corrections go in scratchpad master_overrides.tsv (applied by build_master.py); (superseded 2027-01-02: snapshots are now split per spelling in snapshots/words/ and fully in git, see [[glossary-status-2027-01-02]]).
**Category changes need confirmation (2026-12-31):** if evidence shows distinct senses (e.g. bāhanta 衣外侧条 / 搭臂两端), that is a 类 change. Judge 2 vs 4, propose tags per sense, and ask the user item by item. Never auto-apply a 类 change.
**Headword rule (2026-12-31):** when two spellings compete, the one with higher corpus frequency is the main headword and the other redirects to it. Example: saṃyojaniya 210 vs saññojaniya 68. Applied via a `moveto` override.
**Scripts and data go in git (2026-12-31):** the user said that all scripts and data used by the project must be in git. The glossary pipeline now lives in workspace/glossary/tools/, which holds build_master.py, master_overrides.tsv, build.py, spellchk.py and the rest. Write new scripts and data files there, not to the scratchpad. The scratchpad is only for one-off temporary files.

**Single-worker pipeline (started 2027-01-01, now run_pipeline3.sh 5: one new word per call (run_enc2.sh) plus 5 term-markings. The user said complex high-frequency words must never be written 10 per call, always one at a time):** originally the runner was tools/run_pipeline.sh 5, started with setsid nohup; its log is tools/pipeline.log, and creating tools/STOP stops it. Each cycle writes one new entry from enc_queue.txt (the top 500 by frequency; prompt ENC2_PROMPT.md; status in enc2/status.tsv), then term-marks 5 old entries (run_termmark.sh + TERMMARK_PROMPT.md; checker term_mark_check.py; status in termmark/status.tsv; on failure it retries once, then restores the original). Ambiguous words are written as word@tag.md files plus a word@消歧义.md page. Table findings go to tools/enc_verdicts.tsv, and the user reviews them in batches: category changes need confirmation item by item. The user asked for this (2027-01-01) and will review after about 10 hours.
**Decision (2027-01-01):** after the timing test (about 5.2 min per word on average), the user decided that every word is written one at a time, with no more multi-word calls. To stop a process, kill its whole process tree, including the claude child, or it will keep writing.
**Model (2027-01-01):** the pipeline's `claude -p` calls must pass `--model claude-opus-5-5`. The default in ~/.claude/settings.json is fable, and the user wants Opus for this work.
**Second encyclopedia worker (2027-01-01):** tools/run_encworker.sh writes new entries only, one word at a time. It takes words in enc_queue.txt order and claims each one by creating the directory tools/enc2/lock/<word> (the same mechanism run_enc2.sh uses). Creating tools/STOP2 stops only this worker; STOP stops both. The user allowed it because memory was free.

**Master table is the only working table (user, 2027-01-01):** "我们以后只在总表上面工作，修改。之前的四个来源，都只是存档。" Edit ../master-terms.md directly with tools/master_edit.py (override-style TSV; log in master_edit_log.tsv). build_master.py, master_overrides.tsv, out/ and the four source tables are archive only; build_master.py refuses to run without --force.

**Corpus table check before more encyclopedia (user, 2027-01-01):** new-entry writing is paused. Plan: an LLM proofreads the master table against the corpus, 10 headwords per call but judged one by one (like the 871 batches, not 100–400 per batch), reusing cached searches (now snapshots/words/<spelling>.jsonl via tools/snap.py, plus local KWIC tc/kwic.jsonl) and searching afresh when samples are too few. Output table corrections only, no encyclopedia. Follow the tag rules (class 1 no tag; dominant sense no tag; tag only for real ambiguity; 非术语 row for ordinary use; 书名 tag). Words with an encyclopedia are skipped. If a word the user already reviewed looks wrong, it goes back to the user for reconfirmation. The user confirms, then encyclopedia writing resumes. An earlier, weaker version of this was done 2026-12-31 (rev_*/pnrev_*/strict_* from REVIEW/PN/STRICT_PROMPT, 100–400 words per batch, ~12 samples, auto-applied, never user-confirmed).

**Table-check pipeline (running since 2027-01-01 07:20):** the user said to decide the rest autonomously, without asking, and to use 2 workers. Queue tools/tc/queue.txt (9622 headwords with no encyclopedia entry, by frequency). tc_prep.py builds tc/in/NNNN.md from 20 local KWIC samples (tc/kwic.jsonl, now in git) plus the search.jsonl/search_pn.jsonl caches; with fewer than 3 samples it runs a fresh `wikipali search` under flock /tmp/wikipali_api.lock. TC_PROMPT.md + `claude -p --model claude-opus-5-5`. run_tc.sh w1/w2 claim batches with mkdir tc/lock/NNNN; touch tc/STOP to stop them. tc_applier.sh runs tc_apply.py every 10 minutes. It writes ROW sets for words the user has not reviewed straight into the master table (after format checks), and sets the status to 语料已核. Changes to user-reviewed words go to tc/reconfirm.tsv. ASK, VAR and invalid results go to tc/ask.tsv, variants.tsv and invalid.tsv. These lists are for the user to review later.

**Sutta-name rows (user, 2027-01-01):** a row whose Chinese is 「X经」 is allowed only under a headword ending in sutta. 20 such rows under non-sutta headwords were deleted (e.g. ānanda 阿难达经, abbhuta 稀有经, kosambiya, mahānidāna), and the categories of the rows left were adjusted. Kept: paritta 护卫经, apadāna 譬喻经, milindapañha 弥兰陀问经 (book titles / terms, not sutta names) and utu. ānanda is now class 1 with a single row, 阿难. Reconfirm list: tools/show_reconfirm.py start end (5 per page).

**Final-vowel-length variants (user, 2027-01-01, corrected the same day):** headwords that differ only in final vowel length are the same word ONLY when they refer to the same person, place or concept. A female name ends in a long vowel and is a different word from the short-vowel form: never merge it or turn it into a redirect (the user objected to samanā being merged into samana). 28 wrong merges and 12 wrong redirects were restored from the pre-table-check snapshot; lost senses of spelling variants were moved into the main headword (mani→maṇi etc.). All of these went into the tc_redo queue. Delete the variant headword outright, with no redirect, and merge any sense only it had into the kept headword. 31 pairs were merged by tools/merge_vowel_pairs.py, which also rewrites the encyclopedia marks. Gendered personal names (sumana/sumanā and the like) are different words and stay separate.
**Lunar mansions are terms (user):** star names are term rows with tag 星宿, never 非术语 rows (visākha, visākhā and jeṭṭhā were fixed). A month named after a star is a separate sense with tag 历法 (e.g. phussa: 弗沙宿 vs 弗沙月).
**Unanswered items on a review page count as agreed once the user says 下一页.**
**Large number names are terms (user):** tag 数目 (e.g. ahaha, nirabbuda, sogandhika, aṭaṭa as numbers). Interjections are non-terms.
**Known follow-up:** the table check changes tags, so old encyclopedia marks such as [[dhātu@论]] and [[catusamuṭṭhāna@论]] now point to tags that no longer exist. After tc finishes, run a mark-sync pass. Book-title marks are still missing their headwords, pending the bulk book-title import.

**Same name, different referent = separate senses (user, 2027-01-01, reverses the older rule):** rule quoted: "凡是译名一样，指代不同，不是同一个人/地点的 都算不同条目". Give each distinct person, place or thing sharing a name its own row, with a tag naming who or what it is (长老, 居士, 夜叉, 国王, 城名 …), even when the Chinese is identical. Drop the vague catch-all row 「其他／另有同名者，见原释义」: list each namesake found in the corpus, and delete the ones that cannot be found. The old rule (同名同译不拆行) was in TC_PROMPT and caused ~450 merges in the table check. Those need a redo pass.
**Jātaka titles (user, 2027-01-01):** a 「X本生」 row goes only under a headword ending in jātaka, spelled as in the WikiPali jātaka chapter titles. The TOC is cached in tools/toc/*.json and jataka_names.json. Same-title jātakas get one row each, tagged 第N (e.g. siṅgālajātaka 第113/142/148/152; amba-, kacchapa- and seyyajātaka were split the same way). Title variant readings become redirects to the numbered sense. 22 PTS-style headwords were renamed to the CST titles (jataka_renames.tsv). anaṅgaṇajātaka is kept, though it is attested only in the AN commentary 99-505.
**No hyphens in headwords; vowel-final headword (user, 2027-01-01, "不用问"):** headwords never contain hyphens. tools/dehyphen.py renamed 222 headwords and merged 278 into an existing unhyphenated headword, and rewrote the marks in 390 encyclopedia files. When consonant-stem and vowel-stem headwords compete, the main headword is the vowel-final form (arahanta, not arahant). Do not add diṭṭhadhamma.
**Unattested senses (user):** a proper name or sense that cannot be found in the corpus is deleted without asking. The ASK items (175 words) were sent back to the tc_redo queue to be re-judged under the new rules.
