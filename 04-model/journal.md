# 04-model journal

Newest at the bottom. History before 2026-11-29: `../journal-archive.md`.

## 2026-11-29: module created (reorg, Zel option A)
- Moved here: `Hrneticka-v25.sh3d`, plan PNG (the SVG is no longer kept; `plan_svg.py --svg` makes one), build scripts v24 + v25, `S15Tool.java`, `ExportObj.java`, `make_sh3d.py`, `plan_svg.py`, `run_render_mac.sh`, `nano_banana.py`, `models/`, `jars/`. Load check of v25 passes from here.

## 2026-11-30: one model file, codes, canonical names (plan v3.1, Zel)
- `Hrneticka-v25.sh3d` → `Hrneticka.sh3d`, edited in place (git keeps history); build_v24/v25 and the v25 plan removed (in git history). `Hrneticka/` is the unzipped read-only copy, rebuilt on every commit by `sync_model.sh` (pre-commit hook).
- `migrate_codes.py`: rooms renamed to the canonical names (Spavaća soba 3 → Kid room, 2 → Guest room, 1 → Bedroom, Kupaonica 2 → Bedroom bathroom, Kupaonica → Bathroom, Praonica → Laundry, Terasa 9/10 → Terrace/Balcony); every light and electrical item got a code and lost the positions in its name; the electrician's 45 points became invisible markers or point to the as-built box they replace.
- Checks: SH3D loads it (715 pieces); Blender lights.json identical to v25 apart from names (575 sources, same position/set/role); electrician list identical to v25 for all 45 points (wall, distance, height).
- Why: Zel can move anything in Sweet Home 3D without hunting for copies of its position in markdown.

## 2026-11-30 (evening): versions inside files, one open-point numbering
- Model: added the measured dining ceiling outlet as an as-built item (`living-pendant-1 – as built: …`, group AS BUILT, x 908.4, y 536.9, on the ceiling) from Zel's 295/232/238 cm. SH3D loads it (716 pieces).
- `make_sh3d.py`: writing over its input (as the README says) truncated the zip and crashed. Now it writes a temp file and replaces. The model was restored from git first; nothing lost.
- `plan_svg.py` reads the .sh3d directly; plan title "Hrnetička plan v26 (2026-11-30)".
- Next: Zel's choice for item 1 (pendant vs outlet).

## 2026-11-30 (night): hall-socket-1, photo refs
- New invisible marker `hall-socket-1: outlet (new double socket, night light)`: Hall north wall at the T, on the Corridor axis, centre 30 high (same height as bedroom-socket-3, which feeds it through the drywall). Zel pointed at the spot in IMG_2539; the exact x is my placement on the Corridor axis: move the marker if he wants it elsewhere. Named hall- (not corridor-) because the wall belongs to the Hall outline, like hall-picture-light-1 above it.
- Photo refs added to the as-built names of living-switch-1, -2, -3, living-socket-1, -6. SH3D loads it (717 pieces). Plan v27.

## 2026-12-01: picture lights are Paulmann Xana; 24 V boxes (Zel)
- All four picture lights resized to the Paulmann Xana: bar 35.3 cm, 25 cm from the wall (its overall depth is 27.4 cm), arm depth 18 → 25; light sources moved to ±8.8 cm from each bar centre, same aim heights.
  - living-picture-light-1, hall-picture-light-1: one bar each.
  - living-picture-light-2: two bars side by side (north, south), one arm each, a new 35 cm cable channel on the wall from the outlet to both arms; 3 → 4 light sources.
  - living-picture-light-3: two bars (west, east) on the old arm places; the 132 cm channel shrinks to 35 cm; 5 → 4 light sources. Group renamed.
- New invisible markers `<code>: 24 V box (flush box …: 24 V power supply 20 W + Shelly Plus RGBW PM)`, 16×10 cm, at the height of the socket next to them: living-picture-light-2 (south of living-socket-6), living-picture-light-3 (east of living-socket-1), hall-picture-light-1 (west of hall-socket-1). My placement; move a marker to move the box. `05-works/electrician.py` reads them.
- Script: one-time, in the session scratchpad (not kept). SH3D loads it (724 pieces). Plan v28. Renders not touched (07-blender still assumes 600 lm/m bars; update only if Zel asks for a render).

## 2026-12-01: bedside lights are Philips Wyatt (Zel)
- bedroom-wall-light-2, -3: the 3dwarehouse shielded fixture is replaced by boxes in Wyatt size: bar 24 × 2.5 × 3 on the wall, centre at the outlet height (158), and two heads 5.5 × 5.5 × 9.5 standing 4 cm off the wall at ±9 cm: the down head on the bed side, the up head on the outer side. Light sources moved into the heads (up 164.5, down 149). Outlet markers not moved.
- Script: one-time, in the session scratchpad (not kept). SH3D loads it (728 pieces). Plan v29. Renders not touched (07-blender still has the old light source spots; update only if Zel asks for a render).

## 2026-12-01 (evening): Bedroom floor lamp out, wall-mounted nightstands (Zel)
- Removed bedroom-floor-lamp-1 (2 pieces, 5 light sources) and the marker bedroom-socket-5: outlet.
- The two "Nightstand 45×40" (oak, on the floor) become black boxes on the east wall, 35 deep: drawer 45×35×15 at 28–43 and top shelf 45×35×2 at 53–55 (like `06-shopping/images/Zidni nocni ormaric.jpeg`), same y as before.
- SH3D loads it (722 pieces). Plan v30. Renders not touched (07-blender still has the floor lamp until Zel asks for a render).

## 2026-12-01 (night): living-display-1 (Zel)
- New invisible marker `living-display-1: outlet (new flush wall box for the Shelly Wall Display X2i …)` in the ELECTRICIAN group: Living room south wall (drywall), x 742, east of the living-switch-1 column (intercom, thermostat, switch, socket), box 8.7 × 17.8 upright, centre 145 high (at the thermostat and intercom). It stays 17 cm west of the Canadair picture (from x 767) and above the living-picture-light-3 24 V box. My placement; move the marker to move the box. Fed from living-socket-1 below.
- New "what" `display` in the codes (AGENTS.md). Zel's control scheme of the same day (room groups, up/down steps): `05-works/smart-home.md`.
- Script: one-time, in the session scratchpad (not kept). SH3D loads it (723 pieces). Plan v31.

## 2026-12-02: display turned, hub in the Laundry (Zel)
- Correction of 2026-12-01: Shelly's page gives the Wall Display X2i as H×W×D 87×178×36 mm, so it is landscape; my marker was upright. Now 17.8 wide × 8.7 high, moved a little east so it is about 10 cm clear of the thermostat and of the Canadair picture (the old "17 cm" in this journal was wrong). Box type and depth are not stated on the page: check before drilling.
- corridor-hub-1 → laundry-hub-1 (Zel: the hub goes in the Laundry). Spot is Claude's proposal: above the shelf over the machines. SH3D loads it (723 pieces). Plan v32.
- Next: Zel confirms the hub's spot (OPEN-DECISIONS 23).

## 2026-12-02: switches corrected (Zel)
- hall-switch-2 moved from the Hall south wall to the west wall, north of the front door (IMG_2474, read off the photo ±5); new hall-socket-2 below it; the old piece is now hall-switch-3 (Bathroom light).
- Markers kid-button-1 and guest-button-1 removed; bedroom-button-1, -2 moved into the boxes of bedroom-socket-1, -2. SH3D loads it. Plan v33.

## 2026-12-02: Zel's check of the 3D model
- bedroom-wall-light-2, -3: bar upright, up head on top, down head below; outlet unchanged. Bathroom vanity moved north, off the bath (it overlapped the bath's corner); basin and mixer on the as-built basin centre (36 south of bath-switch-1, IMG_2477); mirror and its LED bars moved with it, clear of the switch and the niche step. Removed living-floor-lamp-1 (7 objects), living-table-lamp-1 (2) and Side table Ø40; added the C table (3 pieces, copied from the Kid room). SH3D loads it. Plan v34.

## 2026-12-02: site walk (Zel), plan v35
- bedroom-bath-switch-1 and bath-switch-1 renamed to bedroom-bath-socket-1 and bath-socket-1 (positions unchanged); guest-switch-1 moved to the west side of the window; new laundry-switch-2 on the Laundry south wall. SH3D loads it (717 pieces). No renders.

## 2026-12-03: room rename (Zel)
- Bedroom → Master bedroom (`masbed`), Bedroom bathroom → Master bathroom (`masbath`), Bathroom → Guest bathroom (`guesbath`), Laundry → Technical room (`tech`). Item codes keep type and number (e.g. bedroom-wall-light-2 → masbed-wall-light-2); full old → new table in `05-works/old-codes.md`. Earlier entries in this journal keep the old names.
- Model: the 4 room names, every coded piece, light source and `: outlet` marker, and the room word in plain furniture names ("Laundry basket" and "Fitted bath" stay). Positions unchanged; SH3D loads it (717 pieces). Plan v36. `nano_banana.py`: view ids and prompt text (header line added).

## 2026-12-04: 8 presence markers (Zel, 2026-12-03)
- Added invisible markers `<code>: outlet` (7×7×7, after the hall-socket-1 marker) for living-, hall-, masbed-, kid-, guest-, tech-presence-1 (box centre 200) and masbath-, guesbath-presence-1 (126, north of the hair-dryer socket). Checked against the model: living-presence-1 on the drywall west of the joint above the living-switch-1 column (the first place, above living-switch-2, was concrete and touched the Canadair picture); hall-presence-1 east of the artwork; the Guest bathroom one 10 cm clear of the mirror; the Master bathroom one north of the socket (a thermostat is south). Thermostats sit straight above masbed-switch-2, kid-switch-1 and guest-switch-2: the cable runs beside them. SH3D check: 725 pieces.
- Plan **v37**.

## 2026-12-04: finished fronts for the renders (Zel asked)
- New top-level group "FINISHED FRONTS" with 60 visible pieces `<code> – front: …`, each centred on its coded item (as-built or marker), twice as thick as it stands out so it covers the black as-built carrier: 17 Shelly fronts with frames (white 8.6×8.6, 2-gang 15.7×8.6 at living-switch-2, hall-switch-2, masbed-switch-1), 22 VIMAR socket plates (white; the two bathroom hair-dryer sockets were already white with a flap), hall-socket-1 double plate, living-display-1 (black 17.8×8.7), 3 white covers of the 24 V boxes, 8 USB-C plates and 8 Shelly Presence Gen4 (4.1×6.4×2.6, 1 cm above the plate; living-presence-1 turned 45° towards the sofa). Why: the renders showed bare black carriers and no sensors or display. The coded items and markers are unchanged, so the electrician list, box pages and brief don't change. SH3D check: 785 pieces.
- Plan **v38**.

## 2026-12-04: clean-up (Zel)
- Deleted the one-time `migrate_codes.py` (codes migration of 2026-11-30; git history keeps it) and its README row.
- The preview tools stay (`run_render_mac.sh`, `nano_banana.py`, `S15Tool.java` plan/render; Zel). Repo-wide on the same day: README rewritten for the whole flat and now the site's home page (`index.html`, `.nojekyll` and `09-mixer/make_site.py` deleted), new root `pipeline.md` (diagram of what is generated from what).

## 2026-12-04: reading lights = NYMÅNE (Zel)
- guest-wall-light-1 (anthracite) and kid-wall-light-1 (white): the shielded 3D model groups replaced by the NYMÅNE pieces used elsewhere (box 7×7×16, bracket, sources `: up` / `: down`); bracket centred on the unchanged `: outlet` markers. Model checked with `S15Tool check`. Plan **v39**.

- Same day: guest-wall-light-2 box and bracket white → anthracite (FF2B2B2B), as in the shopping list (Zel). Colour only, no plan change, no render.

## 2026-12-04: simpler repo, stage 1: moves and renames only (Zel)
- What: tools moved to `scripts/` (`plan_svg.py`, `make_sh3d.py`, `sync_model.sh`, Java, `models/`, local `jars/`); the unpacked folder `Hrneticka/` (166 files) is replaced by one readable copy `Home.gen.xml`, kept equal to the model by the commit hook; the plan is `Hrneticka-plan.gen.png`. Relink the hook once per clone: `ln -sf ../../04-model/scripts/sync_model.sh .git/hooks/pre-commit`.
- Why: Zel wants the repo simpler and easy to follow by links. The name now says the kind of file: `scripts/` = the agent's tools, `.gen.` = generated, the rest hand-written (`AGENTS.md`, "Goals of this repo"). No content changed; every script gives the same output as before.
- Next: nothing.

## 2026-12-04: nothing moved (simpler repo, stage 3)
- The model is unchanged. `README.md`: the outlet markers are now read by `05-works/scripts/rooms.py` (the electrician script is gone).
- Found while drawing the walls: the marker `living-picture-light-3: outlet` sits between the two bars, on the concrete part of the Living room south wall; the group name says "from the drywall outlet". Not changed: `OPEN-DECISIONS.md` item 27.
- Found: the Terrace wall lamps are at 283 high in the model (as built, outside wall). Shutters are not objects in the model: the drawings add one above every outside opening.

## 2026-12-04: no version in the plan title (simpler repo, stage 5)
- `README.md`: the plan PNG is drawn with a date in its title, not a version (Zel's decision 1 of the simplification: no version numbers). The current PNG still says v39: it changes at the next model change.

## 2026-12-04: outlet of living-picture-light-3 moved into the drywall (Zel)
- What: the invisible marker `living-picture-light-3: outlet` moved 66 cm west along the Living room south wall, from x 871 (between the two bars, on concrete) to x 805 (in the drywall, 17 cm before the concrete starts at x 822). Height unchanged (213). The bars and their light sources did not move, so no render is needed.
- Why: Zel, 2026-12-04: "Move Canadair outlet west to the start of drywall." The cable now runs inside the hollow wall; a cable channel on the wall goes from the outlet to both bars (about 85 cm to the far arm).
- Checked: the model loads (`S15Tool check`: 23 walls, 787 pieces). Plan PNG redrawn; its title now carries the date, not a version.
