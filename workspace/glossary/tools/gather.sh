#!/bin/bash
cd /home/ubuntu/workspace/my-workspace/workspace/glossary/tools/enc_work
for w in "$@"; do
  mkdir -p "$w"
  [ -s "$w/dist.json" ] || { wikipali dist --lemma "$w" --json --limit 30 > "$w/dist.json" 2>"$w/dist.err"; sleep 2; }
  [ -s "$w/bold.json" ] || { wikipali search --lemma "$w" --bold --json --limit 100 > "$w/bold.json" 2>"$w/bold.err"; sleep 2; }
  [ -s "$w/search.json" ] || { wikipali search --lemma "$w" --json --limit 80 > "$w/search.json" 2>"$w/search.err"; sleep 2; }
done
