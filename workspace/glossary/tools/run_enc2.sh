#!/bin/bash
# 写一个词的百科（按 ENC2_PROMPT）：bash run_enc2.sh 词
T=$(cd "$(dirname "$0")" && pwd); G=$(dirname "$T"); W=$T/enc2; mkdir -p $W/log
w="$1"
grep -q -P "^$w\t" $W/status.tsv 2>/dev/null && exit 0
mkdir -p $W/lock; mkdir "$W/lock/$w" 2>/dev/null || exit 0   # 认领：多 worker 不重复写同一词
ROWS=$(grep -P "^\| \d+ \| \Q$w\E \|" $G/master-terms.md)
export T; P=$(python3 - "$w" "$ROWS" <<'PY'
import sys
t=open(sys.argv[0] if False else __import__('os').path.join(__import__('os').environ['T'],'ENC2_PROMPT.md'),encoding='utf-8').read()
print(t.replace('{WORD}',sys.argv[1]).replace('{ROWS}',sys.argv[2]))
PY
)
before=$(ls $G/encyclopedia | wc -l); start=$(date +%s)
(cd $T && timeout 3000 claude -p "$P" --model claude-opus-5-5 --permission-mode bypassPermissions > "$W/log/$w.out" 2>&1); rc=$?
dur=$(( $(date +%s) - start )); after=$(ls $G/encyclopedia | wc -l)
nv=$(grep -c -P "^\Q$w\E\t" $T/enc_verdicts.tsv 2>/dev/null)
echo "$w	rc=$rc	${dur}s	files+$((after-before))	verdicts=$nv	$(date '+%F %T')" >> $W/status.tsv
