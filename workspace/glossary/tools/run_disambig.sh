#!/bin/bash
# 消歧义页：bash run_disambig.sh 词表 [每批词数=5] [输出目录=../encyclopedia]；touch disambig/STOP 停止
T=$(cd "$(dirname "$0")" && pwd); W=$T/disambig; N=${2:-5}; OUT=${3:-$T/../encyclopedia}
mapfile -t WORDS < "$1"
for ((i=0;i<${#WORDS[@]};i+=N)); do
  [ -e $W/STOP ] && break
  B=("${WORDS[@]:i:N}"); id=$(printf '%04d' $((i/N)))
  python3 $T/disambig_prep.py in "${B[@]}" > $W/in/$id.md
  P=$(sed -e "s#{IN}#$W/in/$id.md#g" -e "s#{OUTDIR}#$OUT#g" $T/DISAMBIG_PROMPT.md)
  (cd $T && timeout 1800 claude -p "$P" --model claude-opus-5-5 --permission-mode bypassPermissions > $W/log/$id.out 2>&1); rc=$?
  files=(); for w in "${B[@]}"; do [ -f "$OUT/$w@消歧义.md" ] && files+=("$OUT/$w@消歧义.md"); done
  chk=$(python3 $T/check_marks.py "${files[@]}" 2>&1 | tail -1)
  echo -e "$id\trc=$rc\t${#files[@]}/${#B[@]}\t${B[*]}\tmarks:$chk\t$(date '+%F %T')" >> $W/status.tsv
done
python3 $T/hatnote.py >/dev/null 2>&1
