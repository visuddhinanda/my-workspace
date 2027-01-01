#!/bin/bash
# 百科术语标记批处理（单进程顺序）：bash run_termmark.sh 词条列表文件
# 每条：取候选 → claude -p 标记 → 校验；失败则恢复原文。日志在 termmark/。
T=$(cd "$(dirname "$0")" && pwd); G=$(dirname "$T"); W=$T/termmark; mkdir -p $W/bak $W/cand $W/log
while read -r name; do
  [ -z "$name" ] && continue
  f="$G/encyclopedia/$name.md"; [ -f "$f" ] || { echo "$name	MISSINGFILE" >> $W/status.tsv; continue; }
  grep -q -P "^$name\t(PASS|FAIL)" $W/status.tsv 2>/dev/null && continue
  cp "$f" "$W/bak/$name.md"
  python3 $T/term_candidates.py "$f" > "$W/cand/$name.md" 2>>$W/errors.log || { echo "$name	CANDFAIL" >> $W/status.tsv; continue; }
  P=$(sed -e "s#{ENTRY}#$f#g" -e "s#{CAND}#$W/cand/$name.md#g" -e "s#{LOG}#$W/log/$name.tsv#g" $T/TERMMARK_PROMPT.md)
  start=$(date +%s)
  (cd $T && timeout 1200 claude -p "$P" --model claude-opus-5-5 --permission-mode bypassPermissions --allowedTools "Read,Edit,Write,Bash(grep:*),Bash(python3:*)" > "$W/log/$name.out" 2>&1)
  dur=$(( $(date +%s) - start ))
  if python3 $T/term_mark_check.py "$W/bak/$name.md" "$f" > "$W/log/$name.check" 2>&1; then
    echo "$name	PASS	${dur}s	$(head -1 $W/log/$name.check)" >> $W/status.tsv
  else
    cp "$W/bak/$name.md" "$f"
    R=$(tail -1 $W/log/$name.check)
    (cd $T && timeout 1200 claude -p --model claude-opus-5-5 "$P

上次尝试被校验拒绝：$R 。这次务必不要改动任何 *斜体* 内的文字、{{...}} 模板和 frontmatter 的 word/meaning/quality/content_type。" --permission-mode bypassPermissions --allowedTools "Read,Edit,Write,Bash(grep:*),Bash(python3:*)" > "$W/log/$name.out2" 2>&1)
    if python3 $T/term_mark_check.py "$W/bak/$name.md" "$f" > "$W/log/$name.check" 2>&1; then
      echo "$name	PASS	retry	$(head -1 $W/log/$name.check)" >> $W/status.tsv; continue
    fi
    cp "$W/bak/$name.md" "$f"; echo "$name	FAIL	${dur}s	$(tail -1 $W/log/$name.check)" >> $W/status.tsv
  fi
done < "$1"
