# 08-renders: render results

Output only. Everything here is written by `07-blender/mix.py`; don't edit it by hand. The current render set is **v28** (2026-12-04, full render of the whole model, with the finished fronts and the presence sensors). Older sets are deleted once Zel has looked at the new one (git history keeps them). The model `04-model/Hrneticka.sh3d` may be newer than the set; a new set is made only when Zel asks. Raw renders (`.npy`) live in the git-ignored `render/blender/out/`.

| File | What |
|---|---|
| `compare-vNN_<view>.jpg` | One sheet per view: the scenes side by side |
| `luxmaps-vNN.png` | Lux maps of the whole flat per scene |
| `lux_table-vNN.md` | Median lux per room and scene |
| `mixer-data-vNN.js` | Pictures and settings for the light mixer (`09-mixer`) |
| `journal.md` | Work log of this module |

`vNN` is the render set's tag. When a new set is done and Zel has seen it, the previous set's files are listed for him and deleted after his OK.
