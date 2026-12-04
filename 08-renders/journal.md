

## 2026-12-04: render set v28 (full)
- `mix.py`: compare-v28 sheets (20 views), luxmaps-v28.png, lux_table-v28.md, mixer-data-v28.js (4.8 MB, 22 views). The model now shows the finished fronts and the presence sensors (`04-model/journal.md`). v26 and v27 files kept until Zel says to delete them.

## 2026-12-04: v26 and v27 files deleted (Zel)
- 46 files (2 × 20 comparison sheets, lux maps, lux tables, mixer data) removed; git history keeps them. Root `README.md` picture and module README now point at v28.

## 2026-12-04: fixed names, no comparison sheets (Zel: KISS)
- What: `luxmaps.png`, `lux-table.md`, `mixer-data.js` replace the `-v28` files (same v28 renders, re-mixed); the 20 `compare-v28_*.jpg` sheets are deleted and no longer made. New `render-state.json`: the last set's number and per view the set and time it was last rendered; the stamp shows in the mixer, on the lux maps and in the lux table.
- Why: Zel, 2026-12-04: KISS; one name per file, git keeps the history.
- Next: the next set overwrites these files; nothing to delete by hand any more.

## 2026-12-04: simpler repo, stage 1: moves and renames only (Zel)
- What: generated files carry `.gen.`: `luxmaps.gen.png`, `lux-table.gen.md`, `mixer-data.gen.js`, `render-state.gen.json` (same v28 content).
- Why: Zel wants the repo simpler and easy to follow by links. The name now says the kind of file: `scripts/` = the agent's tools, `.gen.` = generated, the rest hand-written (`AGENTS.md`, "Goals of this repo"). No content changed; every script gives the same output as before.
- Next: nothing.
