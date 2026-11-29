# 08-renders: render results

Output only. Everything here is written by `07-blender/mix.py`; don't edit it by hand. The current render set is **v25** (model v25, full render, 2026-11-29). Raw renders (`.npy`) live in the git-ignored `render/blender/out/`.

| File | What |
|---|---|
| `compare-vNN_<view>.jpg` | One sheet per view: the scenes side by side |
| `luxmaps-vNN.png` | Lux maps of the whole flat per scene |
| `lux_table-vNN.md` | Median lux per room and scene |
| `mixer-data-vNN.js` | Pictures and settings for the light mixer (`09-mixer`) |
| `journal.md` | Work log of this module |

When a new set is done and Zel has seen it, the previous set's files are listed for him and deleted after his OK.
