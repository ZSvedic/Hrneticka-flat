# 07-blender: journal

Why things are the way they are in this folder. The full journal up to 2026-12-04 (every step, every version): [old journal](https://github.com/ZSvedic/Hrneticka-flat/blob/44eab2904cb3888c03ccbbf9d32c9d03516c112d/07-blender/journal.md).

## Decisions in force, and why
- **Light group and lamp type come from [`05-works/lights.md`](../05-works/lights.md)**, column "Render" (2026-12-04); `scripts/make_lights.py` has no rules table any more. Why: one home per fact; a new light gets its render group in the same row as its product. A new lamp type still needs its data in `groups.json`.
- **Fixed file names, no set number in any name** (Zel, 2026-12-04: keep it simple). The set number is only a stamp per view. `scripts/rerender.py` deletes the stale raw renders; before, files were linked between numbered sets.
- **Lamp data as bought** (Zel, 2026-12-04): the Hall and Corridor spots are `gu10` (345 lm, 2700 K), not an assumed spot (400 lm, 3000 K); the kitchen bar is 790 lm per metre. Set 28 was rendered before this: the next set shows it in the Hall, Corridor, kitchen, Kid room and Guest room views.
- **Blender for light** (Zel, 2026-11-18). Why: Sweet Home 3D's two renderers have no light units and draw round glows; Blender gives lux. The model stays the only source.
- **One render per light group and view, then sums** (2026-11-19). Why: light adds up, so any mix or dim level needs no new render.
- **Three light groups, not 14** (Zel, 2026-11-26). Why: half the renders per set.
- **One fixed day exposure** (2026-11-28). Why: computed per set, day pictures differed between sets. Tested factors: 1.5 burnt out, 0.7 natural, 0.4 grey.

## Looked at and not chosen
- **Comparison sheets** between two sets: dropped (Zel, 2026-12-04).

## Facts checked once
- **Switch-over to `lights.md`:** `lights.json` was byte for byte the same before and after (534 sources).
- **Test first:** before a full set with new kinds of objects, render three views at 16 samples, look, then delete them.
- **Trap:** raw files from before 2026-12-04 are linked copies of each other. So `scripts/s15_blender.py` replaces the `_lux.npy` file; writing into it would also change the old copy.
- **Units** (a test scene, 2026-11-18): a known lamp at 1 m gives 542 lux in Blender, 544 by formula.
- **GU10 shape:** core 456 cd over a 47° soft cone plus spill 144 cd over 120° = 345 lm, 600 cd, half strength 18° off axis. A plain 36° cone at 600 cd holds only 184 lm.
- **Sun** on 15 May, 13:00: bearing 184°, 63° above the horizon. Blender sky: `sun_rotation` 0 = +Y, 90° = +X (tested with a shadow).
- **Sky strength** is set in each run: a top render of the open Terrace floor must read 15,000 lux (first run: 6,183 lux at strength 1, so 2.43).
- **Window glass** must let shadow rays through, or no sun gets into the rooms.
- **Lampshades:** a shade drawn as a closed box swallows the light. Leave it open, or put the source outside the body (2026-11-26).
- **Cycles "persistent data"** saves little: about 26 s against 28 s per render (2026-11-26).
- **Room edge 8 cm in `scripts/rerender.py`:** at 20 cm a wall light also counted for the room behind its wall (2026-11-28).

## Log
New entries go here, newest at the bottom: date, what, why, what's next.

### 2026-12-04: the repo was simplified
- The seven scripts moved to `scripts/`; `groups.json` and `cams.txt` stay on top.
- `scripts/make_lights.py` reads the column "Render" of `05-works/lights.md`.

### 2026-12-04: check after the simplification
- The label of the ambient group in `groups.json` said the Technical room light has its own switch: corrected. `scripts/mix.py` rewrote the mixer data (text only, no render).
- **The renders are older than the lamp data:** 11 light sources of today's model differ from the last set (the NYMÅNE reading lights, lamp data as bought). A new set only when Zel asks.
- `scripts/calib.py` (the unit check) removed: it was not part of the chain (Zel, 2026-12-04). Its result stays under "Facts checked once".

### 2026-12-07: render set v29, full (Zel asked)
- Why: the model changed with Zel's site notes (one wide Master bathroom mirror, bathroom sensors above the mirrors, sensors 30 cm higher, kid-wall-light-1 higher, living-ceiling-light-1 gone: it was a junction box). The renders were also older than the lamp data.
- 63 renders, 64 samples, no errors. The dining pendant is still drawn as the PILSKOTT: the dimmable one is not chosen.
