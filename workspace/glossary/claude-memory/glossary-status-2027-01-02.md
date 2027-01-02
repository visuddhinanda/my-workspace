---
name: glossary-status-2027-01-02
description: 术语总表工作在 2027-01-02 换机前的状态、快照新布局、待办；换机后从这里接续
metadata:
  type: project
---

2027-01-02 用户要换电脑继续工作，要求所有脚本、中间产物都进 git（仓库 my-workspace，目录 workspace/glossary/）。tools/.gitignore 只剩锁目录（tc/lock、tc_redo/lock、enc_work/lock）。记忆文件副本也提交在 workspace/glossary/claude-memory/，新机器上可拷回 ~/.claude/projects/<项目>/memory/。

**Snapshot layout (user request 2027-01-02):** the search snapshots are split into one file per Pali spelling, at snapshots/words/<spelling>.jsonl (13209 files). Each line carries `src`, which is one of:
- search: sutta, vinaya and abhidhamma samples plus variant readings.
- search_pn: proper-name samples.
- dist: distribution.
- fresh: live search during table-check.

Lines also carry `_n`, the line number in the original file. Use tools/snap.py for all reads and writes: lines(kind), records(kind), get(word), done(kind), append(kind, rec). The old search.jsonl, search_pn.jsonl, dist.jsonl and tc/search_fresh.jsonl files are retired. fetch*.py, tc_prep.py, pali_forms.load_dist_forms() and the other scripts have all been switched over.

**State at handoff:**
- The main table-check pass is finished: all 963 batches applied. The same-name split redo in tc_redo is also finished: all 91 batches applied. No worker is running.
- Pending for the user:
  - tc_redo/reconfirm.tsv (about 91 items) and the rest of tc/reconfirm.tsv. Use show_reconfirm.py (check whether it needs TC_DIR=tc_redo) and present 5 items per page. apply_reconfirm.py applies the decisions, which are recorded in tc/reconfirm_decisions.tsv.
  - ask.tsv and variants.tsv from both passes.
- Writing new encyclopedia entries stays paused: the tools/STOP and STOP2 files are committed.
- The ENC3 trial (search → term_lookup.py injects the master rows, non-term rows included → the LLM writes the entry with marks → check_marks.py) produced khandha, āpatti and gandhabba in tools/enc3_test/. The user has not yet said whether to adopt ENC3. Still open:
  - Move the 6 trial files into the encyclopedia.
  - Should paññākkhandha (慧蕴) be added to the table?
  - Approve the gandhabba 入胎 sense (enc_verdicts.tsv).
- Other to-dos:
  - Run a mark-sync pass over the old encyclopedia entries (stale tags and headwords; vesāli has 17).
  - Add book titles to the master table.
  - Should samaṇī (吉吉王长女) become a new headword?
  - Fix 6 dangling redirects: pārājikā→pārājikapāḷi, paranimmita vasavattī, tudu→turū, sāhuviriyakusala, viriyasamādhipadhānasaṅkhāra, and one more.

**换机后先办的四件事（用户 2027-01-02 指定）：**
1. 复核项：tc_redo/reconfirm.tsv 约 91 条 + tc/reconfirm.tsv 剩余项，5 条一页给用户，用户说「下一页」即视为本页未答项同意。
2. 新百科流程 ENC3 是否采用（试写 khandha / āpatti / gandhabba 在 tools/enc3_test/，同意则移入 encyclopedia/）。
3. 慧蕴 paññākkhandha 要不要加进总表。
4. gandhabba 的「入胎」义项是否成立（见 tools/enc_verdicts.tsv）。

**How to apply:** on the new machine, pull first and read this note together with [[glossary-master-table-plan]] and [[encyclopedia-term-marking-todo]]. Then give the user the pending reconfirm items, 5 per page.

**进展（2027-01-02 换机后当天）：** 复核全部结案（仅 97 mahinda 待子代理提案 tools/spell2027/mahinda_proposal.tsv 给用户看）；用户采用 ENC3，khandha、āpatti 已移入 encyclopedia/；paññākkhandha 已加入总表。仍待：gandhabba「入胎」义项（gandhabba 四文件留在 tools/enc3_test/）。新百科写作仍暂停；恢复时 run_encworker.sh / run_enc2.sh 改用 ENC3。新规则见 headword-spelling-rule、reconfirm-split-other-auto、compound-main-headword、feminine-pañña-main。
