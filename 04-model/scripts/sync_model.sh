#!/bin/sh
# Keeps 04-model/Home.gen.xml (the model's Home.xml, readable and diffable) equal to 04-model/Hrneticka.sh3d (the master).
# Runs on every commit as the git pre-commit hook; install once per clone:
#   ln -sf ../../04-model/scripts/sync_model.sh .git/hooks/pre-commit
# By hand: 04-model/scripts/sync_model.sh
set -e
ROOT=$(git rev-parse --show-toplevel); cd "$ROOT/04-model"
unzip -p Hrneticka.sh3d Home.xml > Home.gen.xml.tmp
STAGED=$(git diff --cached --name-only)
if echo "$STAGED" | grep -q '^04-model/Home.gen.xml$' && ! echo "$STAGED" | grep -q '^04-model/Hrneticka.sh3d$' \
   && ! git show :04-model/Home.gen.xml | cmp -s - Home.gen.xml.tmp; then
  rm -f Home.gen.xml.tmp
  echo "Commit refused: 04-model/Home.gen.xml is a generated copy. Change 04-model/Hrneticka.sh3d instead (Sweet Home 3D, or scripts/make_sh3d.py)." >&2
  exit 1
fi
mv Home.gen.xml.tmp Home.gen.xml
git add Home.gen.xml
