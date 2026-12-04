# AGENTS.md: Hrnetička interior design

**Start of a session:**
1. Read this file.
2. Read `OPEN-DECISIONS.md`: everything that waits for Zel.
3. Read the `README.md` and `journal.md` of the module you will work in. Read other modules only as far as the task needs them.

**End of a session:** update `OPEN-DECISIONS.md` (add new open items, remove settled ones), and add an entry to the `journal.md` of every module you changed (newest at the bottom: date, what, why, what's next). `journal-archive.md` is the full history up to the 2026-11-29 reorg; read it only when you need the background.

## Goals of this repo
The readers are Zel, his brother, the electrician and the painter. Each has about 10 seconds of attention: they follow links, they do not read.
- **Overview → detail → link.** No walls of text. Short sentences, plain words.
- **One home per fact.** Every other place links to it or is generated from it.
- **One path to everything in the flat:** flat → room → wall (north, east, south, west) → box or light → parts → shopping list.
- **Links everywhere:** the repo is read on GitHub.
- **The name says the kind of file:** `scripts/` = tools only the agent touches; `.gen.` before the extension = generated, never edited by hand; everything else is hand-written.
- **English only.** After a trade term that a worker reads or hears, add the Croatian term in quotes: `wall chasing ("štemanje")`. Never a second, Croatian version of a document.
- **Two deliveries from the same data:** pages on GitHub, and one print file (a sheet per wall, cut-outs at real size).
- **Modules stay numbered by phase.** One agent works in one module.

## The one rule: positions live only in the model
`04-model/Hrneticka.sh3d` holds every position and size: walls, rooms, furniture, lamps, switches, sockets, the electrician's outlets. Markdown says **what** and **why**, by room name and item code, never where in cm. Scripts read positions from the model by code. If you need a position, go up: this file → `04-model/`. Exception: `02-as-built/as-built.md` keeps the distances measured from Zel's photos (evidence; the model copies them).

Decisions are written once, in their current state, in the file that owns them. Reasons and history go in the module's `journal.md` (Zel: "Not every decision needs a separate MD file; grep the journals for the why").

## Rooms (canonical names, everywhere)
| Name | Code | Architect's name |
|---|---|---|
| Living room (with kitchen and dining) | `living` | Kuhinja i dnevni boravak |
| Hall | `hall` | Hodnik (entrance part) |
| Corridor (the hall's narrow south arm) | `corridor` | Hodnik (south part) |
| Master bedroom | `masbed` | Spavaća soba 1 |
| Master bathroom | `masbath` | Kupaonica 2 |
| Guest bathroom | `guesbath` | Kupaonica |
| Technical room | `tech` | Praonica |
| Kid room (Sara's) | `kid` | Spavaća soba 3 |
| Guest room | `guest` | Spavaća soba 2 |
| Terrace | `terrace` | Terasa 9 |
| Balcony | `balcony` | Terasa 10 |

## Item codes: `room-what-number`
- **what:** lights `wall-light`, `ceiling-light`, `spot`, `pendant`, `picture-light`, `led-strip`, `shelf-light`, `mirror-light`, `floor-lamp`, `table-lamp`; electrics `socket`, `switch`, `button`, `thermostat`, `intercom`, `hub`, `display` (a wall touch display), `presence` (a presence sensor on its USB-C box), `cable-end` (a cable for something else, e.g. a closet light).
- **number:** 1, 2, … in the order the items were created. Never renumbered, never reused; a removed item is written as "removed".
- Examples: `kid-wall-light-2`, `living-pendant-1`, `masbath-mirror-light-2`, `tech-cable-end-1`.
- The same code is used in the model, plan, `lights.md`, `boxes.md`, the room pages, the shopping list and notes. Old labels (16, A13, D, M1b, DA …) are gone: `git log` has the old table `05-works/old-codes.md`.
- A new item: the next free number for its room and type.

## Change a light or a box (checklist)
1. **Model (where):** move or add it in `04-model/Hrneticka.sh3d`. A light is several objects with the same code: the fixture pieces (`<code> – …`), its light sources (`<code>: up`, `: down` …) and, if the electrician must make a new outlet, the invisible marker `<code>: outlet`; boxes also have a visible `<code> – front: …` (group FINISHED FRONTS). Move all of them. Then the plan PNG (`04-model/README.md`).
2. **Design (why):** `03-design/design.md`, if Zel's wish or the decision for the room changes.
3. **Table (what):** its row in `05-works/lights.md` or `05-works/boxes.md`: product, bulbs, level per step, dimmer or module, feed, work, open decisions, render group and lamp type. A new product also needs a row in `06-shopping/products.md`.
4. **Generate:** `<venv>/bin/python 05-works/scripts/rooms.py` (room pages and drawings), then `<venv>/bin/python 05-works/scripts/sheets.py` (print file) and `python3 06-shopping/scripts/shopping.py` (shopping list). Fix every WARNING. The scripts print the counts (points for the electrician, GU10 bulbs, total €): check them against what you meant to change.
5. **Smart home:** `05-works/smart-home.md` only if a rule or the control idea changes (not for one light).
6. **Renders (only if Zel asks):** `07-blender/scripts/make_lights.py` reads the column "Render" of `lights.md`; a new lamp type needs its data in `07-blender/groups.json`.
7. **Commit:** the pre-commit hook rebuilds `04-model/Home.gen.xml`; bump the version line of every hand-written document you changed.

## Modules (numbered by phase)
| Folder | What |
|---|---|
| `01-building/` | Architect and engineer documents: what they say, known errors (files in `private-building-docs`, never public) |
| `02-as-built/` | The flat today: fixed facts, as-built wall points, site photos |
| `03-design/` | `design.md`: Zel's wishes and the decisions, one section per room |
| `04-model/` | The Sweet Home 3D model (source of truth for positions), its readable copy `Home.gen.xml`, plan |
| `05-works/` | The work, room by room: `lights.md`, `boxes.md` → room pages with wall drawings (`rooms/`); smart home |
| `06-shopping/` | `products.md` (link, shop, price) → shopping list, counted from the rows of `lights.md` and `boxes.md` |
| `07-blender/` | Lighting pipeline (renders on request only) |
| `08-renders/` | Render results (written by 07) |
| `09-mixer/` | Web app: light mixer |
| root | `AGENTS.md`, `OPEN-DECISIONS.md`, `README.md` (public landing: GitHub Pages shows it as the home page), `pipeline.md` (diagram: what is made by hand, what is generated from what), `Renders/blender-lighting/light-mixer.html` (forwarding page for the old mixer link; keep), `render/` and `private/` (ignored) |

**Working in parallel:** one agent per module; it edits only its own folder. A change that crosses modules runs in the checklist order. Commit per module; `git pull --rebase` before `git push`.

**`pipeline.md`:** when you add, remove or rename a script or a generated file, update the diagram in `pipeline.md` in the same commit.

**Renders only on request.** A model, works, shopping or mixer change never starts Blender (a full render takes about 32 min).

## Current state (2026-12-04)
- **Model** `04-model/Hrneticka.sh3d` (one file; git keeps history). Codes and canonical names since 2026-11-30; four rooms renamed on 2026-12-03 (Zel): Bedroom → Master bedroom (`masbed`), Bedroom bathroom → Master bathroom (`masbath`), Bathroom → Guest bathroom (`guesbath`), Laundry → Technical room (`tech`); old → new codes in `05-works/old-codes.md`. Render views and files renamed with them.
- **Render set v28** (2026-12-04, full, Zel asked): the whole current model, now with the finished fronts (Shelly fronts and frames, VIMAR plates, USB-C plates and the 8 presence sensors, the black wall display; group FINISHED FRONTS); 63 renders, 64 samples, 13:36–14:06. Mixer `09-mixer/light-mixer.html` → `08-renders/mixer-data.gen.js`: 3 groups (ambient, ceiling, day), 20 views plus top view and lux map. **Fixed names since 2026-12-04 (Zel):** `08-renders/luxmaps.gen.png`, `lux-table.gen.md`, `mixer-data.gen.js`; every view shows a stamp "v28 (2026-12-04 13:37)" = when it was last rendered (`08-renders/render-state.gen.json`); comparison sheets and `index.html` dropped. Next render: `07-blender/scripts/render_version.sh [samples] [--full|--keep-day]` (becomes v29), then `<venv>/bin/python 07-blender/scripts/mix.py`.
- **Control scheme (Zel, 2026-12-01):** room groups with one up/down pair per door (up = next brighter scene); living group = Living room + Hall + Corridor, 4 steps; other rooms 2; Terrace and Balcony groups; master "all off" + living up/down at hall-switch-2 (by the front door, handle side); hall-switch-3 = Guest bathroom (light + fan); no switches inside the bathrooms; Terrace pairs at living-switch-2 and kid-switch-2 (Zel, 2026-12-02); no bed buttons in the Kid and Guest rooms; Shelly Wall Display X2i (living-display-1); Shelly Wall Switch fronts (beds: VIMAR 09066 push-buttons in the existing boxes); shutters = Shelly 2PM per motor (point 9 decided). `05-works/smart-home.md`.
- **Consultant offer (2026-12-02) and Zel's decisions of 2026-12-03:** corrections requested (draft reply in `private/`, never published). 8 × Shelly Presence Gen4 (`<room>-presence-1`), each above a VIMAR 09292.C USB-C box fed from the box below; Rule A: in the Master bedroom, Kid room and Guest room presence never turns a light on. Shelly frames per box (14 × 1-gang, 3 × 2-gang); the builder fits all other plates after the second painting (end of Dec). Dimmer Gen3 (Gen4 sold out). Leak sensor Shelly Flood Gen4. "All off" = lights + shutters; Daikin, TV and DIRIGERA integration later. The room pages draw the front of every box.
- **Hub and radios (Zel, 2026-12-02):** Home Assistant Green in the Technical room (tech-hub-1); Matter and Wi-Fi first, Zigbee stick only a backup. Consultants: devices, Home Assistant setup, the layout for the electrician, and a check of the shopping list; Zel's electrician: implements it (all wiring and boxes); Zel: lamps and bulbs.
- **Room pages (2026-12-04, simplification stage 3):** `05-works/rooms/<room>.gen.md`, 11 rooms, written by `05-works/scripts/rooms.py` from the model, `lights.md` (54 lights) and `boxes.md` (51 boxes). 57 points for the electrician: 26 new, 20 existing ones that change, 11 wait (living-display-1 box, the picture lights and their 24 V boxes, tech-cable-end-1, tech-hub-1, masbath-mirror-light-2). They replace the electrician PDF, the consultants' brief, `light-points.md`, `electrician-points.md` and `old-codes.md` (all in `git log`). The consultants get a link to `05-works/smart-home.md` and the room pages. **Print file** `05-works/print.gen.pdf` (`scripts/sheets.py`): 30 A4 wall sheets and 19 sheets with 57 cut-outs at real size; sizes from the model's `<code> – front: …` pieces and lamp bodies.
- **Wall material:** worked out per stretch of wall from the model: a room of the flat behind = drywall ("knauf"), anything else = concrete (rule from the architect's plan; `02-as-built/as-built.md`, "Walls"). Two places differ from the old electrician list: `OPEN-DECISIONS.md` item 27.
- **Picture lights:** Paulmann Xana 24 V (Zel, 2026-12-01): power supply + Shelly Plus RGBW PM in a flush box next to the feeding socket; living-picture-light-1 shares the TV shelf's power supply and Shelly.
- **Smart home:** `05-works/smart-home.md`, open points 6–14 (same numbers as `OPEN-DECISIONS.md`; 5 and 8–12 decided). Boxes are VIMAR Neve Up (Italian, about 50–80 mm deep); fronts become Shelly Wall Switch 1 / 2 / 4 with Shelly frames. Sections 4–6 (switches, room groups, devices) moved to `boxes.md`, `lights.md` and the shopping list.
- **Bedside lights (Master bedroom):** Philips Wyatt 2× GU10, bar upright, one head up, one down (Zel, 2026-12-01, 2026-12-02); bought in person at Art Rasvjeta after checking the heads. **Reading lights** guest-wall-light-1, kid-wall-light-1: IKEA NYMÅNE up/down, no shielding (Zel, 2026-12-04; model, plan v39).
- **Shopping list:** `06-shopping/shopping-list.gen.md`, about 4,550 €, 31 GU10; counted by `06-shopping/scripts/shopping.py` (Shelly EU store prices of 2026-12-03, the rest of 2026-11-29). 2 of the 13 shutter modules are not matched to a switch box yet (`products.md`, second table; item 15).
- **Next:** Zel prints the file and walks the flat (Inge, brother, electrician); then he sends the corrections with links to `smart-home.md` and the room pages to the consultants; site visit: measure the boxes (`OPEN-DECISIONS.md` item 15). Repo: stage 5 (shorter texts) and stage 6 (merge `simplify` into `main`).

## Owner rules (Zel)
- Ask for confirmation before any drastic change to models or files. Propose a before → after list with the evidence for each item, then wait.
- **When sources conflict, trust them in this order:**
  1. Zel's latest site photos with measurements (`02-as-built/photos/`);
  2. architect and engineer drawings (`01-building`);
  3. old files, the marketing catalogue and screenshots.
- If a conflict can't be settled by evidence, list it and ask. Never pick silently.
- Short answers, metric units, options labelled A/B/C, steps 1/2/3.
- **No version numbers in file names** for the model, plan and electrician files: one file each, git keeps history. Render outputs too (`08-renders/luxmaps.gen.png`, `lux-table.gen.md`, `mixer-data.gen.js`): the set number is only a stamp per view.
- **Versions inside the files** (Zel, 2026-11-30): the hand-written documents (plan PNG title, `design.md`, `smart-home.md`, `as-built.md`, `OPEN-DECISIONS.md`) carry a line `**Version:** v26 (2026-11-30)` at the top. Each file counts on its own: +1 and today's date when its content changes. All started at v26 on 2026-11-30 (after the v25 render and electrician set).
- **Naming (2026-11-28):** no "S15" in file names, page titles or the repo name. Internal code names (`S15Tool.java`, `s15_blender.py`) stay.
- **Commit and push by default** when a task is finished (Zel, 2026-11-28).

## Environment
- Everything runs on the Mac in Claude Code's Bash: Java (`/opt/homebrew/opt/openjdk`), Blender 5.3 (Metal GPU, Apple M4), git, `gh` (logged in as ZSvedic), `pdftoppm`/`pdfunite`, ImageMagick, headless Chrome.
- The repo is `~/LOCAL/CODE-2026/Hrneticka-flat/` and holds everything the design needs. The Drive root `My Drive/Zeljko/Real estate/Hrneticka/` keeps only private matters (contracts, land registry, prices, the untrimmed building PDFs, the shopping-links Google Doc); its `Interior-design` shortcut points to the repo.
- **Git hook:** `04-model/scripts/sync_model.sh` must be the pre-commit hook (`ln -sf ../../04-model/scripts/sync_model.sh .git/hooks/pre-commit`). It rebuilds `04-model/Home.gen.xml` from the .sh3d and refuses a commit that edits that file by hand.
- Every `.py` file you create or edit starts with one comment line: `# One-time file, converts X to Y, last modified by <model> on yyyy-mm-dd hh:mm` (Zel, 2026-11-30).
- System `python3` has no libraries. `plan_svg.py`, `rooms.py`, `sheets.py` and `mix.py` need a venv with matplotlib, pillow, numpy and opencv-python-headless (make one in the session scratchpad).
- Long jobs: run Blender in the background with `caffeinate -i` and wait for the task notification.
- Place: Zagreb, Stenjevec. Plan north (up, −y) points to bearing 25°.

## Publishing (GitHub, public)
- Repo `github.com/ZSvedic/Hrneticka-flat`, branch `main`; GitHub Pages at `https://zsvedic.github.io/Hrneticka-flat/`. Zel sends that link to people.
- Everything that `.gitignore` doesn't list becomes public on push, journals included. Keep private matters out (no keys, e-mail addresses). Door and lock photos are fine (Zel, 2026-11-30).
- **Never publish:** `render/`, `private/`, `04-model/scripts/jars/`, `07-blender/lights.json`, `*.exr`, `*.blend`, building documents (they go in `private/building-docs/`), anything from the Drive root (contracts, prices). Photos may keep their GPS (Zel, 2026-11-30); check that they show no people or readable papers.
- **To update:**
  1. `git status`: check nothing private is listed.
  2. `git add -A && git commit && git push`.
  3. Wait until `gh api repos/ZSvedic/Hrneticka-flat/pages/builds/latest` says `built` (an until-loop, not a chained sleep).
  4. `curl` the site and the mixer for 200.
