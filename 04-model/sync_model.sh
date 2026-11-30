#!/bin/sh
# Keeps 04-model/Hrneticka/ (the model unzipped, read-only) equal to 04-model/Hrneticka.sh3d (the master).
# Runs on every commit as the git pre-commit hook; install once per clone:  ln -sf ../../04-model/sync_model.sh .git/hooks/pre-commit
# By hand: 04-model/sync_model.sh
set -e
ROOT=$(git rev-parse --show-toplevel); cd "$ROOT/04-model"
STAGED=$(git diff --cached --name-only)
if echo "$STAGED" | grep -q '^04-model/Hrneticka/' && ! echo "$STAGED" | grep -q '^04-model/Hrneticka.sh3d$'; then
  echo "Commit refused: 04-model/Hrneticka/ is a generated copy. Change 04-model/Hrneticka.sh3d instead (Sweet Home 3D, or make_sh3d.py)." >&2
  exit 1
fi
rm -rf Hrneticka.tmp && mkdir Hrneticka.tmp
unzip -q Hrneticka.sh3d -d Hrneticka.tmp -x Home ContentDigests || [ $? -eq 11 ]   # Home.xml holds everything; the binary Home is a duplicate (11 = nothing to exclude)
rm -rf Hrneticka && mv Hrneticka.tmp Hrneticka
git add -A Hrneticka
