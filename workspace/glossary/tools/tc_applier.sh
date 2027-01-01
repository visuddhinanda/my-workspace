#!/bin/bash
# 每 10 分钟把新完成的校对批次落到总表；worker 都退出后再做最后一次并退出。
T=$(cd "$(dirname "$0")" && pwd)
while true; do
  python3 $T/tc_apply.py >> $T/tc/apply.log 2>&1
  pgrep -f 'run_tc.sh' >/dev/null || { python3 $T/tc_apply.py >> $T/tc/apply.log 2>&1; exit 0; }
  sleep 600
done
