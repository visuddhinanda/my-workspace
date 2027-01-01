#!/bin/bash
# 单 worker 总流程：新词百科（enc_queue.txt 依序）与旧百科术语标记交替进行。
# 用法：nohup bash run_pipeline.sh K > pipeline.log 2>&1 &   （每写 1 个新词，接着做 K 个旧词条标记）
T=$(cd "$(dirname "$0")" && pwd); G=$(dirname "$T"); K=${1:-3}
mkdir -p $T/termmark
ls $G/encyclopedia | sed 's/\.md$//' | sort > $T/termmark/all_old.txt.tmp
[ -f $T/termmark/all_old.txt ] || mv $T/termmark/all_old.txt.tmp $T/termmark/all_old.txt
exec 3< $T/termmark/all_old.txt
while read -r w; do
  [ -f $T/STOP ] && break
  bash $T/run_enc2.sh "$w"
  for i in $(seq 1 $K); do
    read -r old <&3 || break
    echo "$old" > $T/termmark/one.txt; bash $T/run_termmark.sh $T/termmark/one.txt
  done
done < $T/enc_queue.txt
echo PIPELINE-END $(date)
