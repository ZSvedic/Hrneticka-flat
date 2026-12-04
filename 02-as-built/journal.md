# 02-as-built journal

Newest at the bottom. History before 2026-11-29: `../journal-archive.md`.

## 2026-11-29: module created (reorg, Zel option A)
- `as-built.md` from the fixed facts of the old AGENTS.md and the as-built wall-point table of the light-points draft; switch plates not fitted yet (IMG_1958).

## 2026-11-30: dining ceiling point measured (Zel)
- 295 from the west wall, 232 from the north, 238 from the south → model (908, 537). Model v25 assumed (872, 585), the table centre: 60 off (36 east, 48 north).
- Next: Zel picks a fix (move the outlet, offset the pendant, or move the table); then model v26.
- Electrical plan p. 56 checked: same dining point position (within a few cm).

## 2026-11-30: site photos moved into the repo (Zel)
- Drive `Hrneticka-photos/<room>/` → `photos/<room>/` (69 photos, public). The GPS block was removed from the 67 that had one; pixels and the other EXIF (orientation) are unchanged.
- Black boxes over the people in IMG_2034 and IMG_2018. The lock photos IMG_2486–2488 went to `private/as-built-photos/` (no lock hardware in public).

## 2026-11-30: lock photos back, as-built.md shortened (Zel)
- Zel moved IMG_2486–2488 back to `photos/Other/`: door and lock photos are not private. README rule updated.
- `as-built.md` shortened (7.1 → 5.4 KB): facts grouped as shell, electrics, lamps and preferences; the wall-point table is unchanged. Dropped only what other files already hold: Blender as the light tool (`07-blender/README.md`), PILSKOTT lamps, picture lights, closet-light feeds (`05-works/light-points.md`, `03-design/furnishing-notes.md`), the board circuit list (`05-works/smart-home.md` section 2).

## 2026-11-30: codes and canonical names (plan v3.1)
- `as-built.md`: every wall-point item now carries its code (e.g. switch (living-switch-1)), matched to the model's "– as built:" items by room and order; canonical room names (Kid room, Bedroom bathroom, Bathroom, Living room). Measured distances and heights kept.
- Model coordinates removed (dining point (908, 537) vs pendant (872, 585), intercom x 710, AC x 853–937); the model holds them, and the dining offset (36 E, 48 N) stays in the entry above. "v18" and "v13" tags dropped from the hinge and ceiling-point facts.
- README: photo folders are named by canonical room (`Bedroom`, `Kid-room`, `Laundry`).

## 2026-11-30 (evening): versions inside files, one open-point numbering
- `as-built.md`: version line v26 (2026-11-30). Dining point now names its reference walls (west = kitchen side, north, south) and its model item `living-pendant-1 – as built: dining ceiling outlet` (the test reader found no model object for it).

## 2026-11-30 (night): box depths, VIMAR, Hall wall (Zel's photos IMG_2534–2541)
- 8 photos added: Living room IMG_2534–2537, 2540, 2541; Hall IMG_2538, 2539 in `photos/Other/` (where the Hall photos are). GPS blanked with a byte-level script (no exiftool on the Mac); the paper on the floor in IMG_2538 blurred. Zel afterwards: GPS removal is not needed (memory saved; the README rule still says remove it, so ask Zel before changing it).
- `as-built.md` v27: switch range VIMAR Neve Up; box depths read from the tape photos (about 5–8 cm, ±1, oblique views; Zel to correct); blue + green-yellow wires in living-switch-1 and -3 (neutral likely); living-socket-1 is single; Hall north wall is drywall on metal studs (IMG_2538); no socket in Hall or Corridor (IMG_2539).
- Why: the depth decides the switch option (smart-home open point 5 → option 1).

## 2026-11-30 (night): GPS rule dropped
- README: new photos keep their GPS (Zel: removal not needed); the check for people and readable papers stays. Photos already in the repo stay as they are.

## 2026-12-02: v28, Hall switches (Zel + IMG_2474)
- hall-switch-2 and hall-socket-2 by the front door; hall-switch-3 (2 rockers) is the Bathroom light; the "no socket in the Hall" line was wrong. Bed-side boxes described from IMG_2467/2468. Boxes are 2–4 modules, not 3–4 (square 2-rocker box in IMG_2475).

## 2026-12-02: v29, south bed box (Zel)
- bedroom-socket-2 is a smaller box with one Schuko only.

## 2026-12-02: short site walk (Zel), v30
- Zel had 20 minutes, so most checks stay open (OPEN-DECISIONS 15). Confirmed in words: the white covers in both bathrooms are sockets, not switches (bath-switch-1 and bedroom-bath-switch-1 removed; now bath-socket-1 and bedroom-bath-socket-1; the plan p. 56 shows hair-dryer sockets there). The outside switches (hall-switch-3, bedroom-switch-3) are light and fan. living-switch-2: 2 shutters, 2 switches. kid-switch-2: two narrow switches, shutter and terrace light. guest-switch-1 is west of the window (IMG_2460, IMG_1963). laundry-switch-2 is on the south wall by the terrace door (IMG_2031).
- Read from photos by Claude, not measured: guest-switch-1 distance, laundry-switch-2 position, the round cover over the Bathroom basin as the mirror outlet (IMG_2477).

## 2026-12-03: room rename (Zel)
- Bedroom → Master bedroom (`masbed`), Bedroom bathroom → Master bathroom (`masbath`), Bathroom → Guest bathroom (`guesbath`), Laundry → Technical room (`tech`). Item codes keep type and number (e.g. bedroom-wall-light-2 → masbed-wall-light-2); full old → new table in `05-works/old-codes.md`. Earlier entries in this journal keep the old names.
- `as-built.md` v31: names and codes. Photo folders `photos/Bedroom` → `photos/Master-bedroom`, `photos/Laundry` → `photos/Technical-room` (no document linked into them).

## 2026-12-04: simpler repo, stage 1: moves and renames only (Zel)
- What: the garage photos moved here from `06-shopping/images/` (`photos/Garage/`).
- Why: Zel wants the repo simpler and easy to follow by links. The name now says the kind of file: `scripts/` = the agent's tools, `.gen.` = generated, the rest hand-written (`AGENTS.md`, "Goals of this repo"). No content changed; every script gives the same output as before.
- Next: the walls table for all rooms (stage 3).
- Same day, stage 2: `as-built.md` v32 has a new table "Walls" (material and other side per wall), Kid room rows only; `05-works/scripts/rooms.py` reads it. South and west wall of the Kid room: material not known (knock test, item 15).
- Same day (Zel): `as-built.md` v33: Kid room south wall = concrete, west wall = drywall. Read from the architect's plan: a thick hatched wall is concrete, a thin plain wall is drywall. `?` is only for walls the plan does not show.

## 2026-12-04: "Walls" is now a rule, not a table (simpler repo, stage 3)
- What: `as-built.md` v34: the Walls section states the rule from the architect's plan (thick hatched = concrete, thin = drywall; in this flat: another room behind = drywall, else concrete). The four Kid room rows are gone: the room pages work the material out from the model. The table stays, empty, for walls checked on site (they win over the rule).
- Why: Zel: the material is known from the architect's drawing, no need to "check". One rule instead of 40 rows.
- Open: two places where the old electrician list said something else (`OPEN-DECISIONS.md` item 27). Knock on the wall at the next visit.

## 2026-12-04: one file (simpler repo, stage 5)
- `as-built.md` and `README.md` are now one `README.md`: opening the folder shows the facts. No fact changed. The version line is gone (git keeps the dates).

## 2026-12-04: Master bathroom north wall is concrete (Zel)
- Row added to "Walls". The old electrician list said drywall; the architect's plan and Zel say concrete. Open decision 27 is closed.
