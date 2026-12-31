#!/bin/bash
W=/home/ubuntu/workspace/my-workspace/workspace/glossary/tools/enc_work
for w in uttarimanussadhamma parinibbāna domanassindriya chaḷabhiñña satindriya anantarūpanissaya sakkāyadiṭṭhi aññindriya catutthajjhāna saḷāyatana; do
  mkdir -p $W/$w; cd $W/$w
  wikipali forms $w --limit 2 > forms.txt 2>&1; sleep 2
  wikipali dist --lemma $w --json --limit 30 > dist.json 2>&1; sleep 2
  wikipali search --lemma $w --bold --json --limit 60 > bold.json 2>&1; sleep 2
  wikipali search --lemma $w --json --limit 60 > all.json 2>&1; sleep 2
done
wikipali books --json > $W/books.json 2>&1
echo DONE
