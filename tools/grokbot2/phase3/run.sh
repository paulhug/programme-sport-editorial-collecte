#!/bin/bash
# usage: run.sh LOT "commit msg"
set -e
L=$1; R=/workspace/programme-sport-editorial-collecte; W=/workspace/wq/p2; cd $W
NOW=$(date -Iseconds)
python3 webbuild.py l$L.py $L grokbot2-2026-10-12-lot$L $NOW in$L.json
echo "--- dedup own"; python3 $R/tools/grokbot2/dedup.py in$L.json | tail -20
echo "--- dedup GC"; python3 /tmp/dedupgc.py in$L.json | tail -20
