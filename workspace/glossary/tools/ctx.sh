#!/bin/bash
# usage: ctx.sh word [grep-pattern-for-zh-authorities]
G=/home/ubuntu/workspace/my-workspace/workspace/glossary
for w in "$@"; do
echo "=== $w"
python3 /home/ubuntu/workspace/my-workspace/workspace/glossary/tools/mrow.py "$w"
grep -iE "^\| [0-9]+ \| $w \|" $G/vinaya-terms.md | cut -c1-300 | sed 's/^/V: /'
grep -iE "^\| [0-9]+ \| $w \|" $G/proper-names.md | cut -c1-300 | sed 's/^/P: /'
[ -f "$G/encyclopedia/$w.md" ] && echo "ENC yes $(wc -l < $G/encyclopedia/$w.md)" || echo "ENC no"
done
