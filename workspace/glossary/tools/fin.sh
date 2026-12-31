#!/bin/bash
export LC_ALL=C
# usage: fin.sh NNN  (converts tmp_pn/NNN.psv -> out/pn/NNN.tsv, checks, logs progress)
cd /home/ubuntu/workspace/my-workspace/workspace/glossary/tools
n=$1
sed 's/ *| */|/g; s/|/\t/g' tmp_pn/$n.psv | sed 's/[[:space:]]*$//' > out/pn/$n.tsv
# re-add trailing empty? none: col5 always nonempty
bad=$(awk -F'\t' 'NF!=5' out/pn/$n.tsv | head)
[ -n "$bad" ] && { echo "BAD NF:"; echo "$bad"; exit 1; }
awk -F'\t' '!($2 ~ /^[0-4]$/)' out/pn/$n.tsv | head
cut -d'|' -f1 in/pn/$n.txt | sed 's/ *$//' | sort -u > /home/ubuntu/workspace/my-workspace/workspace/glossary/tools/tmp_pn/in.k
cut -f1 out/pn/$n.tsv | sort -u > tmp_pn/out.k
echo "missing:"; comm -23 tmp_pn/in.k tmp_pn/out.k
echo "extra:"; comm -13 tmp_pn/in.k tmp_pn/out.k
# class consistency
awk -F'\t' '{if(($1 in c) && c[$1]!=$2) print "INCONSIST",$1; c[$1]=$2}' out/pn/$n.tsv
echo "rows: $(wc -l < out/pn/$n.tsv)"
awk -F'\t' '{n[$1]++; c[$1]=$2; if($3=="非术语") nt[$1]++} END{for(k in n){t=n[k]-nt[k]; if(c[k]==1&&n[k]>1)print "W1",k; if(c[k]==2&&(nt[k]>0||n[k]<2))print "W2",k; if(c[k]==3&&(nt[k]!=1||t!=1))print "W3",k; if(c[k]==4&&(nt[k]!=1||t<2))print "W4",k; if(c[k]==0&&n[k]>1)print "W0",k}}' out/pn/$1.tsv
