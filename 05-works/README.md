# 05-works: planned installation work

What gets drilled, chased, wired and made smart: new wall-light points, feeds from the nearest socket, switch modules, the hub, and the files for the electrician.

| File | What |
|---|---|
| `light-points.md` | Every proposed light point (Zel's 17 circles plus later additions): wall, distance, height, fixture, status |
| `smart-home.md` | Smart-home decisions (Zel, 2026-11-29), known facts, open points 1–10, circuits, switch positions and modules, per-room lights, feeds and scenes, device list |
| `Hrneticka-elektricar-vNN.md` | Outlet list for the electrician, Croatian (readable on GitHub) |
| `Hrneticka-elektricar-vNN.pdf` | **The one file for the electrician**: the list, the plan with cable routes from the feeding socket, the wall elevations |
| `electrician.py` | Writes both from its point table `POINTS` (the single source of the points) and the model |
| `journal.md` | Work log of this module |

## Electrician files
`<venv>/bin/python 05-works/electrician.py render/Home-vNN.xml vNN` (repo root; Home.xml from `unzip -p 04-model/Hrneticka-vNN.sh3d Home.xml`). Needs headless Chrome and `pdfunite`. In-between files go to `render/electrician/` (ignored). The file version is the model version it was made from.

- Points marked "wait" print as "NE BUŠITI" (don't drill) until their open point is settled. In v25: 5, 9, 8, 18 (pictures), T (carpenter), HUB (open point 7), M1b (open point 10).
- Walls marked "provjeriti" stay so until Zel confirms the material.
- Distances are along the wall to the nearest corner or opening edge, computed from the model.

## Rules
- New wall lights are fed from the nearest socket circuit: no new cables from the board, no cutting the concrete ceiling (Zel, 2026-11-29).
- A point that moves in the model (`04-model`) moves here too: update `POINTS`, `light-points.md`, then the electrician files.
- The shopping list (`06-shopping`) takes its quantities from `smart-home.md` section 6.
