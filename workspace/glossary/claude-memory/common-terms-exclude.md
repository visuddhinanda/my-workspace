---
name: common-terms-exclude
description: 用户手工判定「不是公共术语」的词记在 glossary/common-terms-exclude.md，生成公共表时必须排除
metadata:
  node_type: memory
  type: project
  originSessionId: 96871480-c65d-458b-a60c-9e438616d78d
  modified: 2026-12-27T15:34:12.948Z
---

`workspace/glossary/common-terms-exclude.md` 是用户确认不是公共术语的词表（2026-12-27 起：kilesa、indriya、pīti、dhammadesanā、sampayuttaka、soka）。

**Why:** 用户不希望这些词下次再被列入公共表或备选公共表。

**How to apply:** 生成或修改 common-terms / common-terms-candidates 时读取此文件并排除其中所有词；用户再指出非公共术语时追加到这个文件，不要只在公共表里手删。公共表规则见 [[term-four-categories]]。
