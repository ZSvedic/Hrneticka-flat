# Journal: Hrnetička interior design

Newest entries at the bottom. Each entry covers: what was done, files produced, decisions, and what's still open.

## 2026-10-19/20: v1–v10 (earlier sessions)
- Traced the walls from the developer plan into SH3D. The spec `Claude-vectors/S15-interior-spec.md` was written from Zel's voice notes.
- v8–v10 furnished the flat from `Zel-sketch-v1.jpeg`:
  - kitchen L-shape, 200×100 dining table, desk, 85" TV, 300×230 corner sofa;
  - furnished bedrooms;
  - terrace with sails and floor options (furniture groups you toggle with the Visible checkbox).
- Details per room are in `Claude-vectors/S15-furnishing-notes.md`.

## 2026-10-21: v11 (deleted), then v12
- v11 was built from the wrong floor page and wrong assumptions, then deleted. Lessons:
  - confirm a list of changes before building;
  - check each change against the photos;
  - follow the trust order.
- Extracted `Building-docs/S15-architect-plan.pdf`.
- **v12** = v10 plus the confirmed shell fixes: ceiling 280, windows, doors, bathroom 2 door north, shafts, tiles, terrace levels and railings. Full before → after table with evidence: `S15-furnishing-notes.md`, v12 section.
- Files:
  - `S15-Hrneticka-v12.sh3d`
  - `Claude-vectors/S15-v12-plan.*`
  - `Renders-v12/` (12 SH3D previews + 12 Nano Banana renders, about $0.07 each)
  - `Claude-tools/build_v12.py`

## 2026-11-18: handoff
- Zel moved the folder to `My Drive/Zeljko/Real estate/Hrneticka/`. Added `AGENTS.md` and this journal.
- Added a Pillow fallback to `nano_banana.py`, for when `sips` isn't available.
- **Open: shell accuracy vs `Building-docs/S15-architect-plan.pdf`.** Zel says v12 still doesn't match the drawing. Example: the living room → terrace door looks too small.
  - v12 has it at 300×240 on a 20 cm threshold, centred x 1146, which matches the plan opening x ≈ 996–1296 on the 2026-10-21 overlay.
  - So check the 3D model and the render first. The catalog piece is `eTeks#sliderWindow126x200` scaled to 300; its frame or sash may look narrow, or one panel may be drawn slid into the wall.
  - Also check that its rendered size matches the photos IMG_2011, IMG_2012 and IMG_2029. The tape in IMG_2012 reads 300 cm before the door's right edge, so the real door may be wider than 300.
- **Open: lighting.** v12 has only a few lamps: wall lights, pendants, desk lamps. Next:
  1. Place ceiling and wall lights from the electrical plan. The legend is in `Mapa III`. The electrical plan also shows the bathroom 2 door on the wrong side; ignore that.
  2. Make night renders.
  3. Then ambient and spot lights.

## 2026-11-18 (b): v13 audit, waiting for Zel's OK (nothing built yet)
- Audited v12 against `Building-docs/S15-architect-plan.pdf` (vector overlay) and the site photos. Scratch files: `../.claude-tmp/v13/` (`overlay.py`, `ov12_*.jpg`, `elgrid.py`, `elg_*.png`).
- **Terrace door cause found:** dimensions are right (300×240, east edge 169 from the east wall; IMG_2011/2012 tape reads about 166). The 3D model is wrong: the piece carries stale `widthInPlan="132.08"`, `heightInPlan="209.868"`, so SH3D cuts a 132×210 wall hole and hides the rest of the door in the wall. Sara's south door has the same stale `widthInPlan` (132 instead of 160). A test with the attributes removed renders the full 300 door.
- **Plan → model mapping (verified):** `pt_x = 843.6 + (x − 1464.71)·0.56693`, `pt_y = 207.7 + (y − 305.88)·0.56693` (PDF points; anchor = living room NE inner corner). The mapping in AGENTS.md could not be verified because the old crop is unknown.
- **Electrical plan:** vector page is p. 56 of `Mapa III` (legend p. 74). Mapping at rotation 0: `x = 32.08 + (Y − 595.08)/0.28346`, `y = 296.88 + (621.36 − X)/0.28346`. S15 has 12 ceiling points, 2 mirror outlets, 2 terrace wall lamps.
- **SunFlow:** light sources render at LOW and HIGH; night works by passing `-Dt=<night epoch ms>`. HIGH takes about 13 s at 320×240. Background jobs die when a bridge call returns, so each render must fit in one call (max 180 s).
- **Open:** the before → after list was sent to Zel in chat. Build v13 only after his OK. Questions to him: wall re-snap yes/no, hallway passage stubs, corridor niche size, lights from plan vs as-built points in photos.

## 2026-11-18 (c): v13 built (shell per architect plan, lights, night renders)
- Zel approved: wall re-snap, photo estimates for the passage and the niche, as-built light points from photos, bathroom mirror light on the east wall, dining point feeds the two pendants.
- **v13** = v12 + shell fixes + lights. Full before → after table: `Claude-vectors/S15-furnishing-notes.md`, v13 section.
- Correction to the list sent in chat: the hallway east part is 114 deep at the passage (bedroom wall to laundry wall), not 106. Passage built as north stub 10 / opening 82 / south stub 22.
- Files:
  - `S15-Hrneticka-v13.sh3d`
  - `Claude-vectors/S15-v13-plan.svg/.png`
  - `Renders-v13/sh3d-low/` (14 day views), `Renders-v13/sh3d-low-night/` (14 night views), two overview sheets
  - `Claude-tools/build_v13.py`, `lights_off.py`, `cams-v13.txt`, `overlay_architect.py`, `electrical_grid.py`
- Day previews use a temporary copy with the new lights off (`lights_off.py`; hall, corridor and laundry spots stay on because those rooms have no windows). The saved v13 has all lights on.
- Render times at 1024×768 LOW with 39 light sources: 15–40 s by day, 30–95 s at night. Max 3–4 views per bridge call.
- **Open:**
  - Zel to review the day and night overviews. No Nano Banana renders yet.
  - Estimates to confirm on site: passage stubs and opening, corridor niche 60×33, light points (±20), laundry and wardrobe-niche shaft boxes (plan only).
  - Next: ambient and spot lights. Fixtures are plain placeholders (white boxes); choose real lamps then.
  - Furniture was moved with its room (up to 6 cm); Sara's room is 8 shorter, so check her furniture for tight spots.

## 2026-11-18 (d): lighting toolchain: YafaRay test, Blender pipeline started
- Zel confirmed v13 doors, sizes and light positions. Next task: positions for ambient wall lights, compared as switchable variants.
- **YafaRay** (built into SH3D 7) runs only on the Mac (native libraries in the app). Needs `brew install openjdk` (done). `Claude-tools/run_render_mac.sh`, `S15Tool.java -Dengine=yafaray`. 31–46 s per 1024×768 view at best quality vs 160 s for SunFlow best. Cleaner picture, same unrealistic light (no units, round glows). Results: `Renders-v13/yafaray-test/`.
- **Decision (Zel): use Blender (Cycles) for lighting.** SH3D stays the only source of truth; the Blender scene is rebuilt by script each time.
  1. `Claude-tools/ExportObj.java`: headless OBJ export of the `.sh3d` (Linux VM is fine).
  2. `Claude-tools/blender/make_lights.py`: Home.xml → `lights.json`; lamp data (lumens, kelvin, beam) is the `LAMPS` table in that file. Current values are assumptions.
  3. `Claude-tools/blender/s15_blender.py`: runs on the Mac (`/Applications/Blender.app/Contents/MacOS/Blender -b -P …`), Blender 5.3, Metal GPU. Makes pictures plus a lux array per view; `TOP:x0,y0,x1,y1` gives a top-down lux map. `luxmap.py` colours it and prints room statistics.
  4. Units verified with `calib.py`: irradiance = P/(4π d²), lux from the diffuse passes matches theory (542 vs 544).
- **Mac shell limits:** the MacOS-MCP shell cannot read the Google Drive folder. Hand-over folder `~/LOCAL/S15-render` is connected to the session (VM: `$HOME/mnt/S15-render`). Mac calls time out after about 80 s: start jobs with `nohup … &` and poll. The first Cycles GPU render compiles kernels for about 3 minutes; after that about 55 s per 1280×960 view at 200 samples.
- First test (all v13 lights on, assumed lumens): living room median about 65 lux, bedroom about 60, dining table about 200, hall about 105. Results: `Renders-v13/blender-test/`.
- **Open:** window glass renders as flat grey; lamps are invisible point sources (no glowing fixture); variants as SH3D groups → Blender collections not built yet; real lamp choices and IES files from Zel.

## 2026-11-18 (e): v14 with ambient light variants, first Blender comparison
- Zel sent the electrician a plan with 17 red circles (wall-light points) plus photos of his current flat: narrow up/down cylinders, wider shielded bedside lights, pucks under shelves. He asked for variants ready for review.
- **v14** = v13 + two switchable groups (`build_v14.py`): "AMBIENT A" (Zel's points: 9 new up/down wall lights, desk shelf with 2 pucks, TV shelf with 2 pucks, niche puck; circles 2, 3, 12, 15 are the reading lights that already existed) and "AMBIENT B" (kitchen under-cabinet pucks, Claude's suggestion). Built without prior OK because Zel was away and asked for results; nothing in v13 was changed.
- Readings and conflicts are in `Claude-vectors/S15-wall-light-points-DRAFT.md`. Circle 4 (bedroom west wall) was not placed: the wardrobe is there.
- **Blender variants** (`Claude-tools/blender/variants.json`): V0 ceiling + pendants, V1 wall lights narrow 40°, V2 wall lights wide 110°, V3 V1 + kitchen + pendants, V4 everything. Lamp lumens are assumptions (350 lm per up/down beam, 180 lm per puck, 1,600 lm per ceiling lamp).
- Results in `Renders-v14/blender-lighting/`: `compare_<view>.jpg` (10 views), `luxmaps.png`, `lux_table.md`, single images in `variants/`. 55 renders at 1280×960 took about 35 minutes (38 s each).
- Findings: wall lights alone leave the living room at about 22 lux median (west half and kitchen almost dark) and the hall at 2–4 lux; bedrooms 50–110 lux. Kitchen worktop: 63 lux from ceiling lamps, about 300 with under-cabinet light.
- Fixes in `s15_blender.py`: window glass is now real glass; lamp data per variant; spots can point up; EXR passes are multi-part in Blender 5.
- **Open:** Zel to review variants; confirm circle readings (4, 5, 8, 10, 11, 12); real lamp models and lumens; add ambient points for hall and living-room west half if he wants wall-only evening light there.

## 2026-11-19: handoff to a new session
- Updated `AGENTS.md`: current state, lighting decision (Blender), Mac-shell limits, hand-over folder `~/LOCAL/S15-render`, Blender workflow. Added `Claude-tools/make_sh3d.py` (the zip step, previously only in VM scratch) and a README section.
- No model or render changes. Still waiting for Zel's feedback on variants V0–V4 and the six unclear circles.

## 2026-11-19 (b): v15 from Zel's review, light mixer page, critique
- **Zel's answers:** v12 and v13 deleted by him. No narrow-beam variant; his lamp is the IKEA LEDARE GU10 (345 lm, 2700 K, 36°, 600 cd). Review items a–j built as **v15** (`build_v15.py`); before → after table in `Claude-vectors/S15-furnishing-notes.md`, v15 section. The six unclear circles are settled by his list except circle 4 (not mentioned).
- **Fuse and network boxes:** stay west of the bathroom door (photos IMG_1958, IMG_2019). Zel first wrote "east", then confirmed west the same day.
- **Interpretations made without asking** (tell Zel, easy to change):
  - "ambient lights lighting the picture" = up/down wall lights 20 above the picture's top edge;
  - hall artwork = the existing 100×70 picture on the south wall by the front door, now with two lights;
  - east painting 150×70 replaces the book shelf;
  - Sara's desk lights are 45 either side of the desk centre (the terrace door blocks a wider spacing);
  - room 5 desk 160×75 built from boxes (top + 4 legs).
- **New method (replaces fixed variants):** one linear render per light group and view, then sums. `blender/groups.json`, `s15_blender.py`, `mix.py`, `mixer_template.html`. 90 renders at 1024×768, 128 samples, about 17 s each.
- **GU10 model:** core 456 cd over a 47° soft cone plus spill 144 cd over 120°: 345 lm, 600 cd, half intensity at 18°. A uniform 36° cone at 600 cd holds only 184 lm, so about half the light is outside the nominal beam.
- **Files:** `S15-Hrneticka-v15.sh3d`, `Claude-vectors/S15-v15-plan.*`, `Renders-v15/blender-lighting/` (`light-mixer.html`, 13 `compare_*.jpg`, `luxmaps.png`, `lux_table.md`), `Claude-vectors/S15-wall-light-points-DRAFT.md` (rewritten for v15), `Claude-vectors/S15-v15-critique.md`. Raw renders: `~/LOCAL/S15-render/blender/out15/`.
- **Findings (median lux):** ambient preset P1: living 60, sofa 60, dining table 62, living desk 163, kitchen worktop 151, hall entrance 93, corridor 57. Ceiling only: hall 275, corridor 273, living 53.
- **Critique** (fresh subagent, nothing implemented, as Zel asked): top points are dimmers on every group, low shaded lamps via switched sockets, kitchen bar at the front edge and stronger, laundry light 10 collides with the terrace door, ceiling spots for the south picture, shelf-front LED profile for the niche.
- **Checked:** 11 of the 13 sheets viewed (not 04 and 17, the bed-wall views); mixer page tested in headless Chrome (photo view and lux view). Not checked: SH3D GUI opening of v15 (only the headless loader), no SH3D previews made.
- **Leftovers:** `~/LOCAL/S15-render/blender/obj15/` is a duplicate of `v15/obj15/`; test images in `out15/` (`chk_*.jpg`, `mixer_*.png`). The unused view `20-living-south-picture` renders are also there.
- **Open:** Zel's review of v15; option choices (south picture, niche); which critique points to adopt; circle 4; real data for the non-GU10 lamps; then the final drill sheet.

## 2026-11-19 (c): v16 from Zel's answers to the critique
- **Zel's decisions on the critique** (his numbering):
  1. dimmers on every group: yes;
  2. switched sockets: yes, with low lamps shown;
  3. kitchen bar at 1/3 of the cabinet depth from the wall (not the front edge);
  4. laundry light to the south wall, opposite Sara's socket, higher;
  5. south picture: ceiling spots only;
  6. niche: LED profile under the front edge of each shelf;
  7. paintings get overhead picture lights; the GU10 cylinders are "not good for paintings".
- **New from Zel:** circle 4 and a laundry north-wall point are feeds for closet interior lights; hall reshuffle (seat with shoe shelves, hanger panel, top cabinet with hidden light bar, large mirror opposite, vertical artwork with light at the T); one curved dining pendant; higher render resolution.
- **Real lamps from Inge (IKEA PILSKOTT):** pendant 97 cm, 1,100 lm; floor lamp 112 cm, 700 lm. The links arrived mid-render, so the first v16 batch (assumed 150 cm / 2,400 lm pendant, 140 cm / 1,000 lm bars) was stopped and v16 rebuilt before Zel saw it. Leftovers of that batch: `~/LOCAL/S15-render/blender/out16/`, `out16t/`, `out16t2/`, `v16/obj16/`.
- **v16** built by `build_v16.py`; before → after table in `S15-furnishing-notes.md`, v16 section. Interpretations to tell Zel:
  - the laundry light is at x 667 (120 from the west wall), where the electrical plan shows Sara's socket on the other side;
  - "art downlight" at the T = a 45 cm picture light, as in item 7;
  - mirror 120×170; seat 152×45×45; top cabinet 50 deep; artwork 90×140;
  - low lamps: living SE corner behind the sofa, living NE corner (replaces the floor lamp), table lamp by the east window, bedroom SE corner. The hall has no extra low lamp: the seat bar does that job.
  - The kitchen bar keeps the assumed 600 lm per metre (the critic wanted 1,000–1,400).
- **Pipeline changes:** generic `<Group> bar x|y|z:` expansion; new lamp roles; frame glass at listed points becomes a real mirror in Blender (`mirrors` in `groups.json`); presets can carry a dim level; renders at 1440×1080, about 27 s each (105 renders).
- **Files:** `S15-Hrneticka-v16.sh3d`, `Claude-vectors/S15-v16-plan.*`, `Renders-v16/blender-lighting/` (`light-mixer.html` 7 MB, 15 `compare_*.jpg`, `luxmaps.png`, `lux_table.md`), light-points draft rewritten (fixed lights, switched sockets, dimming groups, closet feeds). Raw renders: `~/LOCAL/S15-render/blender/out16b/`.
- **Findings (median lux):** ceiling only: dining table 317 (PILSKOTT pendant), hall 265, corridor 272. Ambient: living 40, sofa 28, living desk 156, worktop 167, hall 89, corridor 114 (niche profiles at full power), bedroom 60. With low lamps: living 48, sofa 36. Ambient + low dimmed to 40 %: living 19, sofa 14, hall 36.
- **Checked:** 10 of the 15 sheets viewed (hall ×5, living sofa corner, kitchen, and test renders of the south wall and pendant); mixer page opened in headless Chrome. Not viewed: bedroom, Sara and room 5 sheets.
- **To delete by hand:** `Renders-v16/_to_delete/compare_19-kitchen-worktop.jpg` (old camera, blocked by the pendant; replaced by `19-kitchen-from-table`).
- **Not done:** no new critic run on v16; critic points on softer up-lamps, bedside reading lights, room 5 spacing and a night light were not taken up by Zel.
- **Open:** Zel's review of v16; real picture sizes; curtains near lights 1, 14, 16; whether the sofa needs a reading light (28–36 lux there in ambient); then the final drill sheet.

## 2026-11-24: published to GitHub
- Zel asked to share the lighting project. His choices: public repo, contents = renders + scripts + model + journal and AGENTS.md as they are, GitHub Pages on.
- **Repo:** `github.com/ZSvedic/S15-flat` (public). **Site:** `zsvedic.github.io/S15-flat/` (landing page `index.html`, links to the v16 light mixer, 15 comparison sheets, lux table, lux maps, plan).
- **Included:** `AGENTS.md`, `journal.md`, `Claude-tools/` without `jars/`, `Claude-vectors/` without `S15-handoff-prompt.md` (obsolete, contained Zel's e-mail in a path), `Renders-v15/`, `Renders-v16/` without `_to_delete/`, both `.sh3d` models. Added in the repo only: `README.md`, `index.html`, `.gitignore`, `.nojekyll`.
- **Left out on purpose:** `Building-docs/`, `Hrneticka-photos/`, `Ugovori/`, `Zel-sketch-v1.jpeg`, SH3D jars.
- **How it was pushed:** this cloud session cannot create or push to GitHub repos. The repo was created and pushed from the Mac with Zel's `gh` login. Working copy on the Mac: `~/LOCAL/S15-flat` (a copy, not linked to the Drive folder).
- **To update the site later:** copy the changed files from Drive into `~/LOCAL/S15-flat` (via `~/LOCAL/S15-render`, since the Mac shell cannot read Drive), update `index.html` if the render folder name changes, commit and `git push`.


## 2026-11-25: folder layout review (plan only, nothing moved)
- Zel dislikes the split: working files in Drive `Interior-design/`, a copy in `~/LOCAL/S15-flat` (git), raw renders in `~/LOCAL/S15-render`. He wants one place, under `~/LOCAL/CODE-2026/`, with renders as a subfolder.
- Checked: the Drive folder and the repo are the same except `AGENTS.md` and `journal.md` (Drive newer), Drive-only `Claude-tools/jars/`, `Zel-sketch-v1.jpeg`, `Claude-vectors/S15-handoff-prompt.md`, `Renders-v16/_to_delete/`, and repo-only `README.md`, `index.html`, `.gitignore`, `.nojekyll`. Repo is clean and equal to `origin/main`; it is public, Pages serves `main`.
- **Proposed (waiting for Zel's OK):** one home `~/LOCAL/CODE-2026/S15-flat/` = git repo = working folder; raw renders in `render/` (git-ignored); jars and the sketch git-ignored; `Interior-design/` leaves Drive. The other Drive folders stay where they are. No symlink in Drive.
- **Open:** Zel's choice of layout, repo visibility (public with `.gitignore`, or private, which needs a paid GitHub plan for Pages), and what to do with the old Drive folder and render leftovers. The v16 review items are unchanged.

## 2026-11-25 (b): moved to one home, `~/LOCAL/CODE-2026/S15-flat/`
- **Zel's decisions:** one home (this repo folder); public repo with `.gitignore`; keep the old Drive folder renamed for a while; add a symlink in Drive as a test; fixed folder names with the version in the file name, and delete v(NN−1) files once vNN is done.
- **Done:**
  - `~/LOCAL/S15-flat` → `~/LOCAL/CODE-2026/S15-flat` (git remote unchanged).
  - `~/LOCAL/S15-render` → `render/` inside the repo, git-ignored.
  - Copied from Drive: the newer `AGENTS.md` and `journal.md`, `Claude-tools/jars/` (git-ignored), `Zel-sketch-v1.jpeg` → `private/` (git-ignored).
  - Drive: `Interior-design/` renamed to `Interior-design-OLD/` with a `MOVED.md` note; `Interior-design` is now a symlink to the repo folder.
  - `AGENTS.md` rewritten for the new layout (folder map, environment, lighting steps 4–5, publishing); one path note in `Claude-tools/README.md`.
- **Checked:** all 99 files of the old Drive folder that belong in the repo are byte-identical here (sha256); v16 loads with `S15Tool.java check` from the new place (walls 23, rooms 10, pieces 550). Not in the repo on purpose: `S15-handoff-prompt.md` (obsolete) and `Renders-v16/_to_delete/`, both still in `Interior-design-OLD/`.
- **Not done:** nothing committed or pushed; nothing deleted; no folder renamed to the fixed-name scheme yet.
- **Mac shell and Drive:** an `ls` of the Drive folder from the Mac-native shell hangs (no error). The shell runs as its own process under the Claude app, and macOS has not given it access to Google Drive files.
- **Open:**
  - Zel's OK for the change-over list sent in chat: fixed names (`Renders/`, `render/blender/in`, `render/blender/out`), and deletion of v15 and older files and the render leftovers.
  - Zel watches whether Google Drive uploads through the symlink. Remove the link in Finder if it does.
  - Commit and push when Zel says so.
  - The v16 review items are unchanged.

## 2026-11-25 (c): fixed folder names, clean-up, pushed
- **Zel approved** the change-over list and asked for commit and push.
- **Symlink test:** Google Drive shows `Interior-design` as a single file ("Downloaded") and did not upload the folder behind it (Zel's screenshot).
- **Renamed (git mv, bytes unchanged):** `Renders-v16/blender-lighting/*` → `Renders/blender-lighting/` as `light-mixer-v16.html`, `compare-v16_<view>.jpg` (15), `luxmaps-v16.png`, `lux_table-v16.md`. Links in `index.html` and `README.md` updated; no broken local links.
- **Raw renders:** `render/blender/v16/` → `render/blender/in/`, `render/blender/out16b/` → `render/blender/out/`.
- **Removed from the repo (still in git history):** `Renders-v15/`, `S15-Hrneticka-v15.sh3d`, plan drawings v12–v15.
- **Moved to the Mac Trash** (`~/.Trash/S15-cleanup-2026-11-25/`, 1.3 GB): raw data of v13–v15, the stopped first v16 batch (`out16`, `out16t`, `out16t2`, `obj16`), loose script copies and old test files from the former hand-over folder.
- **Deleted for good:** Drive `.claude-tmp/` (82 MB of scratch from v11–v13).
- **`mix.py`:** optional 4th argument, a version tag that goes into the output file names. Tested on `render/blender/out` with tag `v16`: 18 files with the new names, lux table identical to the published one.
- **Known small flaw:** the v16 sheets were renamed, not re-made, so the text inside each picture still says `light-mixer.html`.
- **Not done:** raw file names in `render/blender/out/` carry no version yet. This must be added to `s15_blender.py` and `mix.py` before the first v17 render (see AGENTS.md, lighting step 4).
- **Open:** Zel deletes `Interior-design-OLD/` in Drive and empties the Trash when he is satisfied. The v16 review items are unchanged: picture sizes, curtains near lights 1, 14, 16, low-lamp corners, lamp data, sofa reading light.

## 2026-11-25 (d): site photos IMG_2455–2488, v17, Nuki check
- **Photos:** 34 new photos sorted into the room folders in Drive `Hrneticka-photos/`; the empty `Hrneticka-2026-11-25/` folder removed. 10 old photos of the same angle moved to the Mac Trash (`~/.Trash/S15-photos-replaced-2026-11-25/`); mapping in `S15-furnishing-notes.md`, v17. `nano_banana.py` references repointed.
- **v17** (`build_v17.py`): door hall → living 82×210 (Zel; hinge south, opens into the living room = Claude's choice), front door hinge moved to the south jamb (photos), AC unit on the living south wall, living facade light x 1060 → 1125, group "AS BUILT" with 53 switch/socket/thermostat/outlet markers (±15). Loads with `S15Tool.java check` (on the Mac it needs `--add-exports java.desktop/com.apple.eio=ALL-UNNAMED` and a writable `-Duser.home`). Plan `Claude-vectors/S15-v17-plan.*` (red dots = as-built points; `plan_svg.py` updated; it needs matplotlib, which the Mac's python3 lacks: a scratch venv was used).
- **Conflicts for Zel (not changed):** C1 bedroom wardrobe covers the ensuite switch and a socket; C2 bed not centred between the bedside sockets; C3 open front door overlaps the hall mirror; C4 AC above the Canadair picture; C5 switch just below the east painting; C6 Sara light 15 next to thermostat/switch; C7 ensuite mirror outlet off-centre; C8 existing sockets could be the switched sockets L1/L3. Two unknown boxes (living south wall, laundry). Details in the furnishing notes.
- **Nuki:** possible with the Smart Lock Ultra (own cylinder) or the Pro on a new cylinder with emergency function; ask the door maker whether a cylinder change keeps the door's security and fire rating. Lock hardware details kept out of this public file.
- **Not done:** no Blender re-render (the raw-file versioning in `s15_blender.py`/`mix.py` is still needed first); light mixer still v16; v16 files not deleted; nothing committed.

## 2026-11-26: v17 light renders and mixer
- Zel asked for the re-render. Raw render names now carry the version: `S15_TAG=v17` for `s15_blender.py` → `<group>/<view>-v17.npy`, `lumens-v17.json`; `mix.py` reads tagged files and falls back to untagged only for v16. `mix.py` finds the DejaVu font from matplotlib on the Mac.
- OBJ export and render ran Mac-native (this session's Bash). 97 renders at 1440×1080, 128 samples; the run took from 16:07 to 10:29 the next day because the Mac slept, about 25 s per render while awake.
- **Files:** `Renders/blender-lighting/` 15 `compare-v17_*.jpg`, `luxmaps-v17.png`, `lux_table-v17.md`, `light-mixer-v17.html` (7.4 MB, checked in headless Chrome). `index.html` and `README.md` now link v17 (no broken local links). Not pushed.
- **Results:** lux values are within ±1 of v16 (the AC and the frame-only door change little). The living south wall sheet shows the AC lit by spots 9e/9f (conflict C4).
- **Not done:** v16 files not deleted (wait until Zel has seen v17): `S15-Hrneticka-v16.sh3d`, `Claude-vectors/S15-v16-plan.*`, `Renders/blender-lighting/*-v16*`, raw v16 renders in `render/blender/out/<group>/*.npy` without a tag, `render/blender/in/obj16b`, `in/lights-v16.json`. Nothing committed.

## 2026-11-26 (b): v17 pushed, Zel's review → v18
- v17 committed and pushed (8af024c); site checked (200). Before the commit the front-door lock hardware details were taken out of this journal (public repo).
- Zel's review of v17 (doors open, C1–C8, intercom, Nuki). v16 deleted on his request: tracked files `git rm`; raw v16 renders, `obj16b`, `lights-v16.json` moved to the Mac Trash (`~/.Trash/S15-v16-raw-2026-11-26/`, 938 MB).
- **v18** (`build_v18.py`): interior doors drawn open (4 cm leaf at 90° plus the plan swing; SH3D can't open door models, so front, terrace and balcony doors are closed in 3D and open only in the plan); bathroom door hinge west, opens clockwise, stop before the WC; other hinges on the side away from the as-built switch (Claude's choice); front-door stop off the mirror; wardrobe 160; bed group 25 north (centred between sockets); south picture: picture light 100 on a horizontal wall strip fed from the drywall (x < 822), ceiling spots and the plant removed; east painting +10; Sara light 15 +20 south, 16 over the desk, 17 on the south wall; intercom and laundry cover named. Rule `ArtS bar` added to `make_lights.py`; group artS relabelled.
- **New conflict C9:** the bed now blocks the balcony door (opens about 55°). Options in the furnishing notes, v18.
- C7 checked: the ensuite mirror (top 185) does not cover the outlet (centre 200).
- Critic subagent checked v18 (script `chk.py`, every door swing against every piece). Fixed: front-door stop was past the leaf tip (now 80 from the hinge, opens 82°); bathroom stop moved near the hinge; ensuite hinge reason; C9 option B named the wrong socket, option C (bed centred on the wall) added; draft row 4 (wardrobe light from the socket); lock preference taken out of public files. The two 3 cm stops moved after the OBJ export; the renders do not see them. New conflicts C10 (Sara double door vs table and chair) and C11 (laundry terrace door vs drying rack) listed, not changed.
- Bug found and fixed while building: the wall constants N/S/E/W mean "direction into the room from that wall", not compass directions; the door table now uses its own compass map.
- **Renders v18:** 97 renders (`S15_TAG=v18`, 1440×1080, 128 samples, `caffeinate` kept the Mac awake), mixed into 15 `compare-v18_*.jpg`, `luxmaps-v18.png`, `lux_table-v18.md`, `light-mixer-v18.html` (7.3 MB, checked in headless Chrome). Ambient lux vs v17: Sara desk 414 → 247 (one wall light over the desk instead of two), dining table 38 → 24 (the old ceiling spots spilled onto it), living room 40 → 34; the rest within ±5. v17 files kept until Zel has seen v18.

## 2026-11-26 (c): Zel's review of the v18 plan → v19
- **Zel's points:** 1a the bedroom balcony door is the west panel, not the middle (IMG_1956); 1b only the west leaf of Sara's south door opens (IMG_1962); 1c a "plant base" still showed in the plan; 3 Sara: desk lamp out, pinboard between the wall light and the desk, C side table instead of the side table (his photo), beanbag instead of the east chair; C9/C10 solved by 1a/1b; C11 rack 10 west and laundry views in the mixer.
- **v19** (`build_v19.py`): bedroom opening panel and west fixed panel swapped (x 348 ↔ 448), renamed; Sara south door: east sash removed; Sara desk lamp removed; memo board → pinboard over the desk centre, 91–151; side table Ø45 → C table of three oak boxes (50×32×62, x 668, y 1250); east tub chair → beanbag Ø75×65 (new model `Claude-tools/models/beanbag.obj`, packed as `v19/beanbag.obj`); drying rack x −10. Loads with `S15Tool.java check` (pieces 615, doorsWindows 33).
- **1c:** there was no plant left. The square was the as-built ceiling lamp by the terrace door (elevation 274, unlabelled because it is high). `plan_svg.py` now draws ceiling lamps and recessed spots as an amber ⊗, skips bare light sources, and draws the beanbag round.
- **Swing check** (`chk.py`): bedroom west panel hits only the rug; Sara west leaf clear of the west chair and the C table; laundry terrace door 1.7 cm clear of the rack.
- **Mixer:** views `25-laundry-from-door` and `26-laundry-from-terrace-door` (set `room`) added to `cams.txt` (both copies) and `groups.json`.

## 2026-11-26 (d): v19 published, faster pipeline, three light groups, day scene, v20
- **v19 published** (model + plan only, commit 1d350ce) on Zel's request; its full render (101) was stopped at 12 because Zel then changed the groups and views.
- **Zel's decisions:** A incremental re-renders; C three light groups (1 ambient with one switch + one dimmer, 2 ambient + all other lamps, 3 day on 15 May 13:00 with no lamps and all shutters open); D views: 19 kitchen-from-table and 20 living-south-wall → one "19 living from sofa corner", 16 renamed "living from kitchen corner", 22 hall-T-artwork → "22 hall from guest room" (south enough that the niche is half in view); the whole clean-up list. Later: TV shelf up-light behind a raised front lip, dimmer than the niche (→ v20).
- **v20** (`build_v20.py`): shelf lip 250×2×5 on the TV shelf's front edge; 12 sources `Shelf bar x:` (48 after splitting) aimed up, role `shelfup` 7.5 lm per 5 cm = 150 lm/m, set `tvshelf` in the ambient group. Plan `S15-v20-plan.*`.
- **Pipeline:**
  - `groups.json`: 3 groups with `members` (old lamp sets); lamp roles for mirror, terrace and desk lamps (they were never rendered before: now in the ceiling group); `day` (Zagreb-Stenjevec 45.81 N 15.89 E, 15 May 13:00 CEST, sun 95,000 lx, sky 15,000 lx); `rooms` boxes; `views` with area and rooms; one sheet layout and 4 presets for all views.
  - **North:** the SH3D compass has default Berlin values. The site plan (Mapa 1, p. 131, north arrow in the title block) shows the building's long side 25° off east–west: plan north points to bearing 25° (NNE). The building description (p. 44) agrees: long side NW–SE, entrance on the NE. Sun at 13:00: azimuth 184°, elevation 63°.
  - `s15_blender.py`: lamp sets mapped to groups; day group = Sun lamp + MULTIPLE_SCATTERING sky (sun_rotation 0 = +Y, 90° = +X, tested with a shadow), sky strength calibrated by a small top render (terrace floor median → 15,000 lx; 6,183 lx at strength 1 → 2.43); window glass passes shadow rays (Light Path mix), otherwise no sun gets in; persistent data on for later runs.
  - `rerender.py` + `render_version.sh`: incremental renders (views that see a changed room + the top view; the rest hard-linked from the previous version), state in `render/blender/out/state-vNN.json`. Dry run v19 → v20 finds only the living room changed: 5 views + top = 18 renders instead of 51 (this time all 51 ran, as there was no earlier render with the new groups).
  - `mix.py` / mixer: 3 groups, day with neutral white balance and its own exposure (median over views of night/day 90th percentile × 1.5), lux levels up to 5,000; `make_site.py` writes `index.html`.
- **Clean-up:** git rm v17 and v18 files, v14 method (`variants.json`, `compare.py`, `luxmap.py`), `cams-v13.txt`, `build_v12–17.py`, `run_render.sh`, duplicate `blender/cams.txt`, tracked `blender/lights.json` (now git-ignored with `__pycache__`). One camera list: `Claude-tools/cams.txt`. Raw v17–v19 renders, `.blend` files and OBJ folders → `~/.Trash/S15-raw-v17-v19-2026-11-26/` (1.5 GB). AGENTS.md: VM and Mac-shell notes replaced by the Mac-only setup; lighting workflow and publishing rewritten. `Claude-tools/README.md` rewritten.
- **v20 render:** 51 renders at 64 samples (Zel was away 20 min; 128 next time), about 28 s each.

## 2026-11-26 (e): v21 and two lighting-expert branches
- **Zel's points for v21:** a) desk ceiling spots out, picture light over the bicycle picture (ambient); b) day pictures burnt out (the eye adapts); c) laundry too white. Also: time v21 to see if the pipeline is faster; two expert critics (model Fable) on branches: one critiques v21, one designs from scratch in a sandbox.
- **v21** (`build_v21.py`): A05 track and spots removed; picture light 45 on an 18 cm arm over the bicycle picture (tube 241), sources `ArtD bar x:` → set `artD` in ambient; laundry cabinet and shelf oak; rule `Light: spot – laundry` → real GU10 role. `mix.py`: day exposure factor 1.5 → 0.7 and white balance `[1.05, 1, 0.9] / WB` (tested on v20 day renders: 0.7 looks natural, 0.4 grey).
- **rerender.py, finer state:** state keeps the lamp table, the set→group map and a hash of the rest; only changed data of an existing role or a set moving group forces a full render. Room elements are compared per room. `--keep-day` links the day renders for lights-only changes. `render_version.sh`: `FG=1` waits for Blender (chains).
- **Per-fixture lamp data:** lights named `XA:` / `XC:` (sets `xamb`, `xceil` → ambient, ceiling) carry `{lm= beam= k= r=}` in the name; `make_lights.py` writes it to `lights.json`, `s15_blender.py` uses it. `build_lightset.py` turns a fixture list (`id | action | room | type | x | y | z | lumens | beam | kelvin | aim | group | reason`) into fixtures and lights (types WALL_UPDOWN/UP/DOWN, DOWNLIGHT, CEILING_DIFFUSE, PENDANT, STRIP, PICTURE, FLOOR_LAMP, TABLE_LAMP, SPOT; `change` gives an existing `Light:` point a new lamp).
- **Expert 1 (critique of v21):** read the v21 plan, the draft, the v20 lux table and two sheets, `groups.json`. 10 critique points, 15 changes → `S15-Hrneticka-v21-lighting-expert.sh3d` (`build_v21_lighting_expert.py` + fixtures file). Notes: `Claude-vectors/S15-v21-lighting-expert-notes.md`.
- **Expert 2 (blank):** v21 stripped of Zel's lights (9 groups and 64 pieces/lights; kept: the `Light:` ceiling, spot, mirror and terrace points). Sandbox folder with `plan.png` and a generated `facts.md` (rooms, openings, points, switches and sockets, furniture, cameras; names cleaned of notes). The brief forbade opening anything else; it made 2 tool calls (the two files). 45 fixtures → `S15-Hrneticka-v21-lighting-expert-blank.sh3d`. Notes: `Claude-vectors/S15-v21-lighting-expert-blank-notes.md`.
- **Timing v21:** `render_version.sh v20 v21 64` from 18:56:16: 30 of 51 renders (21 linked from v20), Blender wall time 13 min 21 s; mix + site 7 s. v20 (51 renders, no links) took about 24 min. Per render about 26 s in both (v20 28 s): persistent data gave almost nothing, and 64 vs 128 samples hardly matters either, so the time per render is not in path tracing. Next suspects: CPU denoising and scene sync per render (check before the next speed-up). The gain is all from incremental renders.
- **v21 results:** desk (living) 34 → 58 lx in scene 1 (picture light), 233 → 97 in scene 2 (no desk spots); laundry scene 2 511 → 419 lx (GU10); day pictures natural at ×0.0234.
- **Bug found and fixed in `build_lightset.py`:** the first expert render showed the sofa darker (25 lx). Lampshades, pendant shades and strip profiles were solid boxes with the light source inside, so the light never got out. Shades are now four open sides; strip sources sit 2.5 cm outside the profile. Both branches were rebuilt. The affected expert renders were deleted and re-rendered (16), and the blank render was restarted.
- **Branch renders:** expert re-render 16 renders (19:26–19:32), blank 34 renders (19:32–19:49), both with `--keep-day` (day linked from v21; in the blank branch's day pictures Zel's fixture bodies are therefore still on the walls). Scene 1 medians: expert: worktop 279, sofa 43, hall 53, corridor 55 lx; blank: living 86, sofa 84, hall 200, corridor 38, bedroom 38, Sara desk 124, room 5 desk 68 lx; no ambient light in the laundry in either. The day exposure factor is computed per branch (night/day ratio), so day pictures differ slightly in brightness between branches: fix it to one value before comparing days.
- Pushed on Zel's request: d516eef (v21, expert branch, blank model/plan/notes), then the blank mixer.

## 2026-11-27: Zel's answers to the lighting-expert critique
- **Decided for the next version** (table in `S15-wall-light-points-DRAFT.md`, "Decided for the next version"): niche 200 lm/m; hall bar 300 lm/m; hall spots unchanged (as built); kitchen bar 900 lm/m; mirror border lights in both bathrooms; night lights = his Xiaomi motion lights; CRI ≥ 90 everywhere, ≥ 95 for picture lights; ambient lights all 2700 K, ceiling lights may be 3000 K; laundry wall light 10 and the terrace lamps off the ambient group, on their own switches.
- **Still open:** wall dimmer vs smart dimming (A/B/C); local switches at the beds. 2026-11-28: wide-beam GU10 (about 60°) at 175 decided for Sara 16 and room 5 13, 14 (row 11); Xiaomi night lights for now.
- Not built yet: the list waits for the next model version.

## 2026-11-28: dimming decided, v22 plan, prompt for a new session
- **Dimming:** Zel chose smart dimmers in the wall (draft row 12): Matter modules (for example Shelly) behind normal push-button switches, plain dimmable LEDARE GU10s and phase-dimmable drivers; PILSKOTT stays IKEA smart; one Matter app. Explained: a smart relay or dimmer sits in the switch box, is wired (no battery) and also on the network; IKEA sells no in-wall relay; newer IKEA remotes take AAA instead of CR2032.
- **v22 items from Zel:** i) bedroom wardrobe top up-light bar behind a raised east edge; ii) the 3dwarehouse up/down wall lights stand rotated 90° (bedroom 2, 3, Sara 15, room 5 12); iii) Sara wardrobe top up-light bar on the south edge; iv) Sara: 3 ambient lights (remove 17, move 15 to the bed's south end at about 103 from the south wall); v–vii) delete both expert variants and old files; viii) mixer usable on an iPhone 15 Plus in Chrome (dropdowns); ix) electrician files in Croatian with a two-colour route schematic; x) room 5: one desk light centred over the desk instead of 13, 14. Recorded as draft rows 13–17.
- **Found:** the room 5 single desk light (east wall, y 1265, 175) collides with the Gnijezdo print 45×90 at 115–205: options A/B/C in row 17, for Zel.
- **Prompt for the next session:** `Claude-vectors/S15-v22-session-prompt.md` (plan in 6 steps, facts, questions for Zel). Nothing built or rendered; nothing pushed.
- **Later the same day:** Zel removed the Gnijezdo print 45×90 from room 5 altogether, so the single desk light has a clear wall (row 17, prompt updated).

## 2026-11-28 (b): v22 session (prompt `Claude-vectors/Hrneticka-v22-session-prompt.md`)
- **Zel's answers:** A wired push buttons at the beds; four ambient dimmers (A living + kitchen + hall + corridor, B bedroom, C Sara, D guest room); rename "S15" → "Hrneticka" everywhere, the GitHub repo included (people confused flat S15 with version 15).
- **Clean-up:** `git rm` of both expert variants (models, build script, notes, fixtures, plans, sheets, mixers, lux tables), v19, v20 (models, plans, sheets) and `build_v18–20.py`. Raw files (v20 and expert `.npy`, `.blend`, state, lumens, logs, `obj20`, both expert OBJ folders, expert Home XMLs) → `~/.Trash/S15-cleanup-v22-2026-11-28/` (1.2 GB); the v21 renders hard-linked to v20 keep their data. Kept with a reason: `lights_off.py`, `run_render_mac.sh` (SH3D previews), `nano_banana.py` (mood images), `overlay_architect.py`, `electrical_grid.py` (positions, wall materials), `build_lightset.py`. `make_site.py`: the alternative-designs block stays generic and finds no files now.
- **Render speed (time-box):** 1 sample 4 s, 64 samples 30 s, 256 samples 134 s; denoiser off and noise threshold 0.03 change nothing; CPU 176 s, so the Metal GPU is used. The time is path tracing; the old note "independent of samples" was wrong. Table in `Claude-tools/README.md`. No cheap fix taken (32 samples would halve it; noise not checked).
- **Rename:** `Hrneticka-v21/v22.sh3d`, `Claude-vectors/Hrneticka-*` (spec, furnishing notes, draft, critique, plans, session prompt); titles in the site, README, mixer, sheets, plan and the docs. Code names (`S15Tool.java`, `s15_blender.py`, `S15_TAG`, `S15 done`) stay. Repo and local folder not renamed yet (at the next push, on Zel's word). `make_site.py` has `REPO` for that.
- **v22** (`build_v22.py`): draft rows 5, 9, 11, 13–17 in the model, rows 1, 2, 4, 8 as lamp data (`groups.json`: profile 10, bar 45 at 2700 K, new hbar 15, puck 2700 K, new gu10wide 345 lm 60°, topup 15, mirrorbar), `make_lights.py` rules `AmbW down`, `AmbL`, `Top bar`, `Mirror bar` and lamp data `{lm= …}` in any light name. The wall-light model has its base plate at the model's front: east wall 3π/2, west wall π/2, sources at the cylinder centre (checked in the bedroom render: base on the wall). Sara 15 at y 1250 (not 1245) to clear the end of the wall shelf. Bathroom mirror 55×95 is new (there was none). Loads with `S15Tool.java check` (pieces 666). Plan `Claude-vectors/Hrneticka-v22-plan.*`. Draft tables updated (fixed lights 2, 3, 10–17, 19, 20, 21, M1, M2, K; switching and dimming; open points).
- **Day exposure:** `DAYK = 0.0234` fixed in `mix.py` (the v21 value).
- **Mixer on a phone:** under 700 px the picture comes first with Scene and View dropdowns (44 px, 16 px font), compact group rows with short labels, `dvh`. Checked in the built-in browser at 430×740 (no horizontal scroll, picture ends at 388 px) and with headless Chrome at 1500×1100 (desktop unchanged).
- **Electrician files** (`electrician.py`): `Claude-vectors/Hrneticka-elektricar-v22.md/.html/.pdf` (Popis izvoda, one table per room, 34 rows) and `Hrneticka-elektricar-v22-shema.svg/.png/.pdf` (plan with assumed ceiling routes from the nearest ceiling point, wall drops blue GK / red AB / purple to check; 22 wall elevations on 4 pages) plus `-zidovi.png`. Wall materials from the architect plan: hatched = AB, labelled GK10/GK12 = drywall; unlabelled 10 cm partitions marked "provjeriti". The electrical plan shows no cable routes, so every route is "pretpostavljeno". 5 points "NE BUŠITI": 5, 9, 8, 18, T.
- `.claude/launch.json` (local preview servers) added; `.claude/` is git-ignored.
- **Render v22:** `render_version.sh v21 v22 64 --full` (lamp data of existing roles changed, so full anyway): 51 renders, 15:44–16:11, about 30 s each. `mix.py` → 16 `compare-v22_*.jpg`, `luxmaps-v22.png`, `lux_table-v22.md`, `light-mixer-v22.html` (4.1 MB); `make_site.py v22`, all links present; site and mixer checked at 430×740 (no "S15" in the page text, no horizontal scroll).
- **Lux, scene 1 (ambient 100 %), v21 → v22:** kitchen worktop 178 → 253, bedroom 57 → 77, hall 90 → 54, corridor 108 → 60, Sara 75 → 64, Sara desk 248 → 448 (60° beam puts more of its light on the desk), room 5 56 (was 94), room 5 desk 200 → 110 (one light instead of two), laundry 65 → 1 (light 10 on its own switch). Living room within ±5.
- **Not done:** nothing committed or pushed; repo and local folder not renamed; v21 files kept until Zel has seen v22.
- **Open for Zel:** wall material of the unlabelled partitions (bedroom W and S, hall N at the T, hall niche, corridor niche, room 5 E and door wall, Sara W, bathroom E, laundry W); real sizes of the bicycle and Canadair pictures (releases 5 and 9); the bathroom mirror outlet (M2: is there one?); new repo name.
- **Pushed and renamed** (Zel, 2026-11-28): repo `ZSvedic/S15-flat` → `ZSvedic/Hrneticka-flat`, site now `https://zsvedic.github.io/Hrneticka-flat/` (`REPO` in `make_site.py`, README, AGENTS.md). Local folder not renamed.

## 2026-11-28 (c): v23, fixed mixer URL, per-group re-renders
- **Zel asked:** delete the v21 files; a) bedroom light 1 from the north concrete wall to the west drywall (to the ensuite); b) room 5 desk light higher or wide-beam, like Sara's?; c) laundry light 10 in the ambient group for the renders (own switch in the flat); d) bedroom view from the bed, north side, reading position; e) Sara view from the south door; re-render only what changed. Later: one fixed mixer URL with the version at the top; `rerender.py` per group.
- **Deleted (v21):** `Hrneticka-v21.sh3d`, `Claude-vectors/Hrneticka-v21-plan.*`, `Renders/blender-lighting/*-v21*`, `Claude-tools/build_v21.py` (git rm); raw `render/blender/*/…-v21*`, `obj21`, `Home-v21.xml`, `s15-v21.blend`, v21 state/log.
- **v23** (`build_v23.py`): A01 → west wall x 239.4, y 343 (37 from the NW corner and from the ensuite door frame), 205 high, bracket 3×4. A13: it already matched Sara 16 (175, wide-beam 60°); the room 5 desk is 160×75 (Sara 120×50), so it went up 25 to centre 200. `groups.json`: `laundrywall` ceiling → ambient (labels say it keeps its own switch). Views `27-bedroom-from-bed` (570, 420, eyes 120, looking west) and `28-sara-from-south-door` (694, 1336, looking north) in `cams.txt` and `groups.json`. Loads with `S15Tool.java check` (pieces 666). Plan `Hrneticka-v23-plan.*`; electrician files `Hrneticka-elektricar-v23.*` (point 1 now W wall, GK; point 13 at 200); draft table rows 1, 10, 13.
- **Mixer URL fixed (Zel):** `mix.py` writes the main mixer as `Renders/blender-lighting/light-mixer.html` (branch tags keep `light-mixer-<tag>.html`); title and tab show "Hrnetička lighting – v23"; on a phone the title sits above the Scene/View selects. `make_site.py` links the fixed name. `light-mixer-v22.html` stays until Zel has seen v23.
- **Render v23:** `render_version.sh v22 v23 64`, old rules: 14 stale views + top, 45 renders (12 linked). Why so many: a stale view re-rendered all 3 groups, the 20 cm room margin put A01 into the ensuite and A13 into Sara, and the hall views see the changed rooms.
- **`rerender.py` per group** (after this render): a changed light → only its own group in the views that see its room; a piece, door or room → all groups; a small piece (≤ 20 cm: lamp body, bracket) moved with its lights adds no group (other groups may show it at the old place until `--full`); lamp data or a set moved to another group → those groups where those lamps are; room margin 20 → 8 cm. `make_lights.py` now exposes `classify()`. Dry run v22 → v23: 24 renders instead of 45.
- **Lux, scene 1, v22 → v23:** room 5 desk 110 → 205, laundry 1 → 60, corridor 60 → 71, bedroom 77 → 78; others within ±1.
- **Checked:** sheets 25, 27, 28; mixer at 430×740 and desktop (new views listed, v23 at the top); `make_site.py v23` all links present.
- **Not done:** nothing committed or pushed (the public mixer link changes to `…/Renders/blender-lighting/light-mixer.html` on the next push); v22 files kept until Zel has seen v23. The v22 electrician `-shema.png` and `-zidovi.png` were already missing from the working tree at the start of this session (not deleted by Claude); they go with the v22 clean-up anyway.
- **Local folder rename** `S15-flat` → `Hrneticka-flat`: safe once this session is closed (no Blender running). Then remake the Drive link `Interior-design` and rename `~/.claude/projects/-Users-zsvedic-LOCAL-CODE-2026-S15-flat` to keep the Claude history; scripts use relative paths.
- **v22 deleted** (Zel, 2026-11-28): `Hrneticka-v22.sh3d`, `Claude-vectors/Hrneticka-v22-plan.*`, `Hrneticka-elektricar-v22*`, `Hrneticka-v22-session-prompt.md`, `Renders/blender-lighting/*-v22*` (incl. `light-mixer-v22.html`) via git rm; raw v22 renders, `obj22`, `Home-v22.xml`, `s15-v22.blend`, v22 state/log. Kept: `build_v22.py` (the last two build scripts stay). v23 raw renders are intact (hard links).

## 2026-11-29: smart-home decisions, v24 (desk lights back to an earlier version)
- **Zel decided the smart home** and asked to record it and update everything it affects; plan shown first, Zel said go ahead (revert option A: as before, 175 and LEDARE 36°; the new conflict kept as an open point).
- **New document `Claude-vectors/Hrneticka-smart-home.md`:** decisions; known facts; board +RS2 circuits (Mapa III p. 62, circuit numbers per point on p. 56: F1 living + kitchen lighting, F2 hall + rooms, F3 bathrooms, F14 worktop, F15 living, F16 Sara + guest room, F17 bedroom, F18 washer); open points 1–7 from Zel plus 8 (wall lights: smart GU10 vs plain LEDARE + module per light; the 2026-11-28 wired dimmers no longer reach socket-fed lights) and 9 (no single-AA remote found on the web; RODRET 1× AAA, kinetic, keep looking); switch positions with module mode; per-room tables (light, feed, protocol, control, scenes S1–S3); device list with quantities and dependencies; before → after.
- **Web check (2026-11-29):** Shelly Mini Gen4 29×34×16, 2PM Gen4 37×42×16, Dimmer Gen4 38.5×43.5×17 (no neutral needed, bypass under 20 W), i4 Gen4 4 inputs (size not found); Gen4 = Matter or Zigbee, one at a time; HA Green has no radio; ZBT-2 Zigbee or Thread, one at a time; IKEA remotes AAA.
- **Interpretation (tell Zel):** "corridor" for the hub = the corridor to the rooms (central); "exit corridor" for the master switch = the entrance hall; MS proposed at the existing hall switch under the board (220 from the front door). Shutter switches R1–R7 = as-built switch positions where the plan draws a shutter switch; the plan has 14 shutter outlets on F1/F2 and one more shutter switch at the laundry terrace door (not in the photos).
- **v24** (`build_v24.py`): Sara A16 over the desk (60°) → A16 y 1128.7 and new A17 y 1218.7 (45 either side of the desk centre, 175, AmbA down = LEDARE 36°), as in v17; pinboard renamed. Room 5 A13 y 1265 at 200 (60°) → y 1203 at 175 (36°), as in v21; A14 not restored. Loads with `S15Tool.java check` (pieces 670). Plan `Hrneticka-v24-plan.*`.
- **`electrician.py` v24:** points carry a feed socket (`SOCK`: as-built sockets with plan circuits) instead of a ceiling route; elevations draw socket → lower zone → up; plan draws the feed in green; new codes MS, HB, KU1, KU2, HUB (wait), R1–R7; DA–DD and S10 = module boxes; L1–L3 dropped (smart PILSKOTT, plain sockets). 44 points, 6 wait. Files `Hrneticka-elektricar-v24.*`.
- **Render v24:** `render_version.sh v23 v24 64`: 6 ambient renders (11, 14, 18, 22, 28, top), the rest linked. Mixed, `make_site.py v24`. Lux scene 1, v23 → v24: Sara 63 → 107, Sara desk 449 → 450, room 5 60 → 67, **room 5 desk 205 → 64** (one light at the north end of the 160 desk), corridor 71 → 75; others ±1. Day pictures still show the v23 lamp bodies (small-piece rule in `rerender.py`).
- **Updated:** draft (rows 13, 14, 16, 17; switching section and row 12 marked superseded), furnishing notes v24, AGENTS.md (state, smart home, board fact, folder map), README.
- **Not done:** v23 files kept until Zel has seen v24 (to delete then: `Hrneticka-v23.sh3d`, `Claude-vectors/Hrneticka-v23-plan.*`, `Hrneticka-elektricar-v23*`, `Renders/blender-lighting/*-v23*`, raw v23 renders). Open points 1–9 are Zel's.

## 2026-11-29 (b): v23 files deleted
- Zel approved ("Yes, delete v23"). `git rm`: `Hrneticka-v23.sh3d`, `Claude-vectors/Hrneticka-v23-plan.*`, `Claude-vectors/Hrneticka-elektricar-v23*` (md, html, pdf, shema svg/png/pdf, zidovi png), `Renders/blender-lighting/compare-v23_*.jpg` (18), `luxmaps-v23.png`, `lux_table-v23.md` (29 files). Raw renders removed from `render/` (`obj23/`, `Home-v23.xml`, `*-v23.npy`, state, log, blend, lumens); the v24 renders that were hard links stay valid. `build_v23.py` kept (build scripts stay, as with v22).
- AGENTS.md: v23 note and `render/` row updated.

## 2026-11-29 (c): v25 – guest room, bathroom vanities and mirrors, compact mixer, full render
- **Asked (Zel):** i full render (day pictures); ii "room 5" → "guest room"; iii guest-room east light halfway between the desk and the open door; iv west light straight across; v–vii mixer: prev/next by keys and swipe, side panel folded into the top bar (no presets, no lamp lists, dropdowns 100/75/50/25/off, no long texts), collapsible top bar; viii bathroom ambient = square mirrors with LED border; ix oval vessel basins (black outside, white inside) on floating vanities, ensuite 2, guest bathroom 1 bigger; x clean the project. Zel chose the A options (one 160 vanity, black).
- **v25** (`build_v25.py`): 21 names "room 5" → "guest room"; A13 y 1203 → 1166 (175); west light (A12, shielded) y 1175 → 1166, raised 26.4 to centre 175. Bathrooms: 3 catalogue washbasins and 2 mirrors out; vanities 160×46×45 (ensuite, top 78) and 90×46×45 (guest bathroom, y 845–935), black; vessel basins 50×35×14 ×2 and 60×40×14 from own models `v25/basin_out.obj` + `basin_in.obj` (`Claude-tools/models/make_basin.py`, superellipse n 2.6); tall mixers as boxes; mirrors 70×70 (135–205): ensuite x 92 and 172, guest bathroom y 895; 12 border sources per mirror at 20.83 lm (4 points each, 1,000 lm per mirror, as Zel's row 5), 2700 K. Loads with `S15Tool.java check` (pieces 686).
- **Pipeline:** `make_lights.py` "Mirror bar" → set `mirrorbar`, in the ambient group (`groups.json`); room key `room5` → `guest`; view `18-room5-desk-wall` → `18-guest-room-desk-wall`; new views 29 ensuite vanity (90, 505, looking north; the first camera at 205, 580 saw only the open door leaf, re-rendered alone) and 30 guest-bathroom vanity; mirrors list updated; lux zones renamed, plus the two vanities.
- **Render:** `render_version.sh v24 v25 64 --full`: 63 renders, about 35 min; then view 29 again (3 renders). Day pictures now show the v24/v25 lamp bodies in the right places. Lux scene 1, v24 → v25: guest room 67 → 71, **guest-room desk 64 → 47** (the light is now 19 north of the desk), ensuite vanity 199, guest bathroom vanity 123 (new: mirrors are ambient); others ±2.
- **Mixer** (`mixer_template.html`): side panel removed; one sticky top bar with View dropdown, ‹ ›, a dropdown per group (Ambient 100 % at start, Ceiling and Day off), Exposure; ▴ collapses to the dropdowns (remembered in localStorage); ← → keys and swipe; picture fits under the bar; URL hash follows the view. Checked in the browser pane on v24 data at 800×600 and 375×812 (keys, swipe by touch events, collapse).
- **Electrician v25:** 12 and 13 at y 1166; new M1b (second ensuite mirror; waits, smart-home open point 10); M2 note; room labels "Gostinjska soba"; east-wall points of the guest room now measured from the real NE corner (y 1071, room key `guestE`): 13 = 95 from the corner (the v24 list measured 13 from Sara's door, which is not visible from the guest room). 45 points, 7 wait.
- **Docs:** smart-home (v25 note, open point 10, tables, v25 change table), draft rows 12, 13, M1, M1b, M2; furnishing notes v25; AGENTS.md (state, local folder name, mixer layout); README; `.claude/launch.json` (local, ignored) points to the renamed folder.
- **Not done:** clean-up (x) waits for Zel's OK on the list; v24 files stay until Zel has seen v25. The mirror border lights are invisible sources (known limit), so the mirrors show only the room.

## 2026-11-29 (d): neutral at the switch boxes; clean-up
- **Question (Zel):** does the electrical project say whether the switch boxes have a neutral (his brother: Shelly needs one)? **Answer:** no. Mapa III p. 22: single P conductors in plastic conduits, neutral and PE "to every consumer", switches at 1.2 m (ordinary and two-gang in rooms, two-way in the hall); plan p. 56 shows symbols only, no conductor counts. Usual practice: no neutral in the switch box. Recorded in smart-home open point 4, with the site check (open one box per room) and the fix (pull a blue 1.5 mm² neutral through the conduit).
- **Clean-up (Zel: "yes, run the cleanup list"):** `git rm` `Claude-tools/lights_off.py`, `build_lightset.py`, `build_v22.py`, `build_v23.py`, `Claude-vectors/Hrneticka-v15-critique.md` and all v24 files (model, plan, electrician files, 18 sheets, lux map and table); READMEs, `make_lights.py` comment and AGENTS.md updated. Light-points draft: the switched-socket section became "Sockets for the floor and table lamps" (L4 still new), the switching section is a pointer to the smart-home doc, decided rows 11, 12, 17 and three open-point lines removed. Local: raw v24 renders, `obj24`, `Home-v24.xml`, v24 blend/state/log removed; `render/` holds v25 (589 MB). Drive shortcut `Interior-design` now points to `~/LOCAL/CODE-2026/Hrneticka-flat` (it pointed to the old `S15-flat`).
- **Next (Zel):** shopping for light fixtures, switches and smart-home devices; Zel removes other files by hand meanwhile.

## 2026-11-29 (e): shopping list draft 1; reorg proposal
- **Shopping list (Zel: "start the shopping list"):** `Claude-vectors/Hrneticka-shopping-list.md`, from smart-home section 6 and the light-points draft, prices from two web-research agents (IKEA hr, Art Rasvjeta, Conrad via nabava.net, Domadoo, alternate.de). About 3,260 € in 9 sections. Findings: KAJPLATS GU10 is the only smart GU10 with CRI 90 (575 lm, 7.99 €, Matter over Thread, beam not published); IKEA's current smart range is Thread, so proposal: DIRIGERA for IKEA parts, one ZBT-2 for Zigbee (open point 6 note); i4 Gen4 needs a neutral, only 1L/2L/Dimmer Gen4 work without; no single-AA remote (confirmed); no Gen4 Shutter (2PM in cover mode); not found: warm hardwired 70×70 LED mirror, 100 cm picture light, CRI ≥ 95 picture lights, a wide shielded up/down bedside light (Explore Long is down only). Site photo IMG_1958: the hall switch has no cover plate yet (white rocker, black carrier), so the push-button range is still open.
- **Reorg (Zel's idea, dictated):** proposal `REORG-PROPOSAL.md` (modules 01-building … 09-mixer, renders only on request, mixer loads a data file, electrician 7 → 2 files, plan PNG only, per-module README and journal). Waiting for Zel's OK; nothing moved.

## 2026-11-29 (f): reorg into modules (Zel: "Yes, A numbered")
- The repo is now split into `01-building` … `09-mixer`, each with a README and its own `journal.md`; this file became `journal-archive.md`. Details in each module's journal; rules in the new, shorter `AGENTS.md`. `REORG-PROPOSAL.md` deleted (done).

## 03-design version log (moved from furnishing-notes.md, 2026-11-30)

Copied unchanged from `03-design/furnishing-notes.md` (v8–v25); only the headings are one level lower. The current state is in `03-design/design.md`. Zel's first brief (`interior-spec.md`, 2026-10-19) follows at the end.

### Hrnetička: furnishing notes (v8 onwards)

Written 2026-10-20. v8 is built on `S15-Hrneticka-v3.sh3d` and follows `Zel-sketch-v1.jpeg`:
- dining without an island;
- standard furniture sizes, not specific products;
- your pictures and decor taken from the old flat model `GIK-Kotarnica.sh3d`.

### Files
- `S15-Hrneticka-v9.sh3d`: the current model (v8 plus finishes, toggles, glass balustrade and Sara's terrace door). `S15-Hrneticka-v8.sh3d` is kept for comparison.
  - It loads in Sweet Home 3D's own reader (`HomeFileRecorder.readHome`).
  - The ZIP holds `Home.xml` only.
- Top views with clearances in cm:
  - `S15-v9-top-full.png`, `S15-v9-top-living.png`, `S15-v9-top-rooms.png`, `S15-v9-top-terrace.png`.
  - Green means the clearance meets the rule; red means it is below.
  - Purple dashed lines are door swings. Blue dashed lines are the sails and the opened sofa bed.
- `S15-renders-v9/`: 15 3D views. Views 00–07 are high quality; 08–14 are quick renders, so they look grainy.
  - Colours come out paler than the real materials.
  - Trees, lamps and cushions are generic catalog models.

### Layout (from the sketch), standard sizes in cm

#### Kitchen
- **Layout:** L-shape with the hob on the north run. Sink and dishwasher are on the west run, with two tall units (oven + microwave, fridge) at the hallway end.
- **Colours:** grey base units, cream wall and tall units, oak worktop and oak backsplash, as in your current kitchen.

#### Dining
- Table 200×100 with 7 chairs: 3 + 3 along the sides and 1 at the east end.
- Two pendants hang 75 cm above the table.

#### Desk
- Desk 150×75, perpendicular to the north wall, just east of the kitchen window.
- The ergonomic chair is on its west side.
- On the desk: monitor, laptop, desk lamp.

#### TV wall
- TV 85" (centre about x 1292, as before) on a 240 TV unit.
- Your two speakers stand on the unit.
- Your wooden wall panel is behind the TV.

#### Sofa
- Corner sofa 300×230, long leg along the south wall, short leg along the east wall.
- Oval coffee table 120×70 and a 260×200 rug.
- Cushions, a side table with a lamp, and a wall shelf with books, vase and a trailing plant above the east leg.
- Floor lamp in the north-east corner.

#### Master bedroom
- **Bed:** 160×200, headboard on the east wall, with two nightstands and your two wall lights.
- **Wardrobe:** 180×65 with sliding doors, 5 cm south of the ensuite door.
- **Pictures:**
  - your two Desenio prints above the bed;
  - a 60×80 print on the south wall.
- **Also:** a 200×280 rug and a plant.
- **Balcony door:** the north window is now a 182×220 door to the balcony.

#### Ensuite
- Walk-in shower 160×80 instead of the bath (as in the sketch).
- Mirror over the two basins.

#### Hallway
- Made-to-measure built-in wardrobe in the 181×56 niche.
- Shoe bench 120×32, with 4 black hooks above it.
- Your NISSEDAL full-length mirror.
- A 100×70 picture you see from the front door.
- A runner and 2 photo frames in the corridor.

#### Laundry
- From west to east: heat pump, washer, dryer, tall cabinet.
- Shelf over the machines, ceiling drying rack, and laundry basket.

#### Room 5
- **Furniture:** wardrobe 200×60 on the north wall, sofa bed 195×95 on the west wall (opens to 140×200), and desk 140×70 on the east wall.
- **On the desk:** monitor, laptop and lamp.
- **Pictures:** your Gnijezdo shelf print and a 70×100 picture above the sofa bed.
- **Also:** a guest reading light.

#### Sara's room
- **Furniture:** bed 90×200 along the west wall, wardrobe 150×60 on the north wall, and desk 120×50 on the east wall.
- **South window:** two corner tub chairs (56×56) with a Ø45 side table and lamp.
- **Pictures:** her old poster and memo board, with a shelf above the poster.
- **Also:** cushions and a reading light.

#### Terrace
- **Along the house:**
  - BBQ by the house wall;
  - outdoor sink between the laundry door and Sara's door (water from the laundry);
  - two wall lanterns.
- **Dining:** table 180×90 for 5, with 2 + 2 chairs and 1 at the end.
- **Lounge:** outdoor sofa 220×100 with cushions, oval table, a lounge chair and a sunbed on a 200×300 rug.
- **Storage:** cushion box 130×50 in the south strip.
- **Plants:** 5 trees in 60×60 planters.
- **Shade:** two triangular sails on a diagonal roller beam (house corner to house corner) plus one post. The sails stay clear of the BBQ corner.

#### North balcony
- Bar-height bistro table Ø60 with 2 bar stools. A seated person can't see Sljeme over the 1.2 m parapet.
- Sunbed, two olive trees, and a wall lantern.

### Switching options in Sweet Home 3D (update 2026-10-20)
Sweet Home 3D has no option picker. Instead, each option is a furniture group, and the furniture list has a **Visible** column: tick or untick the group's checkbox there. The plan, the 3D view and photo renders all follow it.

| Group in the furniture list | Default |
|---|---|
| TERRACE FLOOR A – wood decking | on |
| TERRACE FLOOR B – tiles 60×60 | off |
| TERRACE FLOOR C – artificial grass | off |
| SHADE – sails extended | on |
| SHADE – sails rolled up on the beam | off |

- **Floors:** keep exactly one floor group on. Each floor group covers the terrace and the balcony together. With all three off you see bare screed.
- **Sails:** to roll them up, turn "sails extended" off and "sails rolled up" on.
- **Renders:** `S15-renders-v8/` has the terrace with the tiles and rolled-up sails, and with grass (11–14).

### Finishes (palette from your current flat, GIK-Kotarnica)
- **Base walls:** warm off-white #F0EFE6, your current wall colour. Outside walls are a light render colour #E6E1D8.
- **Ceilings:** #F7F6F2.
- **Floors:**
  - Your Pozga Arctic oak parquet in every living space and bedroom.
  - Grey ceramic tiles in both bathrooms and the laundry.
- **Accent walls** (thin paint or wallpaper layers named "Accent wall – …"):
  - **TV wall:** your plum-grey #5C5860, so the oak TV unit and wooden panel stand out.
  - **Bed wall in the master bedroom:** your teal-grey feather wallpaper "373733", which goes with the two Desenio prints.
  - **Sara's bed wall:** dusty rose #D9B8B2. I didn't reuse the flamingo wallpaper because it is a child's pattern; she is 17.
  - **Room 5 sofa-bed wall:** your blue #6D91B0.
- **Bathroom walls** (220 high):
  - Ensuite: white marble.
  - Second bathroom: grey ceramic tiles.
- **Furniture materials:**
  - Your oak texture on all oak pieces.
  - Your beige fabric on the living-room sofa.
  - Bleached wood on the dining chairs.
  - Your old argentum rug under the coffee table.
  - Your old IKEA VINDERÖD rug in Sara's room.
  - All new surfaces are matte.
- **Kitchen:** grey base units, cream upper units, oak worktop and backsplash.
- **Sara's south opening:** now a 161×220 double terrace door opening inward, as in your sketch, replacing the developer's window.
  - The side table stays centred between the chairs, as in the sketch; move it aside to use the door.
  - The cushion box moved to the south end of the outdoor sofa, so it doesn't block the door from outside.
- **Terrace balustrade:** glass panels, 110 high. The north balcony keeps a solid 1.2 m parapet.
- **Curtains:** removed. The sofa still stands 24 cm off the terrace glass, as in your sketch.

### Changes after the review subagent (acting on your sketch, spec and rules)
- **Doors and windows:**
  - Added the bedroom → balcony door, and moved the bed 10 cm south so the door leaves swing clear.
  - Desk chair moved out of the north window's swing.
- **Clashes fixed:**
  - Sara's poster lowered under her shelf; corner chairs made smaller so they don't poke into the walls or the bed.
  - Cushion box moved where it can be opened.
- **Sizes:**
  - Tall kitchen units made 240 high, to line up with the wall cabinets.
  - Hallway bench made shallower (corridor 73 cm).
  - Sara's desk made 120 wide.
- **Pendants:** lowered to 75 cm above the table.
- **Decor added:** cushions, lamps, kitchen accessories, and pictures in the hallway, bedroom and room 5.

### Still to check (only you or the builder can confirm)
1. **Bedroom door:** if it is hinged on the west side, its open leaf rests against the wardrobe. The plan assumes the east side.
2. **Sara's terrace door:** if it is hinged at the north end, the open leaf blocks the wardrobe. The plan assumes the south end.
3. **Terrace sliding door:** the sofa's south leg covers its east 147 cm. The free opening is 155 cm, which is fine if the west panel is the one that slides.
4. **Room 5:** on guest nights the desk chair has to move when the bed is open.
5. **Sails:** retract the north-west sail while grilling. Mounting on the building likely needs co-owner approval.

### v10 (2026-10-20)
`S15-Hrneticka-v10.sh3d` = v9 plus:
- **Corner sofa:** one continuous L-shaped sofa, 300×230, instead of two couches pushed together.
  - Shared corner seat, one backrest around both legs, an arm at each end.
  - It is a single group in the furniture list.
- **Ensuite:** walk-in shower 160×80.
  - Glass panel 100×200 on the north side, walk-in opening at the east end.
  - Mixer, riser and rain head on the west wall.
- **Sara's room:** the lamp on the side table is gone.
- **Desk lamps:** Sara's and room 5's desk lamps are turned so they stay on the desk instead of poking into the wall.

The renders in `S15-renders-v9/` show v9. The sofa, shower and lamp changes are not in them.

### v12 (2026-10-21): v10 + shell fixes confirmed by Zel
`Interior-design/S15-Hrneticka-v12.sh3d`, plan `Claude-vectors/S15-v12-plan.svg/.png`, built by `Claude-tools/build_v12.py`.
Sources, in trust order: site photos with measurements > architect plan (`private/building-docs/S15-architect-plan.pdf`) > old files.

| Item | v10 → v12 | Evidence |
|---|---|---|
| Ceiling | 260 → 280 | plan section; shutter boxes above openings |
| Living → terrace sliding door | 302×220 at floor → 300×240 on 20 threshold | plan; photos IMG_2011, IMG_2012 (width not measured) |
| Laundry and Sara east doors | 73×220 / 80×220 → 80×240 on 20 threshold | plan; IMG_2026, IMG_2030, IMG_1962 |
| Sara south | 161×220 door → 160×250 double door, sill 10 | plan; IMG_1962, IMG_2032 |
| Windows living N, living E, room 5 | 202/221/158 × 134, sill 87 → 200/220/160 × 170, sill 90 | plan; IMG_1960, IMG_2024, IMG_2035 |
| Bedroom north | 182×220 door → 300×245 three-panel window, sill 15, middle opens | plan; IMG_1956, IMG_2020 |
| Hallway → living | open, full height → open, header strip from 210 up | IMG_2019, IMG_2025 |
| Bedroom south wall | – → ventilation shaft box 66×20 by the door | plan; IMG_2007, IMG_2008 |
| Bathroom 2 | door east wall, basin north → door north wall (70), basin east, WC west, pipe box by bath | plan; IMG_1958, IMG_2019, IMG_2014, IMG_2022 |
| Ensuite | – → tiled WC ledge 115 high | IMG_2021 |
| Bathroom tiles | white marble / grey 220 high → beige stone-look floor to ceiling | IMG_2014, IMG_2015, IMG_2021 |
| Terrace + balcony floor | ±0 → +16 (all outdoor furniture raised) | plan +9.16 vs +9.00; IMG_2026 |
| Balcony parapet | 120 → 100 above tiles; bar table + stools → table + 2 chairs | IMG_2005 (tape) |
| Terrace railing | glass 110 → 60 upstand + glass, top 117 | IMG_2010 (tape), IMG_2027 |
| Fixtures | tiles shown by default; tap; 2 wall lights (living facade, east facade) | IMG_2026, IMG_2029 |

Hallway items moved because of the bathroom door: shoe bench and hooks to the north wall, 100×70 picture to the west end; distribution board + media box added beside the bathroom door.

### v13 (2026-11-18): v12 + shell per architect plan + lights
`Interior-design/S15-Hrneticka-v13.sh3d`, plan `Claude-vectors/S15-v13-plan.svg/.png`, built by `Claude-tools/build_v13.py`. Confirmed by Zel on 2026-11-18.

#### Shell
| Item | v12 → v13 | Evidence |
|---|---|---|
| Living → terrace door | wall hole 132×210 → 300×240 (stale `widthInPlan`/`heightInPlan` removed); door stays two-panel | Home.xml; IMG_2026, IMG_2029; IMG_2011/2012 tape (east edge about 166 from east wall, plan 169) |
| Sara south door | wall hole 132 wide → 160; centre x 728 → 734 | Home.xml; plan 107 / 160 / 8 |
| Room 5 window | centre x 371 → 378 | plan 73 / 160 / 79 |
| Front door | 100×208 → 105×215 | plan |
| Bedroom, Sara, room 5 doors | 85×208 → 80×210, positions per plan | plan |
| Ensuite, bathroom, laundry doors | height 208 → 210, positions per plan | plan |
| Hallway → living passage | 112 wide with header → north stub 10, opening 82×210, south stub 22 | IMG_2019, IMG_2025 (estimate ±5); plan 16 + 90 + 8 |
| Corridor west wall | solid → open niche 60 wide × 33 deep, full height (replaces the bathroom pipe-box piece; the box is now walls) | IMG_2017, IMG_1961, IMG_2015; plan shows a closed 28×65 shaft |
| Living SE corner | – → pipe box 14×20 | IMG_2011; plan 23×21 |
| Laundry NW corner | – → shaft box 22×46; heat pump moved 22 east, laundry basket to the south wall | plan only |
| Wardrobe niche | – → shaft box 29×28 in the NW corner; wardrobe 181 → 152 | plan only |
| Walls | all re-snapped to plan (anchor: living NE inner corner); partitions 11.8 → 10 (12.5 for bathroom north wall and laundry/Sara wall) | vector overlay, `overlay_architect.py` |
| Room sizes | Sara N–S 394 → 386; laundry N–S 161 → 166; living E–W 854 → 851; bathroom 201×225 → 200×223; corridor 101 → 102 | plan dimension chains |
| Terrace upstand inner faces | west 645 → 654, east 1409 → 1402 (46.8 → 46.0 m²) | plan (46.16 m²) |
| Balcony west parapet inner face | 15 → 21 (18.86 → 18.73 m²) | plan (18.72 m²) |

Model room areas now: living 39.84 (plan 39.77), bedroom 12.74 (12.63), ensuite 5.26 (5.26), bathroom 4.27 (4.24), laundry 4.55 (4.46), Sara 10.61 (10.61), room 5 9.85 (9.85).

#### Lights (28 new light sources, names start with `Light:`)
| Room | Points | Source |
|---|---|---|
| Kitchen / living | ceiling lamps at (734, 488), (1297, 536), (950, 735); the dining point feeds the two pendants | photos IMG_1959, 1960, 2024, 2025; electrical plan |
| Bedroom | ceiling lamp (418, 478) | IMG_1956; plan |
| Room 5 | ceiling lamp (382, 1211) | IMG_1963; plan |
| Sara | ceiling lamps (683, 1156) and (790, 1150) by the east door | IMG_1962, IMG_2032 |
| Hall | 5 recessed spots, y 713, x 90 / 195 / 300 / 405 / 510 | IMG_2018 (±20) |
| Corridor | 2 recessed spots (486, 870), (486, 990) | IMG_1961 (±20) |
| Laundry | 6 recessed spots, x 615 / 685 / 755, y 835 / 900 | IMG_2030 (±20) |
| Ensuite | IP44 ceiling lamp (132, 453); mirror light on the north wall at 200 | electrical plan (no ceiling photo) |
| Bathroom | IP44 ceiling lamp (326, 889); mirror light above the basin on the east wall at 200 | electrical plan; basin position as built |
| Terrace | the two installed wall lamps now give light | IMG_2026; electrical plan |

Fixtures are placeholders (white boxes Ø30 / 9×9). Powers were tuned for the night previews: ceiling lamps 0.25, spots 0.1 (laundry 0.05), bathrooms 0.07–0.08, mirror 0.03, pendants 0.18, terrace 0.2.

### v15 (2026-11-19): Zel's review of the v14 lighting

Built by `Claude-tools/build_v15.py` from v14. Zel's letters (a–j) are from his review message.

| Item | Before (v14) → after (v15) | Source |
|---|---|---|
| a | Up/down lamp: assumed 350 lm at 40° or 110° → IKEA LEDARE LED1931R5 GU10: 345 lm, 2700 K, 36°, 600 cd, dimmable. No narrow/wide variants. | Zel's photo of the lamp pack |
| b | Living desk: shelf 76×22 with 2 pucks → ceiling track with 2 GU10 heads, 75 from the north wall: one down on the desk, one on the picture | Zel |
| c | Living east wall: book shelf 180 with plant, books, vase and one wall light → painting 150×70 (placeholder, bottom at 125) with 2 up/down wall lights above it at 220 | Zel |
| d | Living south wall: one wall light overlapping the east end of the Canadair picture → two option groups: 3 up/down wall lights above the picture at 222, or 3 ceiling spots 60 from the wall | Zel ("from the wall or reflectors on the ceiling") |
| e | Kitchen: 8 pucks under the wall cabinets → LED light bars at the back edge (north 56 + 78 either side of the hood, west 168) | Zel's photo of his current kitchen |
| f | Bedroom NW corner: plant → clothes rail with 3 hooks on the north wall (top 170), quarter-round corner seat r 50, h 45, wall light raised from 175 to 205 | Zel |
| g | Room 5: desk 140×70 with drawer → desk 160×75 without drawer (3 cm from the south wall); wall lights moved to 62 either side of the desk centre | Zel |
| h | Sara: wall lights at 220 and 42 from the south wall → 45 either side of the desk centre (219 and 129 from the south wall); desk unchanged | Zel |
| i | Corridor niche: one ceiling puck → 5 oak shelves 60×27 (tops at 52, 97, 142, 187, 232) with art pieces; two option groups: 2 vertical LED strips behind the shelves, or a small downlight under each shelf | Zel |
| j | Hall entrance: picture 100×70 → renamed artwork, lowered 5 (bottom 135), 2 up/down wall lights above it at 222 | Zel |
| – | Fuse and network boxes: NOT moved. Model and photos IMG_1958 / IMG_2019 have them west of the bathroom door; Zel first wrote "east", then confirmed west. | photos, Zel |

SH3D groups: "AMBIENT A" (wall, art, desk, TV), "AMBIENT B" (kitchen bar), "ART SOUTH option 1/2", "NICHE – shelves", "NICHE option 1/2".

### v16 (2026-11-19): Zel's answers to the critique, hall reshuffle

Built by `Claude-tools/build_v16.py` from v15. Numbers are Zel's numbering in his message.

| Item | Before (v15) → after (v16) | Source |
|---|---|---|
| 1 | Dimmers on every group: no model change; groups listed in the light-points draft | critique, Zel |
| 2 | No low lamps → three IKEA PILSKOTT LED floor lamps (112 high, 700 lm) (living SE corner behind the sofa, living NE corner replacing the floor lamp, bedroom SE corner) and a lit table lamp on the side table, all on switched sockets | critique, Zel; lamp model from Inge (ikea.com/hr 904.781.20) |
| 3 | Kitchen light bar at the back edge (7 from the wall) → 12 from the wall (1/3 of the 37 cabinet depth) | Zel |
| 4 | Laundry wall light on the east wall between cabinet and terrace door → south wall, 120 from the west wall, at 175, opposite Sara's socket (electrical plan: socket at model x 667) | Zel, electrical plan |
| 5 | South picture: two options → 3 ceiling spots only | Zel |
| 6 | Niche: back strips or shelf downlights → LED profile under the front edge of each shelf and the niche ceiling, shining down and back | critique, Zel |
| 7 | Paintings lit by up/down GU10 cylinders → overhead picture lights (brass tube on an 18 cm arm): 60 wide over the east painting, 45 wide over the hall artwork | Zel's photo, Pooky guide (width 1/3–1/2 of the picture) |
| 8 | Circle 4 and a new laundry point are feeds for closet interior lights; no fixture in the model | Zel |
| 9a | Hall niche: built-in wardrobe 152×56×278 → seat 152×45×45 with sliding doors (shoe shelves), cushion, oak hanger panel 49–190 with 7 hangers at mixed heights, top cabinet 152×50 from 190 to the ceiling, LED bar hidden behind its front | Zel |
| 9b | Hall south wall: artwork 100×70 with 2 wall lights and mirror 65×150 → one mirror 120×170 opposite the seat (bottom at 20) | Zel |
| 9c | Hall north wall at the T: shoe bench and 4 coat hooks → vertical artwork 90×140 (placeholder, bottom at 55) with a picture light | Zel |
| 10 | Dining: 2 dome pendants → one IKEA PILSKOTT LED pendant 97 long (1,100 lm), west half at 168, east half at 158 (undersides) | Zel's photo, model from Inge (ikea.com/hr 304.778.78) |

SH3D groups: "AMBIENT A", "AMBIENT B" (kitchen bar), "ART SOUTH", "NICHE – shelves", "NICHE – LED profile", "DINING – curved linear pendant", "LOW LAMPS", "HALL – seat…".

### v17 (2026-11-25): site photos IMG_2455–2488, door hall → living

Built by `Claude-tools/build_v17.py` from v16. Photos are in Drive `Hrneticka-photos/<room>/`. Only facts from the photos and Zel's new door were changed; design conflicts the photos revealed are listed below and NOT changed (they wait for Zel).

| Item | Before (v16) → after (v17) | Source |
|---|---|---|
| 1 | Hall → living passage: open, wall header from 210 → door 82×210 (frame like the other interior doors; the wall now runs over it). Hinged on the south jamb, opens into the living room (Claude's choice: keeps the hall artwork and the corridor entrance clear) | Zel, 2026-11-25 |
| 2 | Front door hinged on the north jamb → **south** jamb, opens inward against the hall south wall | IMG_2473, IMG_2474, IMG_1958 |
| 3 | Living south wall: nothing → AC indoor unit 85×20×33, x 853–937, 228–261 above floor | IMG_2482, IMG_2478 |
| 4 | Terrace wall light on the living facade: x 1060 → 1125 (just west of the sliding door's meeting stile) | IMG_2483 |
| 5 | New group "AS BUILT": 53 markers for switches, thermostats, sockets, outlets, the laundry heating manifold and the kitchen exhaust duct (red dots in the plan) | photos, see each name |

Checked without change: bathroom WC centre about 44 from the north wall (IMG_2485 tape; model 45); laundry washer/dryer sockets match the machines; kitchen sink connections at y ≈ 490 (model sink centre 471, within the ±15 estimate); room 5 and Sara desk sockets are under the desks.

#### Conflicts found in the photos (not changed, for Zel)
| # | Where | Conflict | Options |
|---|---|---|---|
| C1 | Bedroom west wall | Wardrobe 180 (y 465–645) covers the ensuite light switch (y ≈ 473, 110 high) and a double socket (y ≈ 517) | A wardrobe 160 (y 485–645) · B electrician moves the switch · C cut-out in the wardrobe side |
| C2 | Bedroom bed wall | Bedside sockets at y ≈ 356 and ≈ 569 (centre 462); bed centre is 488, so the south socket is behind the bed frame | A move bed, nightstands and lights 2/3 26 north · B move the south socket ~15 south |
| C3 | Hall | Front door opens against the south wall; the open leaf (x 41–146) overlaps the mirror 120×170 (x 86–206) | A narrower mirror at x 150–235 (left of the distribution board) · B door stop at about 80° · C mirror on another wall |
| C4 | Living south wall | AC unit (228–261) sits above the east half of the Canadair picture; spots 9e/9f light the AC's underside and the AC blows onto the picture | A move picture and spots west of the AC (wall points at x 710–728 are in the way) · B keep, spots further from the wall · C another place for the picture |
| C5 | Living east wall | Switch at y ≈ 607, 109 high, 11 below the painting's NW corner (painting y 597–747, bottom 125) and just above the sofa back | A painting 15 south · B painting higher |
| C6 | Sara west wall | Reading light 15 (y 1090, 128 high) is ~20 from the thermostat (y ≈ 1072, 139) and switch (y ≈ 1068, 110) at the bed head | A light 15 to y ≈ 1115 · B bed head to the south |
| C7 | Ensuite | Mirror-light outlet is above the west basin (x ≈ 95), not at the mirror centre (132); tiles are finished | A light off-centre on the outlet · B LED mirror covering the outlet · C cable behind the mirror |
| C8 | Living low lamps | Planned switched sockets L1 (south wall x 1440) and L3 (east wall y 492) are near existing sockets at x 1364 and y 607 | Rewire the existing sockets as switched instead of new ones |
| ? | Living south wall x 710, 152 high | Box with loose wires, purpose unknown (intercom?) | ask the electrician |
| ? | Laundry west wall, above the switch | Round cover at about 150, purpose unknown | ask the electrician |

#### Photos replaced on 2026-11-25
The new photos of the same angle replaced these old ones (moved to the Mac Trash, `~/.Trash/S15-photos-replaced-2026-11-25/`). Evidence rows above that cite an old number now refer to the new one:
IMG_2030 → IMG_2455 · IMG_2035 → IMG_2460 · IMG_2032 → IMG_2463 · IMG_1957 and IMG_2021 → IMG_2470 · IMG_2023 → IMG_2478 · IMG_1960 → IMG_2482 · IMG_1961 → IMG_2484 · IMG_2022 → IMG_2477 · IMG_2026 → IMG_2483.

### v18 (2026-11-26): Zel's answers to the v17 review

Built by `Claude-tools/build_v18.py` from v17.

| Item | Before (v17) → after (v18) | Source |
|---|---|---|
| Doors | Interior door frames had no leaf → every interior door drawn open at 90°: a 4 cm leaf in 3D plus the swing in the plan. SH3D cannot open a door model, so the front door, the terrace doors and the balcony door stay closed in 3D; their swing is drawn in the plan | Zel |
| Bathroom door | Hinge west, opens clockwise into the bathroom; open leaf 7.7 cm before the WC; floor stop near the hinge, west of the open leaf (out of the way of feet at the WC) | Zel |
| Other hinges | Claude's choice: the hinge is on the side away from the as-built switch, so the switch is on the latch side. Bedroom: hinge west (open leaf parks along the wardrobe front). Ensuite: hinge south, opens into the ensuite (switch inside on the latch side; hinge north would park the leaf 24 from the basin). Room 5: hinge east. Laundry: hinge south. Sara: hinge north. Hall → living: hinge south (v17) | photos IMG_2459–2477 |
| C1 | Bedroom wardrobe 180 → 160 (y 485–645): the ensuite switch (y 473) is free; the double socket (y 517) stays behind the wardrobe and feeds its light | Zel |
| C2 | Bed, nightstands, bedside lights 2/3, the two pictures and the rug 25 north: bed centre y 462.5, centred between the bedside sockets | Zel |
| C3 | No change; floor stop 80 from the hinge so the open front door and its handle stay off the mirror (opens about 82°). A stop at the hinge pin would keep the floor clear | Zel |
| C4 | Three ceiling spots 9d–f → picture light 100 over the Canadair picture, tube 210 high and 18 from the wall, on two arms fixed to a horizontal wall strip (x 800–932, 213 high). The strip's west end sits on the drywall between laundry and kitchen (drywall ends at x 822), where the feed comes in (x 805). The tube is 16 below the AC, so the AC throws no shadow on the picture. Indoor plant by the terrace door removed | Zel |
| C5 | East painting bottom 125 → 135; picture light 8 207 → 217 | Zel |
| C6 | Sara: reading light 15 20 south (148 from the north wall). Wall light 16 → east wall over the desk centre (174 from the south wall). Wall light 17 → south wall, west pier, 51 from the west wall | Zel |
| C7 | No change. Checked: the mirror 140×70 (115–185) does NOT cover the outlet (x 95, centre 200): the outlet is 10 above the mirror top | check for Zel |
| Boxes | Living south wall x 710, 152 = video intercom. Laundry west wall cover at 150 = covered outlet or planned floor-heating control | Zel |

#### New conflicts (v18, for Zel)
| # | Where | Conflict | Options |
|---|---|---|---|
| C9 | Bedroom balcony door | With the bed 25 north (C2), the bed's foot corner (x 393, y 377) is inside the swing of the balcony door (middle panel, hinge west, leaf 94). The door can open only about 55° | A bed back 12 north only (door opens about 80°) · B bed back where it was, electrician moves the south bedside socket 25 south (it is the one behind the frame) · C bed centred on the wall (y 478, also the ceiling lamp's line): door opens about 85°, south socket 2 cm clear of the frame |
| C10 | Sara south double door (opens inward) | The open west leaf hits the side table Ø45 (x 685, y 1315) and the east leaf hits the east tub chair (x 778, y 1307): each opens only about 28° | A move table and east chair out of the swing (y < 1275) · B one chair only, in the west corner |
| C11 | Laundry terrace door (240 high on a 20 threshold) | The leaf (top 260) hits the ceiling drying rack (x 643–763, 215 high): it opens only about 63° | A rack 10 west |

Smaller points from the check: the open hall → living leaf parks 24 from any wall, so it needs a magnetic holder or floor stop; the open laundry leaf parks 5.6 in front of the heating-manifold cover; the south picture light's tube sits just under the AC's front edge, so the AC's air blows on it (harmless for an LED tube, but don't hang anything lighter there); the living east window's swing passes over table lamp L3 (older).

### v19 (2026-11-26): Zel's review of the v18 plan

Built by `Claude-tools/build_v19.py` from v18.

| Item | Before (v18) → after (v19) | Source |
|---|---|---|
| 1a Bedroom balcony door | The middle of the three panels opened → the **west** panel opens (hinge west, handle at the joint with the middle panel); middle and east panels fixed. The leaf (94) sweeps x 300–394 along the west part of the window and misses the bed and the corner seat. **C9 is gone**; the bed stays centred between the sockets (v18) | photo IMG_1956, Zel |
| 1b Sara south double door | Both leaves opened → only the **west** leaf opens (inward, hinge west); east leaf fixed. **C10 is gone**: the west leaf misses the west tub chair and the new C table | photo IMG_1962, Zel |
| 1c "Plant base" in the plan | It was the as-built ceiling lamp by the terrace door, drawn like a floor box. All ceiling lamps and recessed spots are now drawn as an amber ⊗ in the plan | check for Zel |
| 3 Sara desk | Green desk lamp removed. Pinboard 100×60 on the east wall centred over the desk, half-way between the desk top (75) and the bottom of wall light 16 (167): 91–151 | Zel |
| 3 Sara seating | Side table Ø45 → C side table 50×32×62, oak (its foot slides under the bed or the chair; sits at x 643–693, y 1234–1266, out of the door swing). East tub chair → beanbag Ø75 in the SE corner. West tub chair stays | Zel (photo of a C table) |
| C11 | Laundry drying rack 10 west (x 633–753): the terrace door opens fully, 1.7 cm clear | Zel |
| Light mixer | Two laundry views added: 25 from the hall door, 26 from the terrace door | Zel |

### v20 (2026-11-26): TV shelf up-light, three light groups, day scene

Built by `Claude-tools/build_v20.py` from v19.

| Item | Before (v19) → after (v20) | Source |
|---|---|---|
| TV shelf | Raised lip 5 cm along the shelf's front (south) edge; an LED up-light bar behind it on the shelf top, pointing up at the wall, 150 lm/m (the niche profile is 350 lm/m; the shelf is 250 long, so it is kept dimmer) | Zel |
| Light groups | 14 groups → 3: 1 ambient (one switch, one dimmer), 2 ceiling (all other lamps), 3 day (15 May, 13:00, no lamps) | Zel |
| Views | 19 kitchen from the table and 20 living south wall → one view 19 living from the sofa corner; 16 renamed living from the kitchen corner; 22 hall T artwork → 22 hall from the guest room (corridor, south end, niche half in view) | Zel |

### v21 (2026-11-26): desk spots → picture light, laundry, day exposure

Built by `Claude-tools/build_v21.py` from v20.

| Item | Before (v20) → after (v21) | Source |
|---|---|---|
| a Living desk | The two ceiling spots on their track over the desk are removed. A picture light 45 on an 18 cm arm now hangs over the bicycle picture (tube 241 high, 12 above the picture), as for the other two pictures. It is in the ambient group | Zel |
| b Day pictures | Exposure 1.5 → 0.7 × the night/day brightness ratio, and a neutral, slightly warm white balance (mix only; lux values unchanged) | Zel |
| c Laundry | Tall cabinet and shelf in oak. The six as-built spots use the real GU10 (LEDARE 345 lm, 36°) instead of the assumed 400 lm wide spot | Zel |

Two expert branches were made from v21 for comparison, and nothing in them is decided: `S15-v21-lighting-expert-notes.md` and `S15-v21-lighting-expert-blank-notes.md` (deleted in v22; in the git history).

### v22 (2026-11-28): draft rows 1–17, mirror border lights, wardrobe-top up-lights

Built by `Claude-tools/build_v22.py` from v21. File names lose the "S15" prefix from now on (`Hrneticka-v22.sh3d`; Zel: people confused flat S15 with version 15).

| Item (draft row) | Before (v21) → after (v22) | Source |
|---|---|---|
| 1, 2, 4 Lamp data | Niche profile 350 → 200 lm/m; hall seat bar 600 → 300 lm/m; kitchen bar 600 → 900 lm/m | Zel |
| 5 Mirror border lights | En-suite mirror 140×70 → 140×95 (115–210, covers the outlet at 200) with a light strip round the edge; the guest bathroom gets a mirror 55×95 over the basin (115–210, 5 cm clear of the switch). About 1,000 lm each, 3000 K, ceiling group. The two small mirror lights are removed | Zel |
| 8 Colour | TV pucks, kitchen bar and hall bar 3000 → 2700 K | Zel |
| 9 Laundry light 10 | Own switch; rendered in the ceiling group | Zel |
| 11 Desk lights | Down lamps of Sara 16 and room 5 13: wide-beam GU10 60°, 345 lm (assumed) | Zel |
| 13 Bedroom wardrobe | 5 cm lip on the east edge of the top; LED up-light bar behind it, 300 lm/m, aimed at the west wall (ambient) | Zel |
| 14 Up/down wall lights | The 3dwarehouse model has its base plate at the model's front, so bedroom 2, 3 now stand at angle 3π/2 and Sara 15 and room 5 12 at π/2; light sources moved to the cylinder centre, 1.75 from the piece centre | Zel; model geometry |
| 15 Sara wardrobe | Same lip and bar on the south edge, aimed at the north wall (ambient) | Zel |
| 16 Sara | A17 removed; reading light 15 moved south to y 1250 (98 from the south wall; the prompt said about 1245, moved 5 more so the lamp clears the end of the wall shelf at y 1244) | Zel |
| 17 Room 5 | A13 and A14 → one light over the desk centre (east wall, y 1265, 175); Gnijezdo print removed | Zel |

Dimming (Zel, 2026-11-28): four ambient dimmers (A living + kitchen + hall + corridor, B bedroom, C Sara, D guest room); wired push buttons at the beds. The renders still show ambient as one group.

### v23 (2026-11-28): bedroom light 1 on the drywall, room 5 desk light higher, two new views

| Item | Change | Source |
|---|---|---|
| a Bedroom light 1 (A01) | North wall (concrete) → west wall, the drywall to the ensuite, north of the ensuite door: y 343 (37 from the NW corner, 37 from the door frame), still 205 high. The clothes hooks stay on the north wall. | Zel: easier to install in drywall |
| b Room 5 desk light 13 | It already matched Sara 16 (centre 175, wide-beam 60° down lamp). The room 5 desk is 160×75, Sara's 120×50, so the lamp goes up to centre 200: the 60° beam spans about 150 cm on the desk instead of about 120. | Zel asked; Claude's choice of height |
| c Laundry light 10 | Rendered in the ambient group, so the laundry views can show it; in the flat it keeps its own switch (S10). | Zel |
| d, e Views | New views 27 bedroom from the bed (north side, eyes 120, looking west) and 28 Sara from the south door (looking north). | Zel |

### v24 (2026-11-29): desk lights back to an earlier version, smart home

| Item | Change | Source |
|---|---|---|
| Sara desk lights | One up/down light over the desk centre (A16, 60° wide beam) → two up/down lights left and right of the desk, as in v15–v17: A16 45 north of the desk centre (y 1128.7, 219 from the south wall) and A17 45 south (y 1218.7, 129 from the south wall), east wall, centre 175, LEDARE 36°. Pinboard 91–151 stays centred between them. A16 sits 75 above the shutter switch (y 1120, 100 high). Her other lights (15, 21, ceiling) stay. | Zel |
| Room 5 desk light | A13 over the desk centre (y 1265, centre 200, 60°) → north of the desk, as in v15–v21: y 1203 (62 north of the desk centre, 145 from the south wall), centre 175, LEDARE 36°. The south light A14 stays out. | Zel |
| Smart home | Decisions, open points, feeds from the nearest socket, scenes and devices: `Hrneticka-smart-home.md`. No model change. | Zel |

Render note: the day pictures still show the lamp bodies at the v23 places (`rerender.py` re-renders only the ambient group for a small lamp body moved with its lights). A `--full` render fixes that.

### v25 (2026-11-29): guest room, bathroom vanities and mirrors

| Item | Change | Source |
|---|---|---|
| Name | "Room 5" → "guest room" in the model, views (`18-guest-room-desk-wall`), files and docs. Older sections above keep "room 5". | Zel (ii) |
| Guest room 13 (east wall) | y 1203 → 1166: halfway between the open door leaf (south edge 1147) and the desk (north edge 1185); centre 175. | Zel (iii) |
| Guest room 12 (west wall) | y 1175, centre about 149 → y 1166, centre 175: straight across from 13, over the north end of the sofa bed, 49 from the picture. | Zel (iv) |
| Bathroom mirrors | Ensuite 140×95 → two square mirrors 70×70 (135–205) over the basins; the west one covers the mirror outlet M1. Guest bathroom 55×95 → one 70×70 at y 860–930, clear of the switch (y 849). LED border, 1,000 lm per mirror, 2700 K, **ambient group** (was ceiling). | Zel (viii) |
| Basins | Catalogue washbasins → oval vessel basins, black outside, white inside (own model `v25/basin_out.obj`, `basin_in.obj`, `Claude-tools/models/make_basin.py`), tall mixer behind each. Floating vanities, black (option A), 45 high, top 78: ensuite one 160×46 with two basins 50×35; guest bathroom 90×46 (y 845–935) with one basin 60×40. | Zel (ix), picture |
| Views | New 29 ensuite vanity, 30 guest-bathroom vanity. | Claude |
| Mixer | One top bar: view, ‹ ›, a dropdown per group (100/75/50/25/off), exposure; ← → keys and swipe; ▴ collapses it to the dropdowns; picture fits the screen; no presets or lamp texts. | Zel (v–vii) |

### Hrnetička: interior spec

Version 1, written from Zel's voice notes on 2026-10-19.
The source of truth is `S15-Hrneticka.sh3d`, a Sweet Home 3D model with walls traced from the developer's plan to about ±5 cm.

#### Goal

- Furnish S15 in the Sweet Home 3D model to see how it will look and to check that everything has enough space.
- Most of the current furniture stays in the current flat (B-4-3). S15 gets **new furniture**: real European products or made-to-measure pieces, at their real sizes.
- Zel's last change to the model: he flipped the living-room sofa so the long side is against the east wall. That model only checked room sizes; the new design replaces it.

Room numbers are from the developer's plan.

#### 1. Living room + kitchen (room 8, 39,8 m²)

**TV**
- Keep the TV in the same place on the north wall.
- Get a bigger TV.

**Sofa**
- Get a bigger sofa with backrests on both the east side and the south side, so a full corner sofa rather than one with a chaise.

**Coffee table**
- Get a slightly bigger one.

**Work desk**
- Zel and Inge both work from home, so the living room also needs a work desk.

**Kitchen**
- Design it properly, using the same colours as the current kitchen: grey, wood and cream.

**Dining: two options, model both**
- A. A smaller dining table plus a kitchen island. The floor already has installations for an island.
- B. A larger dining table and no island.

#### 2. Master bedroom (room 3, 12,7 m²)

- The wardrobe on the west wall is in the wrong place: it blocks the door to the ensuite bathroom. Move it further south.
- Remove the small cabinet (BESTA) on the south side. There isn't enough space for it.
- Use standard-size nightstands.

#### 3. Hallway (room 1)

- Add a made-to-measure built-in wardrobe for storage.
- Remove the IKEA NORDLI chests.
- Replace them with a simple bench that has drawers or shoe shelves underneath.

#### 4. Laundry / technical room (room 7)

- Move the washer and the dryer further east, because the heat pump unit is on the west side of the room.

#### 5. Sara's room (room 6, 10,6 m², has the terrace door)

- This is mainly Sara's room; she is 17.
- The room is too small for both a bed and a sofa. Options:
  - A. A multifunction bed that converts into a couch with backrests (daybed or sofa bed).
  - B. A normal bed plus a small reading chair or loveseat by the south window.
- She still needs a desk and a wardrobe.

#### 6. Multifunction room (room 5, 9,9 m²)

- On most days it's a workroom.
- Sometimes it's a guest room: for guests, or for overnight stays by Inge's kids (a girl and a boy, 9 and 12).
- So it needs both a work setup and a way to sleep guests that takes up little space when not in use.

#### 7. North balcony (terrace 10, 18,7 m²)

- The parapet wall is about 1,2 m high.
- It's mainly for summer: coffee and the view north to Sljeme.

#### 8. East–south terrace (terrace 9, 46,2 m²)

The terrace is used all year and should be designed properly.

**Furniture**
- Large outdoor furniture.
- Maybe an outdoor barbecue.
- Maybe an outdoor sink.

**Greenery**
- Small evergreen trees in well-designed planters, for example a silver pine, Pinus nigra, or small olive trees.

**Storage**
- A box for cushions and anything else that shouldn't get wet straight away.

**Shade: two options**
- A. A fixed pergola with open vertical slats that shade the terrace for most of the day, especially in summer, but let air and rain through.
- B. One or two retractable fabric sails or awnings covering half or all of the terrace:
  - with a rain sensor, so they extend when it starts to rain;
  - with a wind sensor, so they retract above a set wind speed to protect the construction.

#### 9. Flooring for the terrace and balcony

Two options:
- A. Wooden decking boards in a "navy" style, like on a sailboat.
- B. High-quality artificial grass that looks like grass from a distance, is low-maintenance, and can be cleaned by an outdoor robot vacuum.

---

#### Open questions

1. **TV:** what screen size (e.g. 75" or 85")?
2. **Sofa:** roughly how big, and should it be a modular brand? Its south backrest sits next to the terrace sliding door, so how much walking space is needed?
3. **Living-room desk:** one shared desk or two? What size?
4. **Kitchen:** keep the current layout (a column of units against the bedroom wall plus a short run along the north wall), or redesign it? Which appliances should it have?
5. **Master bed:** a new bed? 160 or 180 cm wide?
6. **Hallway wardrobe:** where exactly — the niche by the front door, or along the corridor?
7. **Heat pump unit:** what size is it, and exactly where does it go?
8. **Multifunction room:** how should guests sleep — a wall bed with a desk built in, a sofa bed, or bunks? How many desks?
9. **Terrace water:** is there a water tap on the terrace, or only a drain? A sink needs a water supply.
10. **Pergola or sails:** does the building or the co-owners need to approve it? Who decides?

#### Notes from the model

These are measurements and observations, not decisions.

- **Master bedroom:** the ensuite door takes up about 380–460 cm along the west wall, and the room ends at 650 cm. That leaves 190 cm south of the door, so a 200 cm wardrobe won't fit there. It would need to be 190 cm or narrower.
- **Living room:** with the current sofa, the gap to the terrace-door wall is 60 cm. A deeper south backrest makes that gap smaller.
- **Sails:** rain often comes with wind. A sail that extends when it rains but retracts above a wind threshold won't protect the terrace in stormy rain.
