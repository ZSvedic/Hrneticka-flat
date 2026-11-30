# 01-building: architect and engineer documents

The building as designed. The documents are **private and stay on Drive** (`My Drive/Zeljko/Real estate/Hrneticka/`): never copy them into this public repo. This folder holds only what they say, where they are, and where the flat as built differs.

Trust order: the site photos (`02-as-built`) beat these documents; these beat old files, the marketing catalogue and screenshots.

## Where the documents are (Drive)
| File | What |
|---|---|
| `Building-docs/S15-architect-plan.pdf` | Architect plan of the flat, vector, 1:50, cropped from p. 4 of `Hrnetička-all-floors.pdf` |
| `Building-docs/Mapa III_Elektrotehnički projekt.pdf` | Electrical project: p. 22 technical text (conductors, switch heights), p. 56 flat plan with a circuit number at every point, p. 62 board +RS2, p. 74 legend |
| `Building-docs/Electrical Installation Plan S15.png` | p. 56 as a picture (lights and sockets) |
| `Mapa 1_arhitektura`, p. 131 | Site plan: plan north (up, −y) points to bearing 25° (NNE) |

## Known errors in the documents
- **Guest bathroom door:** in the north wall, from the hallway, 70 wide. The architect and electrical plans both show it in the east wall.
- **Living → terrace door:** 300×240 with two panels; the plan shows three.
- **Light points:** the as-built ceiling points differ from the count on the electrical plan (see `02-as-built/as-built.md`). The kitchen, living and dining points match the plan in position (dining checked 2026-11-30 against Zel's measurement); check the plan first before asking for a site measurement.
- **Switch boxes:** the project does not say whether they have a neutral (p. 22: single P conductors in conduits; neutral and PE "to every consumer"). See `05-works/smart-home.md`, open point 4.

## Coordinate mappings (verified 2026-11-18)
Model coordinates: cm, y points south; the anchor is the living room NE inner corner (1464.71, 305.88). Room inner faces: `04-model/README.md`.
- Architect plan PDF points → model: `pt_x = 843.6 + (x − 1464.71)·0.56693`, `pt_y = 207.7 + (y − 305.88)·0.56693`. Tool: `overlay_architect.py <Home.xml> <out.png>` (expects `arch300.png`, a 300 dpi render of the plan, in the current folder).
- Electrical plan (Mapa III p. 56, page rotation set to 0): `x = 32.08 + (Y − 595.08)/0.28346`, `y = 296.88 + (621.36 − X)/0.28346`. Tool: `electrical_grid.py` (opens the PDF by a relative Drive path; fix the path before use).

## Files
| File | What |
|---|---|
| `overlay_architect.py` | The model drawn over the architect plan, to check positions and wall materials |
| `electrical_grid.py` | The electrical plan with a model grid on it |
| `journal.md` | Work log of this module |
