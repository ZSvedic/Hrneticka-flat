# 01-building journal

Newest at the bottom. History before 2026-11-29: `../journal-archive.md`.

## 2026-11-29: module created (reorg, Zel option A)

## 2026-11-30: dining point on the electrical plan
- Overlay of Mapa III p. 56 with the model grid: the dining ceiling point is at (about 910, 535), matching Zel's site measurement; the plan's table is centred on it. The model (v13 on) had placed the pendant over its own table, not on the plan point.

## 2026-11-30: building documents moved into the repo (Zel)
- Drive `Building-docs/` → `private/building-docs/` (git-ignored: Elektroplan's notice forbids copying, Mapa 1 is the architect's work). Mapa 1 trimmed 148 → 18 pp, Mapa III 84 → 5 pp (36 MB → 3.7 MB); the dropped pages included the owner lists (private persons' OIBs and addresses, Mapa 1 pp. 116–118) and a contact's mobile (Mapa III p. 26). README gives the page map (extract page = original page).
- `overlay_architect.py` and `electrical_grid.py` removed (Zel deleted them); the coordinate formulas stay in the README.
- Drive tidied (Zel allowed it): the copied files went to Drive trash; `Building-docs/` keeps only the ZK extract and the untrimmed Mapa 1 and Mapa III.

## 2026-11-30: Zel's cleanup of the module
- Zel moved the public plans into this folder (architect plan PDF/PNG cropped to the flat, electrical plan PNG, room areas, floor section, basement garages) and kept the rest in `private/building-docs/`.
- His Mac alias to the private folder was replaced by a relative symlink `private-building-docs`: git stores only the pointer, and the alias held his username and disk ID.
- README halved. Coordinate formula rechecked on the cropped architect PDF: the anchor still falls on the living NE inner corner.
- Journal restored (Zel had deleted it, then chose to keep one).

## 2026-11-30: codes and canonical names (plan v3.1)
- README: table "Architect's name → canonical name" (Spavaća soba 3 → Kid room, Kupaonica 2 → Bedroom bathroom, Praonica → Laundry, Terasa 9/10 → Terrace/Balcony, …). "Guest bathroom" → Bathroom.
- Coordinate formulas kept: they map PDF points to model cm (tool data, not item positions).

## 2026-11-30: the private-docs link is local only
- The committed symlink `private-building-docs` pointed to a folder that doesn't exist on GitHub; the Pages build failed on it from the 01-building cleanup until now (the site showed the older state). The link is now in `.gitignore`: it still works on Zel's Mac, and the site builds again.

## 2026-11-30 (evening): versions inside files, one open-point numbering
- README: neutral-wire reference now points to `OPEN-DECISIONS.md` item 8 (smart-home open points renumbered 1–10 → 5–14, same as OPEN-DECISIONS).

## 2026-12-03: room rename (Zel)
- Bedroom → Master bedroom (`masbed`), Bedroom bathroom → Master bathroom (`masbath`), Bathroom → Guest bathroom (`guesbath`), Laundry → Technical room (`tech`). Item codes keep type and number (e.g. bedroom-wall-light-2 → masbed-wall-light-2); full old → new table in `05-works/old-codes.md`. Earlier entries in this journal keep the old names.
- README: room-name table updated.

## 2026-12-04: simpler repo, stage 1: moves and renames only (Zel)
- What: images renamed to plain names: `Areas-flat.png`, `Electrical-installation-plan.png`, `Architect-plan.pdf/.png`.
- Why: Zel wants the repo simpler and easy to follow by links. The name now says the kind of file: `scripts/` = the agent's tools, `.gen.` = generated, the rest hand-written (`AGENTS.md`, "Goals of this repo"). No content changed; every script gives the same output as before.
- Next: nothing.
