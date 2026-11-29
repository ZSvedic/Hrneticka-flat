# Repo reorganisation: proposal (Claude, 2026-11-29). Waiting for Zel's OK.

This file is deleted once the reorg is done.

## Why
1. **Slow iterations.** A model change now runs everything: model, plan, electrician files, Blender, mixer, site. A full render is 63 × 30 s ≈ 32 min.
2. **No separate modules.** Parallel agents would edit the same folders and the same `journal.md`.
3. **Too many generated files.** The electrician set alone is 7 files.
4. **Folders follow tools, not phases.** `Claude-tools` and `Claude-vectors` say nothing about what is inside.

## Target layout (option A: numbered by phase)
| Folder | What | Reads from | Writes |
|---|---|---|---|
| `01-building/` | Architect and engineer documents: what they say, where they are on Drive (the PDFs stay on Drive, since the repo is public), known errors (guest-bathroom door is north, not east), coordinate mappings, `overlay_architect.py`, `electrical_grid.py` | Drive | notes |
| `02-as-built/` | The flat today: fixed facts, as-built wall points, board circuits, site-photo index (photos stay on Drive) | Drive photos | `as-built.md` |
| `03-design/` | Zel's wishes (`interior-spec.md`) and design decisions per version (`furnishing-notes.md`) | 01, 02 | notes |
| `04-model/` | Sweet Home 3D: `Hrneticka-vNN.sh3d`, `build_vNN.py`, `S15Tool.java`, `ExportObj.java`, `make_sh3d.py`, `plan_svg.py`, `models/`, `jars/` (ignored), plan `Hrneticka-vNN-plan.png`, `nano_banana.py` | 01–03 | model, plan |
| `05-works/` | Planned installation work: light points, smart-home decisions, electrician list and drawing, `electrician.py` | 02, 04 | `light-points.md`, `smart-home.md`, `elektricar-vNN.md` + `.pdf` |
| `06-shopping/` | Shopping list for fixtures, switches, smart-home devices | 05 | `shopping-list.md` |
| `07-blender/` | Lighting pipeline: `groups.json`, `cams.txt`, `make_lights.py`, `s15_blender.py`, `rerender.py`, `render_version.sh`, `tm.py`, `calib.py`, `mix.py` | 04 | 08 |
| `08-renders/` | Render results only: `compare-vNN_*.jpg`, `luxmaps-vNN.png`, `lux_table-vNN.md`, `mixer-data-vNN.js` | (07) | – |
| `09-mixer/` | Web app: `light-mixer.html` loads `08-renders/mixer-data-vNN.js` instead of embedding 4.8 MB of pictures | 08 | – |
| root | `AGENTS.md` (short: global rules + this map), `README.md`, `index.html`, `.nojekyll`, `render/` (ignored raw work), `private/` (ignored) | | |

Option B: the same folders without numbers (`building/`, `as-built/` …). Shorter paths, but you lose the phase order.

## Working rules that change
1. **Renders only on request.** Model, works, shopping and mixer changes never start Blender. Each render set carries the model version it shows, for example "renders v25" while the model is already v27. The mixer title shows that render version.
2. **Mixer changes need no re-mix.** The app is plain HTML and data comes from a file, so a change to the app is an edit plus a reload (seconds).
3. **One agent per module.** An agent edits only its own folder and reads other modules' outputs. A change that crosses modules runs in order (for example, model first, then works), not in parallel.
4. **Docs per module.** Each folder gets a `README.md` with what it holds, its inputs and outputs, commands and its rules. The Blender and model workflows move out of `AGENTS.md` into those files. `AGENTS.md` shrinks from 139 to about 60 lines.
5. **Journal per module.** Each folder gets its own `journal.md`, so two agents don't write the same file. The current `journal.md` (303 lines) becomes `journal-archive.md`, which agents don't have to read.
6. **Versions:** only the model carries vNN. Living documents (smart-home, light points, shopping) carry no version; git keeps their history. The electrician files keep the model version they were made from.

## Fewer files (before → after)
| Set | Before | After |
|---|---|---|
| Electrician | `.md`, `.html`, `.pdf`, `-shema.svg`, `-shema.png`, `-shema.pdf`, `-zidovi.png` (7) | `elektricar-vNN.md` + one `elektricar-vNN.pdf` with list, plan and wall views (2); the rest goes to the ignored `render/` folder |
| Plan | `-plan.svg` (868 KB) + `-plan.png` | `-plan.png` only (the site links the PNG); SVG in `render/` |
| Mixer | 4.8 MB HTML with pictures embedded | small `light-mixer.html` + `mixer-data-vNN.js` |
| Tools | `Claude-tools/` (one folder, 20 files) | split into 01, 04, 05, 07 |

## Links that must keep working
- `…/Renders/blender-lighting/light-mixer.html` (you've sent it to people): it becomes a tiny page that forwards to `09-mixer/light-mixer.html` and keeps `#view=`.
- The site index and README are updated to the new paths.

## Cost and check
- About 1 hour: move files with `git mv` (history stays), fix paths in the scripts, write the READMEs.
- Test without rendering: model `check`, plan, electrician files, `mix.py` on the existing v25 raw renders, mixer in the browser (800×600 and phone), site links return 200.
- No re-render needed.

## Decisions for Zel
1. A numbered folders, or B plain names?
2. Plan: PNG only, or keep the SVG too?
3. OK to move the journal to `journal-archive.md` and start per-module journals?
