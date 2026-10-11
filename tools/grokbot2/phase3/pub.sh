#!/bin/bash
set -e
L=$1; R=/workspace/programme-sport-editorial-collecte; W=/workspace/wq/p2; cd $R
git fetch -q origin; test "$(git rev-parse HEAD)" = "$(git rev-parse origin/grokbot/editorial-citations-2027)"
python3 tools/collect.py ingest $W/in$L.json | tail -5
echo "$(date -Iseconds) ${L}_ingest" >> $W/timing3.log
python3 tools/collect.py verify | tail -2 && python3 -m unittest discover -s tests 2>&1 | tail -2
python3 tools/grokbot2/phase3/registry.py .
cp $W/l$L.py $W/in$L.json $W/timing3.log tools/grokbot2/phase3/
git add -A && git commit -qm "$2" && git push -q origin grokbot/editorial-citations-2027 && git rev-parse HEAD
