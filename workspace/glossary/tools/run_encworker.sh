#!/bin/bash
# 额外的百科 worker：只写新词（一次一个），按 enc_queue.txt 顺序认领未写的词。建 tools/STOP 或 tools/STOP2 可停
T=$(cd "$(dirname "$0")" && pwd)
while read -r w; do
  [ -f $T/STOP ] || [ -f $T/STOP2 ] && break
  bash $T/run_enc2.sh "$w"
done < $T/enc_queue.txt
echo WORKER2-END $(date)
