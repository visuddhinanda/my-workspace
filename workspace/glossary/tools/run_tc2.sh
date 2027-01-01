#!/bin/bash
# 总表语料校对 worker：bash run_tc.sh [worker名]
# 按 tc/queue.txt 顺序每 10 词一批（批号 = 序号/10），mkdir 认领，可多个 worker 并行。
# tc/STOP 存在时做完当前批退出。状态记在 tc/status.tsv。
T=$(cd "$(dirname "$0")" && pwd); C=$T/${TC_DIR:-tc}; mkdir -p $C/in $C/out $C/log $C/lock
me=${1:-w$$}
mapfile -t Q < $C/queue.txt
nb=$(( (${#Q[@]} + 9) / 10 ))
for ((b=0; b<nb; b++)); do
  [ -e $C/STOP ] && { echo "$me STOP $(date '+%F %T')"; exit 0; }
  no=$(printf '%04d' $b)
  mkdir "$C/lock/$no" 2>/dev/null || continue
  grep -q -P "^$no\t" $C/status.tsv 2>/dev/null && continue
  ws=("${Q[@]:$((b*10)):10}")
  TC_DIR=${TC_DIR:-tc} python3 $T/tc_prep.py $no "${ws[@]}" > /dev/null || { echo "$no	prepfail	$me	$(date '+%F %T')" >> $C/status.tsv; continue; }
  P=$(sed -e "s#{IN}#$C/in/$no.md#g" -e "s#{OUT}#$C/out/$no.tsv#g" $T/TC_PROMPT.md)
  [ -f $C/EXTRA_PROMPT.md ] && P="$P

$(cat $C/EXTRA_PROMPT.md)"
  for try in 1 2; do
    start=$(date +%s)
    (cd $C && timeout 3600 claude -p "$P" --model claude-opus-5-5 --permission-mode bypassPermissions > "$C/log/$no.$try.out" 2>&1); rc=$?
    dur=$(( $(date +%s) - start ))
    miss=$(python3 - "$C/out/$no.tsv" "${ws[@]}" <<'PY'
import sys,unicodedata
N=lambda s:unicodedata.normalize('NFC',s.strip())
try: got={N(l.split('\t')[1]) for l in open(sys.argv[1],encoding='utf-8') if l.count('\t')>=1 and l.split('\t')[0] in ('KEEP','ROW','ASK')}
except FileNotFoundError: got=set()
print(','.join(w for w in sys.argv[2:] if N(w) not in got))
PY
)
    [ -z "$miss" ] && break
    P="$P

注意：{OUT} 已有部分结果，只补做这些缺的词：$miss（不要重复已写的词）。"
  done
  echo "$no	rc=$rc	${dur}s	try=$try	miss=$miss	$me	$(date '+%F %T')" >> $C/status.tsv
done
echo "$me DONE $(date '+%F %T')"
