# 07-blender journal

Newest at the bottom. History before 2026-11-29: `../journal-archive.md`.

## 2026-11-29: module created (reorg, Zel option A)
- Moved here from `Claude-tools/blender/` plus `cams.txt`. Rule: renders only on Zel's request. `mix.py` now writes `08-renders/mixer-data-<tag>.js` and points `09-mixer/light-mixer.html` at it (6 s on the v25 raw renders).

## 2026-11-30: codes and canonical names (plan v3.1)
- README: lamps are named `<code>: <part>`; `make_lights.py` takes lamp set and role from the code (`RULES`). Views `11-kid-room` and `28-kid-room-from-south-door` (renamed from `…-sara…`).
- The model is one file, `04-model/Hrneticka.sh3d`; a render set keeps its own tag (`v25`). Ambient group listed with codes.
- README step 1: `render_version.sh` copies the model to `render/blender/in/Hrneticka-<tag>.sh3d` per set, for `rerender.py`'s diff.

## 2026-12-01: render set v26 (full, Zel asked)
- What: lamp data brought up to the model before rendering. `groups.json` `piclight`: Paulmann Xana 24 V, 420 lm per 35 cm bar, 2700 K (each bar = 2 model sources × 4 = 8 sources of 52.5 lm; was an assumed 600 lm/m). `make_lights.py`: bedroom-wall-light-2, -3 (Philips Wyatt) are `gu10` (IKEA LEDARE data) instead of `shield`; a new table `OFFSET` moves a source that sits inside its fixture out of the body: shielded lights +6/−7 as before, Wyatt heads +4.5/−5 cm (the model's sources are inside the 5.5 × 5.5 × 9.5 heads and would be blocked). bedroom-floor-lamp-1 is gone from the model, nothing to change. The new markers (`living-display-1: outlet`, `<code>: 24 V box`) are invisible furniture, not `<light>`s: make_lights.py and the OBJ export skip them. All 555 sources classified; groups unchanged. `mix.py`: the sheet text lists Xana as real lamp data. README: tag v26, `OFFSET`, real lamp data.
- Render: `render_version.sh v25 v26 64 --full`, 63 renders (20 views + top view, 3 groups), 19:24–19:54 (30 min). Ambient 19,762 lm (v25: 19,210), ceiling 20,058 lm. Bedroom ambient median 98 → 79 lx (floor lamp out); living room 65 → 76 lx (brighter picture lights).
- Known: `s15_blender.py` removes small meshes (< 6 cm) near light sources as SH3D light markers; this also drops a few end caps and arm-end faces of the Xana bars (seen in a check of the OBJ, not visible at sheet size).
- Next: Zel looks at v26; the v25 files in `08-renders` are deleted after his OK.

## 2026-12-02: render set v27 (two views, Zel asked)
- Zel: the Bathroom mirror has light only on the right. Cause: the LED edge was invisible spots that shine straight into the room, so the only lit thing was the niche step 8 cm right of the mirror; and frame.obj's picture sheet covered the mirror glass. Now `s15_blender.py` builds the LED edge (role `mirrorbar`) as small one-sided glowing plates with the same lumens, and the "Picture" sheet of a mirror is mirror too (tolerance of the mirror points 30 → 10 cm, so the Corridor's photo frame behind the wall is not caught).
- `render_version.sh`: new `VIEWS=` (only the named views, all other renders linked). Set v27 = v26 + `17-bedroom-bed-wall` and `30-bathroom-vanity`, 64 samples. rerender.py can't see the skipped stale views: the next set needs `--full`.

## 2026-12-03: room rename (Zel)
- Bedroom → Master bedroom (`masbed`), Bedroom bathroom → Master bathroom (`masbath`), Bathroom → Guest bathroom (`guesbath`), Laundry → Technical room (`tech`). Item codes keep type and number (e.g. bedroom-wall-light-2 → masbed-wall-light-2); full old → new table in `05-works/old-codes.md`. Earlier entries in this journal keep the old names.
- `groups.json`: room boxes `masbed`, `masbath`, `guesbath`, `tech`; lamp role `laundrywall` → `techwall`; view ids renamed in `cams.txt` and `groups.json` (`09-guest-bathroom`, `10-master-bathroom`, `17-master-bedroom-bed-wall`, `21-master-bedroom-nw-corner`, `25-technical-room-from-door`, `26-technical-room-from-terrace-door`, `27-master-bedroom-from-bed`, `29-master-bathroom-vanity`, `30-guest-bathroom-vanity`). `make_lights.py` RULES/OFFSET and `mix.py` lux rows. Raw renders in `render/blender/out` renamed too; the next set still needs `--full` (its input model copy has the old names).
