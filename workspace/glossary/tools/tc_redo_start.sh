#!/bin/bash
# 主校对跑完后启动同名异指重做（2 个 worker）和它的落表循环
T=$(cd "$(dirname "$0")" && pwd); cd $T
while pgrep -f 'bash run_tc.sh' >/dev/null; do sleep 60; done
export TC_DIR=tc_redo
setsid nohup bash run_tc2.sh r1 > tc_redo/r1.log 2>&1 < /dev/null &
sleep 30
setsid nohup bash run_tc2.sh r2 > tc_redo/r2.log 2>&1 < /dev/null &
sleep 60
while pgrep -f 'bash run_tc2.sh' >/dev/null; do python3 tc_apply.py >> tc_redo/apply.log 2>&1; sleep 600; done
python3 tc_apply.py >> tc_redo/apply.log 2>&1
