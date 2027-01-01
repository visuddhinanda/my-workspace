#!/bin/bash
# 只做旧百科术语标记（不写新词）。建 tools/STOP3 可停
T=$(cd "$(dirname "$0")" && pwd)
while read -r old; do
  [ -f $T/STOP3 ] && break
  grep -q -P "^\Q$old\E\t(PASS|FAIL)" $T/termmark/status.tsv 2>/dev/null && continue
  echo "$old" > $T/termmark/one2.txt; bash $T/run_termmark.sh $T/termmark/one2.txt
done < $T/termmark/all_old.txt
echo TERMONLY-END $(date)
