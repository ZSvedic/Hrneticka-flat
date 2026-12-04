# 07-blender: lighting pipeline

Blender (Cycles) is the tool for judging light. Zel found SH3D renders (old engine and YafaRay) and Nano Banana unusable for lighting decisions. The scene is rebuilt by script from the model `04-model/Hrneticka.sh3d` (one file, no version; git keeps the history); nothing in Blender is edited by hand.

**Renders run only when Zel asks for them** (reorg, 2026-11-29). A model, works, shopping or mixer change never starts Blender. Render sets are numbered (`v28` is the last one), but no file name carries the number (Zel, 2026-12-04): every output has one fixed name and git keeps the history. Instead, every view shows a stamp such as `v28 (2026-12-04 14:05)`: the set and the time when **that** view was last rendered (with incremental renders, views differ). The model may be newer than the latest set.

## Files
| File | What |
|---|---|
| `groups.json` | Lamp data per role; the **three light groups** (Zel, 2026-11-26): 1 ambient, 2 ceiling, 3 day; day settings (place, date, time, plan north, sun and sky lux); room boxes; views with their area and the rooms they see; presets of the lux maps; mirror points |
| `cams.txt` | **The one camera list**: `name x y z(eye) yaw pitch fov`; yaw 0 = looking south, 90 = west, 180 = north, 270 = east. Kid room views: `11-kid-room`, `28-kid-room-from-south-door` (were `…-sara…`) |
| `scripts/make_lights.py` | Home.xml → `lights.json`. A lamp is named `<code>: <part>` (e.g. `kid-wall-light-2: up`); the **code** decides the light group and the lamp type: the column "Render" of [`05-works/lights.md`](../05-works/lights.md), never typed in the script. The part: `up` shines up, `bar x\|y\|z` = a strip (4 sources 5 cm apart), `{lm= beam= k= r=}` overrides the lamp data, `-> x,y,z` aims the lamp. `OFFSET` moves a source that sits inside its fixture (shielded lights, Wyatt heads) out of the body |
| `scripts/s15_blender.py` | Builds the scene from the OBJ export and renders one linear picture per group and view (`render/blender/out/<group>/<view>.npy`, fixed names); day = sun + calibrated sky; skips files that exist, so it renders only the missing ones (argv[6] = comma-separated views to render only those) |
| `scripts/rerender.py` | Incremental renders: compares the model with `render/blender/in/last-rendered.sh3d`, finds the views (and groups) the change makes stale and **deletes** their raw renders; writes `render/blender/out/state.json` (set number, cameras, lamp data) |
| `scripts/render_version.sh` | One command: export, lights, inputs, `scripts/rerender.py`, Blender in the background. No tags: the new set's number = the last one in `08-renders/render-state.gen.json` + 1 |
| `scripts/mix.py`, `scripts/tm.py` | Sums group renders into `08-renders`: `luxmaps.gen.png`, `lux-table.gen.md`, `mixer-data.gen.js` (fixed names), and the per-view stamps in `render-state.gen.json` (3 s, no Blender) |
| `scripts/calib.py` | Unit check of the lux values against a scene with a known answer |
| [`journal.md`](journal.md) | Why things are as they are: decisions, options not chosen, facts checked once |

## A render (only on request)
1. `07-blender/scripts/render_version.sh [64] [--full|--keep-day]` from the repo root (64 samples is the default). `VIEWS=<view,view>` in front re-renders only those views and leaves every other raw render as it is, stale or not (the next set then needs `--full`). `FG=1` waits for Blender instead of running it in the background (`caffeinate -i`). Wait for `S15 done` in `render/blender/out/run.log` (task notification, no polling).
2. `<venv>/bin/python 07-blender/scripts/mix.py` (writes `08-renders/luxmaps.gen.png`, `lux-table.gen.md`, `mixer-data.gen.js`, `render-state.gen.json`).
3. Check the mixer (see `09-mixer/README.md`).

Raw files on the Mac (git-ignored, fixed names): `render/blender/in/last-rendered.sh3d` (the model the last set rendered), `Home.xml`, `obj/`, `lights.json`; `render/blender/out/<group>/<view>.npy` (+ `_lux.npy` for the top view), `lumens.json`, `state.json`, `run.log`, `s15.blend`. Older tagged files (`*-v25…v28*`, `vtest`) are left from before 2026-12-04; they are not used.

Groups: 1 ambient = all wall lights, picture lights, TV shelf lights, kitchen strip (living-led-strip-2), dining pendant (living-pendant-1), floor and table lamps, hall strip (hall-led-strip-1), corridor niche (corridor-led-strip-1), mirror lights in Guest bathroom and Master bathroom; 2 ceiling = all other lamps; 3 day = no lamps; sun and clear sky on 15 May at 13:00, sky calibrated to 15,000 lx on open ground, sun 95,000 lx. Only the GU10 (IKEA LEDARE, 345 lm, 36°, modelled as a narrow core plus a wide spill; also in the Philips Wyatt bedside lights), PILSKOTT and Paulmann Xana (picture lights, 420 lm per bar) data are real.

`scripts/rerender.py` works per view and per light group. A changed light re-renders only its own group in the views that see its room. A moved piece, door or room re-renders all groups. A small piece (≤ 20 cm) moved with its lights adds nothing. Use `--full` before a final set.

## Units and exposure
- Lux values are exact for the given lamp data (`scripts/calib.py`).
- Night pictures use one fixed exposure and white balance (`scripts/tm.py`). Day pictures get a neutral white balance and one fixed exposure for all views and versions: `DAYK = 0.0234` in `scripts/mix.py`.

## Speed (measured 2026-11-28, one view at 1440×1080, Apple M4 GPU, Metal)
| Setting | Time |
|---|---|
| 1 sample | 4 s |
| 64 samples (default) | 30 s |
| 256 samples | 134 s |
| 64 samples, denoiser off | 30 s |
| 64 samples on the CPU | 176 s |

It is path tracing (about 0.45 s per sample with about 560 sources). A full set is 63 renders (about 32 min); the only levers are incremental renders and fewer samples.

## Known limits
- Lamps are invisible sources: fixtures don't glow, and LED sources show as dots in mirrors. The LED edge of the bathroom mirrors is the exception: glowing plates.
- No IES beam files.
- The kitchen worktop is partly hidden from the top view by the wall cabinets.
- `scripts/rerender.py` ignores light leaking through open doors into rooms that no stale view lists.

Needs Blender 5.3 (`/Applications/Blender.app/Contents/MacOS/Blender`), the `04-model/scripts/jars`, and a Python venv with numpy, opencv-python-headless, matplotlib and pillow for `scripts/mix.py`.
