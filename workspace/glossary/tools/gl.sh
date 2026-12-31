#!/bin/bash
cd /home/ubuntu/workspace/my-workspace/workspace/glossary
for w in "$@"; do grep -HE "^\| [0-9]+ \| $w \|" vinaya-terms.md common-terms.md abhi-terms.md buddhist-terms.md proper-names.md | awk -F'|' '{printf "%s |%s|%s|%s|%s|%s\n",$1,$3,$4,$5,$6,$7}' | cut -c1-160; done
