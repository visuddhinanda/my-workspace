#!/bin/bash
W=/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/enc_work
run(){ "$@"; sleep 2; }
for w in satisambojjhaṅga bhikkhunisaṅgha lokadhātu manodhātu abhijjhādomanassa kusalattika maggaṅga jambudīpa naārammaṇapaccaya dandhābhiññā; do
  d=$W/$w; mkdir -p $d
  run wikipali forms $w > $d/forms.txt 2>&1
  run wikipali dist --lemma $w --json --limit 30 > $d/dist.json 2>&1
  run wikipali search --lemma $w --bold --json --limit 100 > $d/bold.json 2>&1
  run wikipali search --lemma $w --json --limit 80 > $d/full.json 2>&1
done
for v in bhikkhunīsaṅgha jambudipa naārammaṇa dandhābhiñña sambojjhaṅga; do
  run wikipali forms $v > $W/variant_$v.txt 2>&1
done
echo DONE
