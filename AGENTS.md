# AGENTS.md: Hrnetička interior design

**Start of a session:**
1. Read this file.
2. Read `OPEN-DECISIONS.md`: everything that waits for Zel.
3. Read the `README.md` and `journal.md` of the module you will work in. Read other modules only as far as the task needs them.

**End of a session:** update `OPEN-DECISIONS.md` (add new open items, remove settled ones), and add an entry to the `journal.md` of every module you changed (newest at the bottom: date, what, why, what's next). `journal-archive.md` is the full history up to the 2026-11-29 reorg; read it only when you need the background.

## Modules (reorg 2026-11-29, Zel: option A, numbered by phase)
| Folder | What | Reads | Writes |
|---|---|---|---|
| `01-building/` | Architect and engineer documents: what they say, known errors, coordinate mappings (the PDFs are in `private/building-docs/`, never public) | `private/building-docs/` | notes |
| `02-as-built/` | The flat today: fixed facts, as-built wall points, site photos | `photos/` | `as-built.md` |
| `03-design/` | Zel's wishes, design decisions per version | 01, 02 | notes |
| `04-model/` | Sweet Home 3D model (the source of truth), build scripts, plan | 01–03 | `Hrneticka-vNN.sh3d`, plan PNG |
| `05-works/` | Planned installation work: light points, smart home, electrician files | 02, 04 | `light-points.md`, `smart-home.md`, `Hrneticka-elektricar-vNN.md/.pdf` |
| `06-shopping/` | Shopping list | 05 | `shopping-list.md` |
| `07-blender/` | Lighting pipeline (renders on request only) | 04 | 08 |
| `08-renders/` | Render results (written by 07) | – | – |
| `09-mixer/` | Web app: light mixer and site index | 08 | `light-mixer.html`, `../index.html` |
| root | `AGENTS.md`, `OPEN-DECISIONS.md` (what waits for Zel), `README.md` (public landing), `index.html`, `.nojekyll`, `Renders/blender-lighting/light-mixer.html` (forwarding page for the old mixer link; keep), `render/` (ignored raw work), `private/` (ignored) | | |

**Working in parallel:**
- One agent per module. It edits only its own folder and reads other modules' outputs.
- A change that crosses modules runs in order, not in parallel (e.g. a moved light: 04 model → 05 electrician files → 07 render if Zel asks).
- Commit per module; `git pull --rebase` before `git push`.

**Renders only on request.** A model, works, shopping or mixer change never starts Blender (a full render takes about 32 min).

## Current state (2026-11-30)
- **Model `04-model/Hrneticka-v25.sh3d`.** Guest room (was "room 5"; light-group key `guest`): lights 13 (east) and 12 (west) at y 1166, height 175. Bathrooms: black floating vanities with oval vessel basins, and 70×70 mirrors with an LED border in the ambient group.
- **Render set v25** (full); mixer `09-mixer/light-mixer.html`: 3 groups (ambient, ceiling, day), 20 views plus top view and lux map.
- **Electrician (v25, Croatian):** `05-works/Hrneticka-elektricar-v25.pdf`. 7 points wait.
- **Smart home:** decided 2026-11-29, `05-works/smart-home.md`. Open points 1–10: box depth, constant power, master-switch wiring, neutral, shutters, radios, hub place, smart bulb vs module, no single-AA remote, second ensuite mirror feed.
- **Shopping list:** draft 4, `06-shopping/shopping-list.md`, about 3,005 €. Picture lights: plan A (Paulmann Galeria); the lux check says it is too bright on 3 of 4 paintings, second choice Astro Renoir (about 3,290 €).
- **Dining ceiling point** measured (295 from W, 232 from N; matches the electrical plan): 60 cm off the model's pendant; fix deferred.
- **Next:** the open decisions in `OPEN-DECISIONS.md` (site checks, samples, dining, picture lights, smart-home points 1–10), then the drill sheet for the electrician.

## Owner rules (Zel)
- Ask for confirmation before any drastic change to models or files. Propose a before → after list with the evidence for each item, then wait.
- **When sources conflict, trust them in this order:**
  1. Zel's latest site photos with measurements (`02-as-built/photos/`);
  2. architect and engineer drawings (`01-building`; files in `private/building-docs/`);
  3. old files, the marketing catalogue and screenshots.
- If a conflict can't be settled by evidence, list it and ask. Never pick silently.
- Short answers, metric units, options labelled A/B/C, steps 1/2/3.
- Never edit a model in place: each version is a new file, `Hrneticka-vNN.sh3d`.
- **Folder names stay fixed; the version goes in the file name** (e.g. `08-renders/luxmaps-v25.png`). Never make a `…-vNN/` folder.
- Once the vNN files are done and Zel has seen them, list the v(NN−1) files for him, then delete them (`git rm`; git keeps the history).
- **Naming (2026-11-28):** no "S15" in file names, page titles or the repo name (people confused flat S15 with version 15). Internal code names (`S15Tool.java`, `s15_blender.py`, `S15_TAG`, `S15 done`) stay.
- **Commit and push by default** when a task is finished (Zel, 2026-11-28).

## Environment
- Everything runs on the Mac in Claude Code's Bash: Java (`/opt/homebrew/opt/openjdk`), Blender 5.3 (Metal GPU, Apple M4), git, `gh` (logged in as ZSvedic), `pdftoppm`/`pdfunite`, ImageMagick, headless Chrome.
- The repo is `~/LOCAL/CODE-2026/Hrneticka-flat/` and holds everything the design needs (2026-11-30). The Drive root `My Drive/Zeljko/Real estate/Hrneticka/` keeps only private matters that the design doesn't use (contracts, land registry, prices, the untrimmed building PDFs, the shopping-links Google Doc); its `Interior-design` shortcut points to the repo.
- Every `.py` file you create or edit starts with one comment line: `# One-time file, converts X to Y, last modified by <model> on yyyy-mm-dd hh:mm` (Zel, 2026-11-30).
- System `python3` has no libraries. `plan_svg.py`, `electrician.py` and `mix.py` need a venv with matplotlib, pillow, numpy and opencv-python-headless (make one in the session scratchpad).
- Long jobs: run Blender in the background with `caffeinate -i` and wait for the task notification.
- Place: Zagreb, Stenjevec. Plan north (up, −y) points to bearing 25°.

## Publishing (GitHub, public)
- Repo `github.com/ZSvedic/Hrneticka-flat`, branch `main`; GitHub Pages at `https://zsvedic.github.io/Hrneticka-flat/`. Zel sends that link to people.
- Everything that `.gitignore` doesn't list becomes public on push, journals included. Keep private matters out (no lock hardware, keys, e-mail addresses).
- **Never publish:** `render/`, `private/`, `04-model/jars/`, `07-blender/lights.json`, `*.exr`, `*.blend`, building documents (they go in `private/building-docs/`), anything from the Drive root (contracts, prices). Photos are public only with the GPS removed.
- **To update:**
  1. `git status`: check nothing private is listed.
  2. `git add -A && git commit && git push`.
  3. Wait until `gh api repos/ZSvedic/Hrneticka-flat/pages/builds/latest` says `built` (an until-loop, not a chained sleep).
  4. `curl` the site and the mixer for 200.
