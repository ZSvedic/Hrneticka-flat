# 01-building: architect and engineer documents

The building as designed. The documents are in the repo's **`private/building-docs/`** (git-ignored: never public). The designers' copyright notices forbid copying them, and Elektroplan's says so on every page. This folder holds only what they say, where they are, and where the flat as built differs.

Trust order: the site photos (`02-as-built`) beat these documents; these beat old files, the marketing catalogue and screenshots.

## Where the documents are (`private/building-docs/`)
Trimmed 2026-11-30 to the pages used for the interior design. Pages with private data (owner lists with OIBs and addresses, a contact's phone number) are gone. The untrimmed originals stay on Drive (`Building-docs/`).

| File | What |
|---|---|
| `S15-architect-plan.pdf` / `.png` | Architect plan of the flat, vector, 1:50, cropped from p. 4 of `Hrneticka-all-floors.pdf` |
| `Hrneticka-all-floors.pdf` | Architect plans of all floors (4 pp) |
| `Mapa-III-elektro-extract.pdf` | Electrical project, 5 pp: **p. 1** = orig. p. 22 technical text (conductors, switch heights); **p. 2** = orig. p. 56 flat plan with a circuit number at every point; **pp. 3–4** = orig. pp. 61–62 flat boards (+RS); **p. 5** = orig. p. 74 legend |
| `Electrical Installation Plan S15.png` | Orig. p. 56 as a picture (lights and sockets) |
| `Zeljko-lights-v1.png` | Orig. p. 56 with Zel's first light marks (red circles) |
| `Mapa-1-arhitektura-extract.pdf` | Architect project, 18 pp: **pp. 1–7** = orig. pp. 44–50 technical description; **pp. 8–10** = orig. pp. 128–130 layer build-ups (floors, roofs, walls); **p. 11** = orig. p. 131 site plan (plan north, up/−y, points to bearing 25°, NNE); **p. 12** = orig. p. 140 penthouse floor plan; **pp. 13–14** = orig. pp. 141–142 sections; **pp. 15–18** = orig. pp. 143–146 façades |
| `Mapa-1-layers-roofs.png`, `Mapa-1-layers-balconies.png`, `Mapa-1-section.png` | Screenshots from Mapa 1: roof K1/K2 and balcony B1 build-ups, a section |
| `Gradevinska-1st-page.jpg` | Building permit, p. 1 |
| `Katalog stanova Hrneticka.pdf`, `S15-tlocrt-povrsine-soba.png` | Developer's sales catalogue and the flat's room-area sheet |

## Known errors in the documents
- **Guest bathroom door:** in the north wall, from the hallway, 70 wide. The architect and electrical plans both show it in the east wall.
- **Living → terrace door:** 300×240 with two panels; the plan shows three.
- **Light points:** the as-built ceiling points differ from the count on the electrical plan (see `02-as-built/as-built.md`). The kitchen, living and dining points match the plan in position (dining checked 2026-11-30 against Zel's measurement); check the plan first before asking for a site measurement.
- **Switch boxes:** the project does not say whether they have a neutral (orig. p. 22: single P conductors in conduits; neutral and PE "to every consumer"). See `05-works/smart-home.md`, open point 4.

## Coordinate mappings (verified 2026-11-18)
Model coordinates: cm, y points south; the anchor is the living room NE inner corner (1464.71, 305.88). Room inner faces: `04-model/README.md`.
- Architect plan PDF points → model: `pt_x = 843.6 + (x − 1464.71)·0.56693`, `pt_y = 207.7 + (y − 305.88)·0.56693`.
- Electrical plan (extract p. 2 = orig. p. 56, page rotation set to 0): `x = 32.08 + (Y − 595.08)/0.28346`, `y = 296.88 + (621.36 − X)/0.28346`.

## Files
| File | What |
|---|---|
| `journal.md` | Work log of this module |
