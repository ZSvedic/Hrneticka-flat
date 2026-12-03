# 07-blender: lighting pipeline

Blender (Cycles) is the tool for judging light. Zel found SH3D renders (old engine and YafaRay) and Nano Banana unusable for lighting decisions. The scene is rebuilt by script from the model `04-model/Hrneticka.sh3d` (one file, no version; git keeps the history); nothing in Blender is edited by hand.

**Renders run only when Zel asks for them** (reorg, 2026-11-29). A model, works, shopping or mixer change never starts Blender. A render set has its own tag (`v26`, the last one); the model may be newer than the latest set.

## Files
| File | What |
|---|---|
| `groups.json` | Lamp data per role; the **three light groups** (Zel, 2026-11-26): 1 ambient, 2 ceiling, 3 day; day settings (place, date, time, plan north, sun and sky lux); room boxes; views with their area and the rooms they see; sheet panels; mirror points |
| `cams.txt` | **The one camera list**: `name x y z(eye) yaw pitch fov`; yaw 0 = looking south, 90 = west, 180 = north, 270 = east. Kid room views: `11-kid-room`, `28-kid-room-from-south-door` (were `…-sara…`) |
| `make_lights.py` | Home.xml → `lights.json`. A lamp is named `<code>: <part>` (e.g. `kid-wall-light-2: up`); the **code** decides lamp set and role (table `RULES`, first match wins). The part: `up` shines up, `bar x\|y\|z` = a strip (4 sources 5 cm apart), `IP44`, `{lm= beam= k= r=}` overrides the lamp data, `-> x,y,z` aims the lamp. `OFFSET` moves a source that sits inside its fixture (shielded lights, Wyatt heads) out of the body |
| `s15_blender.py` | Builds the scene from the OBJ export and renders one linear picture per group and view (`<group>/<view>-<tag>.npy`); day = sun + calibrated sky; skips files that exist (argv[6] = comma-separated views to render only those) |
| `rerender.py` | Incremental renders: finds the views a model change makes stale and hard-links the rest from the previous render set |
| `render_version.sh` | One command: export, lights, inputs, `rerender.py`, Blender in the background |
| `mix.py`, `tm.py` | Sums group renders into `08-renders`: comparison sheets, lux maps, lux table, `mixer-data-<tag>.js`; points `09-mixer/light-mixer.html` at the new data (6 s, no Blender) |
| `calib.py` | Unit check of the lux values against a scene with a known answer |
| `journal.md` | Work log of this module |

## A render (only on request)
1. `07-blender/render_version.sh vPREV vNN 64 [--full|--keep-day]` from the repo root (`vNN` = the new render set's tag). `VIEWS=<view,view>` in front renders only those views and links all others from the previous set (the next set then needs `--full`). It copies the model to `render/blender/in/Hrneticka-vNN.sh3d`, so the next set can see what changed. It runs `caffeinate -i` with Blender in the background (`FG=1` waits). Wait for `S15 done` in `render/blender/out/run-vNN.log` (task notification, no polling).
2. `<venv>/bin/python 07-blender/mix.py render/blender/out 08-renders "Hrnetička lighting – vNN" vNN`
3. `python3 09-mixer/make_site.py vNN` (site index).
4. Check the mixer (see `09-mixer/README.md`), then list the previous set's render files in `08-renders` for Zel to delete.

Groups: 1 ambient = all wall lights, picture lights, TV shelf lights, kitchen strip (living-led-strip-2), dining pendant (living-pendant-1), floor and table lamps, hall strip (hall-led-strip-1), corridor niche (corridor-led-strip-1), mirror lights in Guest bathroom and Master bathroom; 2 ceiling = all other lamps; 3 day = no lamps; sun and clear sky on 15 May at 13:00, sky calibrated to 15,000 lx on open ground, sun 95,000 lx. Only the GU10 (IKEA LEDARE, 345 lm, 36°, modelled as a narrow core plus a wide spill; also in the Philips Wyatt bedside lights), PILSKOTT and Paulmann Xana (picture lights, 420 lm per bar) data are real.

`rerender.py` works per view and per light group. A changed light re-renders only its own group in the views that see its room. A moved piece, door or room re-renders all groups. A small piece (≤ 20 cm) moved with its lights adds nothing. Use `--full` before a final set.

## Units and exposure
- Lux values are exact for the given lamp data (`calib.py`).
- Night pictures use one fixed exposure and white balance (`tm.py`). Day pictures get a neutral white balance and one fixed exposure for all views and versions: `DAYK = 0.0234` in `mix.py`.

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
- `rerender.py` ignores light leaking through open doors into rooms that no stale view lists.

Needs Blender 5.3 (`/Applications/Blender.app/Contents/MacOS/Blender`), the `04-model/jars`, and a Python venv with numpy, opencv-python-headless, matplotlib and pillow for `mix.py`.
