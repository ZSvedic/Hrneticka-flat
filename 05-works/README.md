# 05-works: planned installation work

What gets drilled, chased, wired and made smart: new wall-light points, feeds from the nearest socket, switch modules, the hub, and the files for the electrician. Every point has a code `room-what-number` (e.g. `kid-wall-light-2`); positions live only in the model (`04-model/Hrneticka.sh3d`).

| File | What |
|---|---|
| `rooms/<room>.gen.md` | **A page per room** (sample: [Kid room](rooms/kid.gen.md)): how it works, plan, the four walls with every box and light, parts. Written by `scripts/rooms.py` |
| `lights.md`, `boxes.md` | **The data for the room pages:** one row per light, one row per box. Edit these by hand, then run `<venv>/bin/python 05-works/scripts/rooms.py`. So far the Kid room only; the other rooms follow, and then the older files below go |
| `light-points.md` | Every light by code: what it is, product, control and group, decided or waiting |
| `smart-home.md` | Smart-home decisions (Zel, 2026-11-29), known facts, open points 5–14, 5 and 8–12 decided (numbered as in `OPEN-DECISIONS.md`), circuits, switches and modules, per-room scenes, device list |
| `smart-home-brief.md` / `.pdf` | **For the smart-home consultants** (English): the control idea, room groups and their up/down steps, the numbered switch places with a plan (`smart-home-brief-plan.png`), lights per group, modules, devices, what we ask. The switch list and the plan are written by `scripts/brief.py` from the model; the rest is written by hand from `smart-home.md` |
| `scripts/brief.py` | Writes the brief's switch list, plan PNG and PDF: `<venv>/bin/python 05-works/scripts/brief.py 04-model/Hrneticka.sh3d` (headless Chrome) |
| `old-codes.md` | Old labels (1–21, A16, D, M1b, DA, TB1 …) → codes, for printouts v22–v25 |
| `Hrneticka-elektricar.md` | Outlet list for the electrician, Croatian (readable on GitHub); version and date inside, e.g. "v26 (2026-11-30)" |
| `Hrneticka-elektricar.pdf` | **The one file for the electrician**: the list, the plan with cable routes from the feeding socket, the wall elevations, the box front views (`scripts/boxes.py`) |
| `electrician-points.md` | **The electrician data**, one row per code: Croatian description, wall material, feeding socket, control, status, frame, note; plus the feeding sockets (circuit) and the 24 V sources. Edit it by hand; how to add a point is at its top |
| `scripts/electrician.py` | Writes both: positions from the model, the text per code from `electrician-points.md` |
| `scripts/boxes.py` | Front view of every switch, socket, USB-C and display box (width in modules, Shelly fronts 70×70, modules behind, plate or frame, height, distance to the nearest corner or door; red = doesn't fit, orange "?" = box not measured). Positions from the model, box contents from its table `BOX`. Called by `scripts/electrician.py` (Croatian pages) and `scripts/brief.py` (English pages); alone: `<venv>/bin/python 05-works/scripts/boxes.py 04-model/Hrneticka.sh3d hr\|en <out.pdf> "v43 (date)"` |
| `journal.md` | Work log of this module |

## Terms
English words on the room pages, with the Croatian word a worker uses. `scripts/rooms.py` adds the Croatian word in quotes.

| English | Croatian |
|---|---|
| wall chasing | štemanje kanala |
| drywall | gips-karton |
| concrete | beton |
| check | provjeriti |
| new flush box | nova podžbukna kutija |
| new outlet | novi izvod |

## Electrician files
From the repo root: `<venv>/bin/python 05-works/scripts/electrician.py 04-model/Hrneticka.sh3d <version>` (reads the .sh3d itself, so an unsaved-to-git change is included). Needs headless Chrome and `pdfunite`. In-between files go to `render/electrician/` (ignored). Raise the version by one each time the list changes (v26 → v27); file names stay the same.

**Add or change a point:** 1. put it in the model (`<code>: outlet` marker or the as-built item); 2. add or edit its row in `electrician-points.md` (and its feeding socket in the table "Feeding sockets" if new); 3. regenerate with the next version.

- Points that wait print as "NE BUŠITI" (don't drill) until their open point is settled: living-display-1 (box type), the picture lights (living-picture-light-1, -2, -3, hall-picture-light-1), tech-cable-end-1 (carpenter), tech-hub-1 (exact spot), masbath-mirror-light-2 (open point 14).
- Walls marked "provjeriti" stay so until Zel confirms the material.
- Distances are along the wall to the nearest corner or opening edge, computed from the model.

## Rules
- New wall lights are fed from the nearest socket circuit: no new cables from the board, no cutting the concrete ceiling (Zel, 2026-11-29).
- A point that moves is moved in the model (`04-model`); then regenerate the electrician files. Codes never change.
- The shopping list (`06-shopping`) takes its quantities from `smart-home.md` section 6.
