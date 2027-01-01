#!/bin/bash
# 单 worker：每次只写 1 个新词（run_enc2.sh，一词一次调用），再给 K 个旧百科加术语标记。
# nohup bash run_pipeline3.sh 5 > pipeline.log 2>&1 &   ；建 tools/STOP 可停
T=$(cd "$(dirname "$0")" && pwd); K=${1:-5}
exec 3< $T/termmark/all_old.txt
while read -r w; do
  [ -f $T/STOP ] && break
  bash $T/run_enc2.sh "$w"
  for j in $(seq 1 $K); do
    [ -f $T/STOP ] && break
    read -r old <&3 || break
    grep -q -P "^\Q$old\E\t(PASS|FAIL)" $T/termmark/status.tsv 2>/dev/null && continue
    echo "$old" > $T/termmark/one.txt; bash $T/run_termmark.sh $T/termmark/one.txt
  done
done < $T/enc_queue.txt
echo PIPELINE-END $(date)
