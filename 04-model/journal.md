# 04-model journal

Newest at the bottom. History before 2026-11-29: `../journal-archive.md`.

## 2026-11-29: module created (reorg, Zel option A)
- Moved here: `Hrneticka-v25.sh3d`, plan PNG (the SVG is no longer kept; `plan_svg.py --svg` makes one), build scripts v24 + v25, `S15Tool.java`, `ExportObj.java`, `make_sh3d.py`, `plan_svg.py`, `run_render_mac.sh`, `nano_banana.py`, `models/`, `jars/`. Load check of v25 passes from here.

## 2026-11-30: one model file, codes, canonical names (plan v3.1, Zel)
- `Hrneticka-v25.sh3d` → `Hrneticka.sh3d`, edited in place (git keeps history); build_v24/v25 and the v25 plan removed (in git history). `Hrneticka/` is the unzipped read-only copy, rebuilt on every commit by `sync_model.sh` (pre-commit hook).
- `migrate_codes.py`: rooms renamed to the canonical names (Spavaća soba 3 → Kid room, 2 → Guest room, 1 → Bedroom, Kupaonica 2 → Bedroom bathroom, Kupaonica → Bathroom, Praonica → Laundry, Terasa 9/10 → Terrace/Balcony); every light and electrical item got a code and lost the positions in its name; the electrician's 45 points became invisible markers or point to the as-built box they replace.
- Checks: SH3D loads it (715 pieces); Blender lights.json identical to v25 apart from names (575 sources, same position/set/role); electrician list identical to v25 for all 45 points (wall, distance, height).
- Why: Zel can move anything in Sweet Home 3D without hunting for copies of its position in markdown.
