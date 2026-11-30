# 07-blender journal

Newest at the bottom. History before 2026-11-29: `../journal-archive.md`.

## 2026-11-29: module created (reorg, Zel option A)
- Moved here from `Claude-tools/blender/` plus `cams.txt`. Rule: renders only on Zel's request. `mix.py` now writes `08-renders/mixer-data-<tag>.js` and points `09-mixer/light-mixer.html` at it (6 s on the v25 raw renders).

## 2026-11-30: codes and canonical names (plan v3.1)
- README: lamps are named `<code>: <part>`; `make_lights.py` takes lamp set and role from the code (`RULES`). Views `11-kid-room` and `28-kid-room-from-south-door` (renamed from `…-sara…`).
- The model is one file, `04-model/Hrneticka.sh3d`; a render set keeps its own tag (`v25`). Ambient group listed with codes.
- README step 1: `render_version.sh` copies the model to `render/blender/in/Hrneticka-<tag>.sh3d` per set, for `rerender.py`'s diff.
