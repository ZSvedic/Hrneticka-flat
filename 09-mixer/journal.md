# 09-mixer journal

Newest at the bottom. History before 2026-11-29: `../journal-archive.md`.

## 2026-11-29: module created (reorg, Zel option A)
- `light-mixer.html` is the app itself (was `mixer_template.html`); it loads `../08-renders/mixer-data-v25.js`. `Renders/blender-lighting/light-mixer.html` forwards here with `#view=` (checked in the browser, no console errors). `make_site.py` moved here; the index links `09-mixer/`, `08-renders/` and the latest `04-model` plan.

## 2026-11-30: codes and canonical names (plan v3.1)
- README: `make_site.py` uses the plan `04-model/Hrneticka-plan.png` (no model version); the mixer title shows the render set's tag (`v25`).

## 2026-12-01: render set v26; smart-home brief link
- `mix.py` pointed `light-mixer.html` at `../08-renders/mixer-data-v26.js`; `make_site.py v26` rebuilt `index.html`. Checked on `localhost:8765`: title "Hrnetička lighting – v26", bedroom view loads, no console errors.
- `make_site.py`: the index's note line (lux maps, floor plan) now also links "Smart-home brief for consultants (PDF)" → `05-works/smart-home-brief.pdf` (coordinator's request; the PDF is committed by 05-works).

## 2026-12-02: render set v27
- `mix.py v27` and `make_site.py v27`: mixer and index point to v27 (two new views, the rest v26).

## 2026-12-03: room rename (Zel)
- Bedroom → Master bedroom (`masbed`), Bedroom bathroom → Master bathroom (`masbath`), Bathroom → Guest bathroom (`guesbath`), Laundry → Technical room (`tech`). Item codes keep type and number (e.g. bedroom-wall-light-2 → masbed-wall-light-2); full old → new table in `05-works/old-codes.md`. Earlier entries in this journal keep the old names.
- `make_site.py v27`: index rebuilt with the new view names. Checked on localhost:8765: mixer opens at `#view=17-master-bedroom-bed-wall`, new labels, no console errors.
