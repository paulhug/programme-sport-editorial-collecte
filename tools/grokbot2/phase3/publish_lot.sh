#!/bin/bash
# Publie un lot déjà finalisé (inNNNN.json) sur grokbot/editorial-citations-2027.
# Fast-forward uniquement. Aucune autre branche.
set -euo pipefail
LOT="$1"
MSG="$2"
cd /workspace
BRANCH=grokbot/editorial-citations-2027
git fetch origin "$BRANCH"
if ! git merge-base --is-ancestor HEAD "origin/$BRANCH" && ! git merge-base --is-ancestor "origin/$BRANCH" HEAD; then
  echo "historiques divergents, rebase"
  git rebase "origin/$BRANCH"
elif ! git merge-base --is-ancestor "origin/$BRANCH" HEAD; then
  git merge --ff-only "origin/$BRANCH"
fi
PARENT=$(git rev-parse HEAD)
python3 tools/collect.py ingest "tools/grokbot2/phase3/in${LOT}.json"
python3 tools/collect.py verify
python3 -m unittest discover -s tests
python3 tools/grokbot2/phase3/registry.py .
python3 tools/grokbot2/phase3/pipe.py reprise "$LOT" --parent "$PARENT"
git add data/candidates.jsonl data/rejected.jsonl sources/manifest.json cache batches "reports/grokbot2" tools/grokbot2 GROKBOT2-HANDOFF.md
python3 tools/grokbot2/phase3/pipe.py guard
git diff --cached --stat | tail -30
git commit -m "$MSG"
git fetch origin "$BRANCH"
if ! git merge-base --is-ancestor "origin/$BRANCH" HEAD; then
  echo "origin a bougé après le commit, rebase"
  git rebase "origin/$BRANCH"
fi
git push origin "$BRANCH"
git fetch origin "$BRANCH"
LOCAL=$(git rev-parse HEAD)
REMOTE=$(git rev-parse "origin/$BRANCH")
if [ "$LOCAL" != "$REMOTE" ]; then
  echo "SHA divergent local=$LOCAL remote=$REMOTE" >&2
  exit 1
fi
python3 tools/grokbot2/phase3/pipe.py reprise "$LOT" --parent "$PARENT" --sha "$LOCAL"
git add GROKBOT2-HANDOFF.md reports/grokbot2/queue-state.json
python3 tools/grokbot2/phase3/pipe.py guard
git commit -m "Grok Bot 2: SHA publié du lot ${LOT} (${LOCAL})"
git fetch origin "$BRANCH"
if ! git merge-base --is-ancestor "origin/$BRANCH" HEAD; then
  git rebase "origin/$BRANCH"
fi
git push origin "$BRANCH"
git fetch origin "$BRANCH"
test "$(git rev-parse HEAD)" = "$(git rev-parse origin/$BRANCH)"
echo "PUBLIE $(git rev-parse HEAD)"
