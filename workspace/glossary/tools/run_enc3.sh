#!/bin/bash
# 试验：写百科时先查术语表、直接输出带术语标记的百科（ENC3_PROMPT）。bash run_enc3.sh 词 [输出目录]
T=$(cd "$(dirname "$0")" && pwd); W=$T/enc3; mkdir -p $W/log
w="$1"; OUT=${2:-$T/enc3_test}; mkdir -p $OUT
ROWS=$(grep -P "^\| \d+ \| \Q$w\E \|" $T/../master-terms.md)
export T; P=$(python3 - "$w" "$ROWS" "$OUT" <<'PY'
import sys,os
t=open(os.path.join(os.environ['T'],'ENC3_PROMPT.md'),encoding='utf-8').read()
print(t.replace('{WORD}',sys.argv[1]).replace('{ROWS}',sys.argv[2]).replace('{OUTDIR}',sys.argv[3]))
PY
)
start=$(date +%s)
(cd $T && timeout 3000 claude -p "$P" --model claude-opus-5-5 --permission-mode bypassPermissions > "$W/log/$w.out" 2>&1); rc=$?
dur=$(( $(date +%s) - start ))
chk=$(python3 $T/check_marks.py $OUT/$w*.md 2>&1 | tail -1)
echo "$w	rc=$rc	${dur}s	$(ls $OUT/$w*.md 2>/dev/null | wc -l) files	marks:$chk	$(date '+%F %T')" >> $W/status.tsv
python3 $T/hatnote.py >/dev/null 2>&1
python3 $T/set_other_meaning.py >/dev/null 2>&1
