#!/bin/bash
cd /home/ubuntu/workspace/my-workspace/workspace/glossary/tools/enc_work
for w in "$@"; do
  [ -s "$w/get.json" ] || { wikipali get $(python3 ../coords.py "$w") --json > "$w/get.json" 2>"$w/get.err"; sleep 2; }
done
