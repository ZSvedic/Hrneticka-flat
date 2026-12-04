# 04-model: Sweet Home 3D model

`Hrneticka.sh3d` is **the only source of truth** for every position and size: walls, rooms, furniture, lamps, as-built switches and sockets, and the electrician's new outlets. Markdown files never repeat a position.

## Files
| File | What |
|---|---|
| `Hrneticka.sh3d` | The model. Open it in Sweet Home 3D 7, change it, save. Git keeps the history (no version numbers in the name) |
| `Home.gen.xml` | The model's `Home.xml`, readable and diffable. **Generated, read-only**: rebuilt from the .sh3d on every commit |
| `Hrneticka-plan.gen.png` | Plan drawing of the model; its title carries the date it was drawn |
| `scripts/sync_model.sh` | Rebuilds `Home.gen.xml` from the .sh3d. It is the git pre-commit hook; install once per clone: `ln -sf ../../04-model/scripts/sync_model.sh .git/hooks/pre-commit` |
| `scripts/make_sh3d.py` | For agents: packs an edited Home.xml into the .sh3d (`scripts/make_sh3d.py Hrneticka.sh3d new-Home.xml Hrneticka.sh3d [entry=path …]`; writing over the input is safe) |
| `scripts/plan_svg.py` | Home.xml → plan PNG (`--svg` also writes an SVG) |
| `scripts/S15Tool.java` | `check` (loads a .sh3d with SH3D's own reader), `plan`, `render` (SunFlow previews) |
| `scripts/ExportObj.java` | Headless OBJ export (used by `07-blender`) |
| `scripts/models/` | Own 3D models: quarter-round seat, beanbag, vessel basin (`make_basin.py`) |
| `scripts/run_render_mac.sh`, `scripts/nano_banana.py` | SH3D previews and mood images; never for lighting decisions |
| `scripts/jars/` | Sweet Home 3D jars (git-ignored; copy from a Sweet Home 3D 7 installation) |
| [`journal.md`](journal.md) | Why things are as they are: decisions, options not chosen, facts checked once |

## Names in the model
- **Rooms:** the canonical names (`AGENTS.md`).
- **Lights and electrical items** start with their code: a piece is `<code> – <what>` (e.g. `kid-wall-light-2 – wall light up/down, 2× GU10 (desk, north)`), a light source is `<code>: <part>`, where part is `up`/`down`, `bar x|y|z <n>` (a strip), `IP44`, lamp data `{lm= beam= k= r=}` and an aim `-> x,y,z`. `07-blender/scripts/make_lights.py` reads set and role from the code.
- **As-built items:** `<code> – as built: switch (IMG_…)`.
- **Electrician's new outlets and boxes:** invisible markers `<code>: outlet` in the group "ELECTRICIAN – new outlets and boxes". Move the marker to move the outlet; `05-works/scripts/rooms.py` reads it.
- **Finished fronts (for the renders only):** visible pieces `<code> – front: …` in the group "FINISHED FRONTS" (Shelly fronts and frames, VIMAR plates, USB-C plates, presence sensors, the display, 24 V box covers; Zel, 2026-12-04). Each sits centred on its coded as-built item or marker; no script reads them. **When a box moves, move its front too.** Sizes are approximate except the Shelly front (7×7) and the sensor (4.1×6.4×2.6).
- A new item gets the next free number for its room and type; numbers are never reused.

## A model change by an agent (about 2 minutes, no render)
1. Edit a copy of `Home.gen.xml` with a one-time script (first line: the comment header from `AGENTS.md`).
2. `python3 04-model/scripts/make_sh3d.py 04-model/Hrneticka.sh3d <new Home.xml> 04-model/Hrneticka.sh3d`
3. Check it loads (from `04-model/`):
   ```
   J=(/opt/homebrew/opt/openjdk/bin/java --add-exports java.desktop/com.apple.eio=ALL-UNNAMED -Duser.home=$PWD/../render/.jhome -Djava.awt.headless=true -Dj3d.rend=noop -cp "$(ls $PWD/scripts/jars/*.jar | tr '\n' ':')")
   $J scripts/S15Tool.java check Hrneticka.sh3d
   ```
4. The plan, with today's date in the title: `<venv>/bin/python 04-model/scripts/plan_svg.py 04-model/Hrneticka.sh3d 04-model/Hrneticka-plan.gen "Hrnetička plan (yyyy-mm-dd)"`. The copy `Home.gen.xml` is rebuilt by the commit hook.
5. Follow the "change a light" checklist in `AGENTS.md`.

**Never leave** `widthInPlan`/`depthInPlan`/`heightInPlan` on a resized door or window: SH3D cuts the wall hole from them.

## SH3D notes
- Units are cm; y points south; angles in radians.
- `scripts/S15Tool.java` sets the observer camera (otherwise ceilings are missing) and a fixed time (`-Dt=<epoch ms>`).
- The SH3D compass keeps its default values; the Blender day scene takes place and north from `07-blender/groups.json` → `day`.
