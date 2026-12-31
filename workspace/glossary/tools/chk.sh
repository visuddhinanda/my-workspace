#!/bin/bash
# usage: chk.sh dict NNN
cd /home/ubuntu/workspace/my-workspace/workspace/glossary/tools
f=out/$1/$2.tsv
awk -F'\t' 'NF!=5{print "BADCOL:"NR": "$0}' $f
export LC_ALL=C
diff <(cut -f1 $f|sort -u) <(cut -d'|' -f1 in/$1/$2.txt|sed 's/ *$//'|sort -u) && echo "$1/$2 ok $(wc -l <$f)" && echo "$1/$2 done" >> progress.txt
