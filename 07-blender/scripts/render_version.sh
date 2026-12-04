#!/bin/zsh
# One command per render set: export, lights, inputs, stale renders deleted, Blender in the background.
# Fixed names, no version tags (Zel, 2026-12-04): raw renders are render/blender/out/<group>/<view>.npy; the new set's number is
# the last one in 08-renders/render-state.gen.json + 1. render/blender/in/last-rendered.sh3d is the model the last set rendered;
# rerender.py compares the model with it and deletes the stale raw renders, s15_blender.py renders the missing ones.
# Renders run ONLY when Zel asks for them (reorg 2026-11-29); a model change alone never renders.
# Usage (from the repo root): 07-blender/scripts/render_version.sh [samples=64] [--full|--keep-day]
#   --full: re-render everything; --keep-day: the change is lights only, so the day renders stay
#   VIEWS=17-master-bedroom-bed-wall,30-guest-bathroom-vanity (env): re-render only these views; every other render stays, stale or not
#   (the next set then needs --full, because rerender.py can't see what was skipped)
#   FG=1 (env): wait for Blender instead of running it in the background
# Then, when render/blender/out/run.log ends with "S15 done":
#   <venv>/bin/python 07-blender/scripts/mix.py
set -e
SMP=64; FULL=
for a in $@; do [[ $a == <-> ]] && SMP=$a || FULL=$a; done   # any order: a number = samples, else --full / --keep-day
R=$(cd "$(dirname $0)/../.." && pwd); M=$R/04-model/scripts; B=$R/07-blender; IN=$R/render/blender/in; OUT=$R/render/blender/out
N=$(python3 -c "import json; print(json.load(open('$R/08-renders/render-state.gen.json'))['version'] + 1)")
echo "render set v$N"
J=(/opt/homebrew/opt/openjdk/bin/java --add-exports java.desktop/com.apple.eio=ALL-UNNAMED -Duser.home=$IN/.jhome -Djava.io.tmpdir=$IN/.jhome -Djava.awt.headless=true -Dj3d.rend=noop -cp "$(ls $M/jars/*.jar | tr '\n' ':')")
mkdir -p $IN/.jhome $IN/obj $OUT
cp $R/04-model/Hrneticka.sh3d $IN/rendering.sh3d
cd $M && $J ExportObj.java $IN/rendering.sh3d $IN/obj/s15.obj
unzip -p $IN/rendering.sh3d Home.xml > $IN/Home.xml
python3 $B/scripts/make_lights.py $IN/Home.xml $IN/lights.json | tail -1
cp $B/groups.json $B/scripts/s15_blender.py $B/cams.txt $IN/
VIEWS=$VIEWS python3 $B/scripts/rerender.py $IN/last-rendered.sh3d $IN/rendering.sh3d $N $OUT $FULL
mv $IN/rendering.sh3d $IN/last-rendered.sh3d
cd $IN
if [[ -n $FG ]]; then
  caffeinate -i /Applications/Blender.app/Contents/MacOS/Blender -b -P s15_blender.py -- . obj ../out 1440 1080 $SMP ${VIEWS:--} > $OUT/run.log 2>&1
  echo "Blender done; log: render/blender/out/run.log"
else
  nohup caffeinate -i /Applications/Blender.app/Contents/MacOS/Blender -b -P s15_blender.py -- . obj ../out 1440 1080 $SMP ${VIEWS:--} > $OUT/run.log 2>&1 &
  echo "Blender started; log: render/blender/out/run.log"
fi
