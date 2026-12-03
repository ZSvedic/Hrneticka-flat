#!/bin/zsh
# One command per render set: export, lights, inputs, incremental links, Blender in the background.
# The model is 04-model/Hrneticka.sh3d (no version); each render set keeps a copy of the model it rendered in
# render/blender/in/Hrneticka-<tag>.sh3d, so the next set can see what changed (rerender.py).
# Renders run ONLY when Zel asks for them (reorg 2026-11-29); a model change alone never renders.
# Usage (from the repo root): 07-blender/render_version.sh <prev tag> <new tag> [samples=128] [--full|--keep-day]
#   --keep-day: the change is lights only, so the day renders of vPREV are linked (no day re-render)
#   VIEWS=17-master-bedroom-bed-wall,30-guest-bathroom-vanity (env): render only these views; every other render is linked from vPREV, stale or not
#   (the next set then needs --full, because rerender.py can't see what was skipped)
#   e.g. 07-blender/render_version.sh v25 v26 64
# Then, when render/blender/out/run-<new tag>.log ends with "S15 done":
#   <venv>/bin/python 07-blender/mix.py render/blender/out 08-renders "Hrnetička lighting – <new tag>" <new tag>
#   python3 09-mixer/make_site.py <new tag>
set -e
P=$1; N=$2; SMP=${3:-128}; FULL=$4
R=$(cd "$(dirname $0)/.." && pwd); M=$R/04-model; B=$R/07-blender; IN=$R/render/blender/in; OUT=$R/render/blender/out
J=(/opt/homebrew/opt/openjdk/bin/java --add-exports java.desktop/com.apple.eio=ALL-UNNAMED -Duser.home=$IN/.jhome -Djava.io.tmpdir=$IN/.jhome -Djava.awt.headless=true -Dj3d.rend=noop -cp "$(ls $M/jars/*.jar | tr '\n' ':')")
mkdir -p $IN/.jhome $IN/obj${N#v} $OUT
cp $M/Hrneticka.sh3d $IN/Hrneticka-$N.sh3d
cd $M && $J ExportObj.java $IN/Hrneticka-$N.sh3d $IN/obj${N#v}/s15.obj
unzip -p $IN/Hrneticka-$N.sh3d Home.xml > $IN/Home-$N.xml
python3 $B/make_lights.py $IN/Home-$N.xml $IN/lights.json | tail -1
cp $B/groups.json $B/s15_blender.py $B/cams.txt $IN/
python3 $B/rerender.py $IN/Hrneticka-$P.sh3d $IN/Hrneticka-$N.sh3d $P $N $OUT $FULL
if [[ -n $VIEWS ]]; then                                # only the named views: link all the others from the previous set
  for g in ambient ceiling day; do for f in $OUT/$g/*-$P.npy $OUT/$g/*-${P}_lux.npy(N); do
    d=${f/-$P/-$N}; v=${${f:t}%-$P*}; [[ ,$VIEWS, == *,$v,* ]] && rm -f $d || { [[ -e $d ]] || ln $f $d }
  done; done
fi
cd $IN
if [[ -n $FG ]]; then                                   # FG=1: wait for Blender (for chained runs)
  S15_TAG=$N caffeinate -i /Applications/Blender.app/Contents/MacOS/Blender -b -P s15_blender.py -- . obj${N#v} ../out 1440 1080 $SMP ${VIEWS:--} > $OUT/run-$N.log 2>&1
  echo "Blender done; log: render/blender/out/run-$N.log"
else
  S15_TAG=$N nohup caffeinate -i /Applications/Blender.app/Contents/MacOS/Blender -b -P s15_blender.py -- . obj${N#v} ../out 1440 1080 $SMP ${VIEWS:--} > $OUT/run-$N.log 2>&1 &
  echo "Blender started; log: render/blender/out/run-$N.log"
fi
