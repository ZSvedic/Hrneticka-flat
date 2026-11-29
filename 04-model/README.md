# 04-model: Sweet Home 3D model

`Hrneticka-vNN.sh3d` is **the only source of truth** for walls, furniture and every lamp position. The latest version counts.

## Files
| File | What |
|---|---|
| `Hrneticka-vNN.sh3d` | The model (open with Sweet Home 3D 7). Never edit it in place: each change is a new version |
| `Hrneticka-vNN-plan.png` | Plan drawing of that version |
| `build_vNN.py` | Turns the previous version's Home.xml into version NN. The last two are kept; older ones are in the git history |
| `make_sh3d.py` | Packs a Home.xml into a new `.sh3d` with the models of an existing one; extra files as `entry=path` (e.g. `v25/basin_out.obj=04-model/models/basin_out.obj`, only for a new model) |
| `models/` | Own models: `quarter_round.obj` (v15), `beanbag.obj` (v19), vessel basin `basin_out.obj` + `basin_in.obj` (v25, from `make_basin.py`) |
| `S15Tool.java` | `check` (loads a .sh3d with SH3D's own reader), `plan`, `render` (SunFlow, LOW/HIGH) |
| `ExportObj.java` | Headless OBJ export of a `.sh3d` (used by `07-blender`) |
| `plan_svg.py` | Home.xml → plan PNG (`--svg` also writes an SVG): walls, openings, door swings, furniture, as-built points (red), ceiling lamps (amber ⊗) |
| `run_render_mac.sh` | SH3D render on the Mac, `ENGINE=yafaray` or `sunflow` (previews only; not for lighting) |
| `nano_banana.py` | SH3D previews → photoreal mood images via OpenRouter. Mood pictures only, never for lighting. Key in `~/LOCAL/CODE-2026/TamedTable/.env`; never print it |
| `jars/` | Sweet Home 3D jars (git-ignored; if missing, copy them from a Sweet Home 3D 7 installation) |
| `journal.md` | Work log of this module |

## A model change (about 2 minutes, no render)
1. Write `build_vNN.py` (previous Home.xml → new one): `unzip -p Hrneticka-vPREV.sh3d Home.xml > render/Home-vPREV.xml`.
2. `python3 04-model/make_sh3d.py 04-model/Hrneticka-vPREV.sh3d render/Home-vNN.xml 04-model/Hrneticka-vNN.sh3d [entry=path …]`
3. Check that it loads (from `04-model/`):
   ```
   J=(/opt/homebrew/opt/openjdk/bin/java --add-exports java.desktop/com.apple.eio=ALL-UNNAMED -Duser.home=$PWD/../render/.jhome -Djava.awt.headless=true -Dj3d.rend=noop -cp "$(ls $PWD/jars/*.jar | tr '\n' ':')")
   $J S15Tool.java check Hrneticka-vNN.sh3d
   ```
   In zsh keep the command in an array, not a string. Use absolute jar paths.
4. Plan: `<venv>/bin/python 04-model/plan_svg.py render/Home-vNN.xml 04-model/Hrneticka-vNN-plan "Hrnetička vNN"`.
5. Record the design change in `03-design/furnishing-notes.md`. If light points moved, tell the `05-works` agent (electrician files); if Zel wants new pictures, that is a separate render request (`07-blender`).
6. Once Zel has seen vNN, list the v(NN−1) files and delete them after his OK (`git rm`).

**Never leave** `widthInPlan`/`depthInPlan`/`heightInPlan` on a resized door or window: SH3D cuts the wall hole from them.

## Light names (read by `07-blender/make_lights.py`)
The name prefix decides the lamp set and type: `AmbA up/down:`, `ArtE/ArtH/ArtS bar`, `Desk aim:`, `TV puck:`, `Shelf bar x:`, `Kitchen bar x|y:`, `Niche bar`, `Low bar/lamp`, `Pendant bar`, `Mirror bar x|y|z:`, `Light: …`. A name ending in `-> x,y,z` aims the lamp at that model point; `{lm= beam= k= r=}` overrides the lamp data.

## Coordinates (v13 and later)
Units are cm; y points south; angles are in radians. The walls follow the architect plan; the anchor is the living room NE inner corner (1464.71, 305.88). Room inner faces:
- Living + kitchen x 613–1465, y 306–774
- Bedroom x 233–603, y 306–650
- Ensuite x 41–223, y 306–595
- Hall strip x 41–613, y 660–766 (wardrobe niche y 605–660); corridor x 435–537, y 766–1061
- Bathroom x 225–425, y 778–1001
- Laundry x 547–822, y 784–950
- Sara x 547–822, y 962–1348
- Guest room x 225–537, y 1011–1348
- Terrace x 654–1402, y 807–1573
- Balcony x 21–782, y 29–275

Mappings to the architect and electrical plans: `01-building/README.md`.

## SH3D notes
- `S15Tool.java` sets the observer camera (otherwise ceilings are missing) and a fixed time (`-Dt=<epoch ms>`; 23:00 = `1792616400000`).
- The SH3D compass still has the default Berlin values; the Blender day scene takes place and north from `07-blender/groups.json` → `day`.
- Zel can't judge light in SH3D renders; lighting questions go to `07-blender`.
