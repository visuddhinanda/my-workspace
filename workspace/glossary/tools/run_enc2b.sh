#!/bin/bash
# 一次写多个词的百科：bash run_enc2b.sh 词1 词2 …（跳过已有状态的词）
T=$(cd "$(dirname "$0")" && pwd); G=$(dirname "$T"); W=$T/enc2; mkdir -p $W/log
todo=(); for w in "$@"; do grep -q -P "^\Q$w\E\t" $W/status.tsv 2>/dev/null || todo+=("$w"); done
[ ${#todo[@]} -eq 0 ] && exit 0
export T G
P=$(python3 - "${todo[@]}" <<'PY'
import sys,os,re
T=os.environ['T'];G=os.environ['G']
rows={w:[] for w in sys.argv[1:]}
for l in open(G+'/master-terms.md',encoding='utf-8'):
    m=re.match(r'^\| \d+ \| (.+?) \|',l)
    if m and m.group(1) in rows: rows[m.group(1)].append(l.rstrip('\n'))
lst='\n\n'.join(f'### {i}. {w}\n```\n'+'\n'.join(rows[w])+'\n```' for i,w in enumerate(sys.argv[1:],1))
t=open(T+'/ENC2B_PROMPT.md',encoding='utf-8').read()
print(t.replace('{N}',str(len(rows))).replace('{WORDLIST}',lst))
PY
)
tag=$(date +%m%d%H%M); start=$(date +%s)
(cd $T && timeout 14400 claude -p "$P" --model claude-opus-5-5 --permission-mode bypassPermissions > "$W/log/batch_$tag.out" 2>&1); rc=$?
dur=$(( $(date +%s) - start ))
for w in "${todo[@]}"; do
  nf=$(ls $G/encyclopedia | grep -c -P "^\Q$w\E(@.*)?\.md$"); nv=$(grep -c -P "^\Q$w\E\t" $T/enc_verdicts.tsv 2>/dev/null)
  echo "$w	rc=$rc	batch_$tag(${dur}s/${#todo[@]})	files=$nf	verdicts=$nv	$(date '+%F %T')" >> $W/status.tsv
done
