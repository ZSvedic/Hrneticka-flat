

## 2026-12-04: mixer on v28
- `mix.py` pointed `light-mixer.html` at `mixer-data-v28.js`; `make_site.py v28` rebuilt the index. Checked on localhost:8765: the mixer title says v28, it loads mixer-data-v28.js, no console errors.

## 2026-12-04: fixed data file, stamps, make_site.py removed (Zel: KISS)
- What: `light-mixer.html` loads `../08-renders/mixer-data.js` (fixed; `mix.py` no longer rewrites the page, no branch copies `light-mixer-<tag>.html`). Each picture (views, top view, lux map) shows its stamp in the bottom-right corner, e.g. `v28 (2026-12-04 13:44)`: the set and time that view was last rendered. `make_site.py` deleted: the site's landing page is now the root `README.md` (the lead removes `index.html`). Checked with headless Chrome (file://): the bed-wall view and the lux map draw with their stamps, the lux table fills in.
- Why: Zel, 2026-12-04: KISS, fixed names, no comparison sheets.
- Next: nothing.

## 2026-12-04: simpler repo, stage 1: moves and renames only (Zel)
- What: `light-mixer.html` loads `../08-renders/mixer-data.gen.js`; checked in the browser (22 views, no errors).
- Why: Zel wants the repo simpler and easy to follow by links. The name now says the kind of file: `scripts/` = the agent's tools, `.gen.` = generated, the rest hand-written (`AGENTS.md`, "Goals of this repo"). No content changed; every script gives the same output as before.
- Next: nothing.
