# 09-mixer: journal

Why things are the way they are in this folder. The full journal up to 2026-12-04 (every step, every version): [old journal](https://github.com/ZSvedic/Hrneticka-flat/blob/44eab2904cb3888c03ccbbf9d32c9d03516c112d/09-mixer/journal.md).

## Decisions in force, and why
- **One page, one fixed data file** (Zel, 2026-12-04: keep it simple): `07-blender/scripts/mix.py` writes only the data, never the page. Why: a new render set needs no change here.
- **A stamp on every picture:** the set and time that view was last rendered. Why: file names carry no set number.
- **Must work on a phone** (Zel, 2026-11-28: iPhone 15 Plus, Chrome).

## Looked at and not chosen
- **Extra copies of the page** (one per tagged render set): dropped.
- **A script that built the site's start page:** deleted (2026-12-04). The start page is the root [`README.md`](../README.md).

## Log
New entries go here, newest at the bottom: date, what, why, what's next.

### 2026-12-04: the repo was simplified
- `light-mixer.html` loads `../08-renders/mixer-data.gen.js`. Checked: 22 views, no errors.
