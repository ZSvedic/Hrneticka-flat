# 08-renders: journal

Why things are the way they are in this folder. The full journal up to 2026-12-04 (every step, every version): [old journal](https://github.com/ZSvedic/Hrneticka-flat/blob/44eab2904cb3888c03ccbbf9d32c9d03516c112d/08-renders/journal.md).

## Decisions in force, and why
- **Fixed file names** (Zel, 2026-12-04: keep it simple): a new set overwrites the old one. Why: git keeps the history; nothing to delete by hand.
- **A stamp per view**, no set number in a name. Why: only changed views are rendered again, so views can differ in age.
- **Sets 26 and 27 deleted** (Zel, 2026-12-04): git keeps them.

## Looked at and not chosen
- **Comparison sheets** (one picture file per view): no longer made (Zel, 2026-12-04).

## Log
New entries go here, newest at the bottom: date, what, why, what's next.

### 2026-12-04: the repo was simplified
- Every file here is generated and says so in its name: `luxmaps.gen.png`, `lux-table.gen.md`, `mixer-data.gen.js`, `render-state.gen.json`.

### 2026-12-04: check after the simplification
- `mixer-data.gen.js` rewritten by `mix.py`: one group label changed, the pictures are the same.

### 2026-12-07: set v29
- A full set from today's model: mixer data, lux maps and lux table rewritten by `07-blender/scripts/mix.py`.

### 2026-12-17: render set v32
- Full set after the model changes of 2026-12-16 (desk 140×60 and its lights, sensors on the blank cover, carbon matt fronts). 63 renders, about 32 min.
