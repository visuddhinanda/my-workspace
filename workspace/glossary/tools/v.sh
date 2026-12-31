#!/bin/bash
# usage: v.sh NNN start end
cd /home/ubuntu/workspace/my-workspace/workspace/glossary/tools
awk -F' \\| ' -v s=$2 -v e=$3 'NR>=s&&NR<=e{print NR": "$1" | "substr($2,1,65)" | "$3}' in/pn/$1.txt
