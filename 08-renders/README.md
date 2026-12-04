# 08-renders: render results

Output only. Everything here is written by `07-blender/scripts/mix.py`; don't edit it by hand. The last render set is **v28** (2026-12-04, full render of the whole model, with the finished fronts and the presence sensors). File names are fixed (Zel, 2026-12-04): a new set overwrites them and git keeps the history. The model `04-model/Hrneticka.sh3d` may be newer than the set; a new set is made only when Zel asks. Raw renders (`.npy`) live in the git-ignored `render/blender/out/`.

| File | What |
|---|---|
| `luxmaps.gen.png` | Lux maps of the whole flat per scene; the stamp at the bottom says when the top view was rendered |
| `lux-table.gen.md` | Median lux per room and scene; first line: the top view's stamp |
| `mixer-data.gen.js` | Pictures, settings and per-view stamps for the light mixer (`09-mixer`) |
| `render-state.gen.json` | The last set's number and, per view, the set and time it was last rendered (`{"v": 28, "t": "2026-12-04 14:05"}`); `render_version.sh` reads the number, `mix.py` updates it |
| [`journal.md`](journal.md) | Why things are as they are: decisions, options not chosen, facts checked once |

**Stamps:** with incremental renders, only the stale views are re-rendered, so views can come from different sets. Each view shows its own stamp, e.g. `v28 (2026-12-04 14:05)`: in the mixer (bottom-right corner of the picture), on the lux maps and in the lux table.
