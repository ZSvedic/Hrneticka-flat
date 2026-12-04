

## 2026-12-04: render set v28 (full, Zel asked)
- What: `render_version.sh v27 v28 64 --full`, 63 renders, 13:36–14:06 (30 min). First a 16-sample test of three views (tag `vtest`, files deleted) to check the new fronts render. Why: the model now has visible finished fronts (group FINISHED FRONTS: Shelly fronts and frames, VIMAR plates, USB-C plates, 8 presence sensors, the display, 24 V covers) instead of the bare black carriers; the set also catches up on everything v27 skipped (living-floor-lamp-1 and living-table-lamp-1 removed, Wyatt bars upright, mirror edges).
- Flux: ambient 18,662 lm (v26: 19,762; the two removed lamps), ceiling 20,058 lm.
- Next: Zel looks at v28; the v26 and v27 files in `08-renders` go after his OK.

## 2026-12-04: simpler render chain (Zel: KISS)
- What: no version tags in file names any more. Raw renders on the Mac have fixed names (`render/blender/out/<group>/<view>.npy`, `lumens.json`, `state.json`, `run.log`, `s15.blend`; inputs `render/blender/in/last-rendered.sh3d`, `Home.xml`, `obj/`). `render_version.sh [samples] [--full|--keep-day]` takes no tags: the new set's number = `08-renders/render-state.json` version + 1. `rerender.py` compares the model with `last-rendered.sh3d` and **deletes** the stale raw renders (no more hard links between tags); `s15_blender.py` renders the missing ones (it now also replaces the `_lux.npy` file instead of writing into it, so an old hard-linked copy is never overwritten). `VIEWS=…` still works (only those views are deleted and rendered). `mix.py` takes no arguments, writes fixed names (`luxmaps.png`, `lux-table.md`, `mixer-data.js`), no longer makes the comparison sheets, never rewrites the mixer page, and keeps per-view stamps (`v28 (2026-12-04 14:05)` = set and time of the view's newest raw file) in `08-renders/render-state.json`. `"sheets"` removed from `groups.json` (only the sheets used it).
- Migration: the v28 raw renders were hard-linked to the fixed names (66 files), `lumens-v28.json` → `lumens.json`, `state-v28.json` → `state.json` (+ `"version": 28`), `Hrneticka-v28.sh3d` → `last-rendered.sh3d`. The old tagged raw files (`*-v25…v28*`, `vtest`, `obj25…obj28`, `s15-v*.blend`) are left in `render/`; they are no longer used and can be deleted by Zel to free space. Dry run of `rerender.py` against the current model: 0 stale views.
- Why: Zel, 2026-12-04: KISS; fixed names (git keeps history), no comparison sheets; the version shows as a stamp per view instead.
- Next: the next render is `07-blender/render_version.sh` (becomes v29), then `mix.py`.

## 2026-12-04: lamp data as bought (Zel: keep the renders for now)
- `make_lights.py`: hall and corridor spots render as `gu10` (SOLHETTA/LEDARE, 345 lm, 2700 K) instead of the assumed `spot` (400 lm, 3000 K); the shielded reading-light rule and its offset removed (guest-wall-light-1, kid-wall-light-1 are NYMÅNE up/down → `gu10`). `groups.json`: `spot` and `shield` removed; `bar` 45 → 39.5 lm per 5 cm (790 lm/m, the strip bought). No render: the next render (v29) picks this up for the hall, corridor, kitchen, Kid room and Guest room views.

## 2026-12-04: simpler repo, stage 1: moves and renames only (Zel)
- What: the seven scripts moved to `scripts/`; `groups.json` and `cams.txt` stay on top. Next render: `07-blender/scripts/render_version.sh`. No render run.
- Why: Zel wants the repo simpler and easy to follow by links. The name now says the kind of file: `scripts/` = the agent's tools, `.gen.` = generated, the rest hand-written (`AGENTS.md`, "Goals of this repo"). No content changed; every script gives the same output as before.
- Next: nothing.

## 2026-12-04: the render rules come from `lights.md` (simpler repo, stage 3)
- What: `scripts/make_lights.py` no longer has the table `RULES`. It reads the column "Render" of `05-works/lights.md` ("light group, lamp type", for example `wall gu10`; `–` = not rendered). The bathroom ceiling lights say `ceiling bath` there, so the IP44 rule is gone.
- Why: one home per fact. A new light gets its render group in the same row as its product.
- Test: `lights.json` from the current model is byte for byte the same as before (534 sources). No render was started.
- Next: nothing. A new lamp type still needs its data in `groups.json`.
