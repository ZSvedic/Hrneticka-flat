# 01-building: journal

Why things are the way they are in this folder. The full journal up to 2026-12-04 (every step, every version): [old journal](https://github.com/ZSvedic/Hrneticka-flat/blob/44eab2904cb3888c03ccbbf9d32c9d03516c112d/01-building/journal.md).

## Decisions in force, and why
- **Full documents stay private** (Zel, 2026-11-30), in the git-ignored `private/building-docs/`. Why: the electrical designer forbids copying, and the pages cut from the extracts held private persons' data.
- **The link `private-building-docs` is git-ignored** (2026-11-30). Why: a committed link to a folder that GitHub does not have broke the website build.
- **The coordinate formulas stay in [`README.md`](README.md)** although the overlay scripts are gone (Zel, 2026-11-30). Why: they are tool data, not item positions.

## Facts checked once
- **Dining ceiling point:** the electrical plan (Mapa III p. 56), laid over the model with the README formula, shows the same point as Zel's tape measure; the plan's table is centred on it (2026-11-30).
- **Page numbers** quoted in the repo are those of the untrimmed originals (148 and 84 pages; the extracts keep 18 and 5).
- **North:** the site plan (Mapa 1, p. 131, north arrow in the title block) shows the building's long side 25° off east–west. The building description (p. 44) agrees (2026-11-26).
- **Electrical plan (Mapa III p. 56):** symbols only: no cable routes, no number of wires. The circuit number is printed next to each point; the circuit list is on p. 62. Its count for this flat: 12 ceiling points, 2 mirror outlets, 2 Terrace wall lamps.
- **Corridor niche:** the architect's plan draws a closed shaft (28×65) there. As built it is an open niche (IMG_2017, IMG_2015, IMG_2484).

## Log
New entries go here, newest at the bottom: date, what, why, what's next.

### 2026-12-04: the repo was simplified
- The pictures got plain names: `Areas-flat.png`, `Electrical-installation-plan.png`, `Architect-plan.pdf` and `.png`.

### 2026-12-04: check after the simplification
- Six reviewers read the repo again as an electrician, a shopper and so on. Here: one stale pointer in the README corrected.
- The circuit numbers printed on [`Electrical-installation-plan.png`](Electrical-installation-plan.png) are now used: 18 and 19 are the two machines, each with one bathroom socket.
