# 05-works: planned installation work

What gets drilled, chased, wired and made smart: new wall-light points, feeds from the nearest socket, switch modules, the hub, and the files for the electrician. Every point has a code `room-what-number` (e.g. `kid-wall-light-2`); positions live only in the model (`04-model/Hrneticka.sh3d`).

| File | What |
|---|---|
| `light-points.md` | Every light by code: what it is, product, control and group, decided or waiting |
| `smart-home.md` | Smart-home decisions (Zel, 2026-11-29), known facts, open points 1–10, circuits, switches and modules, per-room scenes, device list |
| `old-codes.md` | Old labels (1–21, A16, D, M1b, DA, TB1 …) → codes, for printouts v22–v25 |
| `Hrneticka-elektricar.md` | Outlet list for the electrician, Croatian (readable on GitHub); the issue number is inside |
| `Hrneticka-elektricar.pdf` | **The one file for the electrician**: the list, the plan with cable routes from the feeding socket, the wall elevations |
| `electrician.py` | Writes both from its point table `POINTS` and the model |
| `journal.md` | Work log of this module |

## Electrician files
From the repo root: `<venv>/bin/python 05-works/electrician.py 04-model/Hrneticka/Home.xml <issue>` (`04-model/Hrneticka/` is the unzipped model). Needs headless Chrome and `pdfunite`. In-between files go to `render/electrician/` (ignored). Raise the issue number each time the list goes to the electrician.

- Points that wait print as "NE BUŠITI" (don't drill) until their open point is settled: the picture lights (living-picture-light-1, -2, -3, hall-picture-light-1), laundry-cable-end-1 (carpenter), corridor-hub-1 (open point 7), bedroom-bath-mirror-light-2 (open point 10).
- Walls marked "provjeriti" stay so until Zel confirms the material.
- Distances are along the wall to the nearest corner or opening edge, computed from the model.

## Rules
- New wall lights are fed from the nearest socket circuit: no new cables from the board, no cutting the concrete ceiling (Zel, 2026-11-29).
- A point that moves is moved in the model (`04-model`); then regenerate the electrician files. Codes never change.
- The shopping list (`06-shopping`) takes its quantities from `smart-home.md` section 6.
