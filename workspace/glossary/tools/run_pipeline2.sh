#!/bin/bash
# 单 worker：每轮写 B 个新词（一次调用），再给 K 个旧百科加术语标记。
# nohup bash run_pipeline2.sh 10 20 > pipeline.log 2>&1 &   ；建 tools/STOP 可停
T=$(cd "$(dirname "$0")" && pwd); G=$(dirname "$T"); B=${1:-10}; K=${2:-20}
exec 3< $T/termmark/all_old.txt
mapfile -t Q < $T/enc_queue.txt
for ((i=0;i<${#Q[@]};i+=B)); do
  [ -f $T/STOP ] && break
  bash $T/run_enc2b.sh "${Q[@]:i:B}"
  for j in $(seq 1 $K); do
    [ -f $T/STOP ] && break
    read -r old <&3 || break
    grep -q -P "^\Q$old\E\t(PASS|FAIL)" $T/termmark/status.tsv 2>/dev/null && continue
    echo "$old" > $T/termmark/one.txt; bash $T/run_termmark.sh $T/termmark/one.txt
  done
done
echo PIPELINE-END $(date)
