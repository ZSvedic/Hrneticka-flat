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
