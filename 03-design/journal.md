# 03-design journal

Newest at the bottom. History before 2026-11-29: `../journal-archive.md`.

## 2026-11-29: module created (reorg, Zel option A)

## 2026-11-30: codes and canonical names (plan v3.1)
- `interior-spec.md` (Zel's first brief) and `furnishing-notes.md` (version log v8–v25) merged into one `design.md`: whole-flat rules, then per room Wishes / Decided / Open, with canonical room names and light codes; no coordinates.
- Both old files deleted; their full text (headings one level lower) appended to `../journal-archive.md`, section "03-design version log".
- Terrace and Balcony floor (decking / tiles / grass) and the sails' co-owner approval are listed as open in `design.md`, but are not yet in `OPEN-DECISIONS.md`.
- Next: keep `design.md` current when the model changes; reasons go here.

## 2026-11-30 (evening): versions inside files, one open-point numbering
- `design.md`: version line v26 (2026-11-30) (Zel: versions inside files, not in file names; format "v23 (2026-11-30)").

## 2026-11-30 (late): open point 12 decided B
- design.md v27: wall lights use plain GU10 bulbs, each with its own smart dimmer module (Zel).

## 2026-11-30 (night): night lights, VIMAR
- design.md v28: IKEA MÖRKRÄDD night lights in the Living room (living-socket-1, made double) and the Hall (new hall-socket-1); switches stay VIMAR Neve Up with push-buttons (Zel's photos IMG_2537–2541).

## 2026-12-01: picture lights are Paulmann Xana (Zel, OD 2 settled)
- design.md v29: all four picture lights are Paulmann Xana 95575 (35.3 cm, 2700 K, CRI > 90, 420 lm, 24 V). One bar over the bicycle picture and the Hall artwork; two side by side (70 cm) over the east painting and the Canadair picture. The 100 cm light on a long wall strip is gone: a short channel joins the outlet to the two arms.
- Why: the earlier plan A (Paulmann Galeria) was 2–4× too bright and could not be dimmed; Astro Renoir cost about 3,290 €. Xana is 6 × 46.73 €, dims smoothly at 24 V, and its width fits the "half of a portrait, a third to a half of a landscape" rule (35 on 72; 70 on 150 and 210). It misses the CRI ≥ 95 wish (> 90); Zel accepted.
- Wiring and parts: `05-works/journal.md`, same date.

## 2026-12-01: bedside lights are Philips Wyatt (Zel)
- design.md v30: bedroom-wall-light-2, -3 are Philips Wyatt, black (2× GU10 on a 24 cm bar): one head up, one down onto the nightstand; the lower head turns to the pillow for rare reading. Bedroom part of OD 4 settled; guest-wall-light-1 and kid-wall-light-1 stay open.
- Why: Zel likes the soft up/down light of the reflectors in the current flat but wants a head he can turn to read. Checked and rejected: Lindby Agit (battery/USB), TK Lighting Vox (USB, bare globe), Klee (own dimmer, 418 € a pair), Top Light Pak! 80 (fits, but about 750 € a pair). Nowodvorski Eye Spot fits and has published angles (tilt 85°, turn 315°) but ships in 6–7 weeks; Wyatt (49 €, Art Rasvjeta) publishes no angles, so Zel checks it in the showroom; Eye Spot is the fallback.

## 2026-12-01 (evening): Bedroom without floor lamp, wall-mounted nightstands (Zel)
- design.md v31: bedroom-floor-lamp-1 (SE corner) removed, with its socket bedroom-socket-5. The nightstands become wall-mounted, black, 45×35: a drawer box, an open gap and a top shelf at 55 cm, just below the bedside sockets, like Zel's photo `06-shopping/images/Zidni nocni ormaric.jpeg`. Size and colour: Zel chose 45×35, black.

## 2026-12-02: hub in the Laundry (Zel)
- design.md v32: the hub moves from the Corridor niche to the Laundry, with a water leak sensor; OD 11 settled.

## 2026-12-02: no bed buttons in the Kid and Guest rooms (Zel)

## 2026-12-02: Zel's check of the 3D model (v34)
- Bedside Wyatt bars upright (horizontal looked strange). Bathroom vanity clear of the bath. Living room: living-floor-lamp-1 behind the sofa and living-table-lamp-1 removed; the round side table becomes the Kid room's C side table.
- Note: the modelled sofa arm is as high as the table (62), so the C table stands beside the arm; it slides over the seat only if the sofa has 3 cm of free height below.

## 2026-12-02: site walk (Zel), v35
- The white cover by the Bathroom basin is a hair-dryer socket, not a switch (`02-as-built/journal.md`).

## 2026-12-03: room rename (Zel)
- Bedroom → Master bedroom (`masbed`), Bedroom bathroom → Master bathroom (`masbath`), Bathroom → Guest bathroom (`guesbath`), Laundry → Technical room (`tech`). Item codes keep type and number (e.g. bedroom-wall-light-2 → masbed-wall-light-2); full old → new table in `05-works/old-codes.md`. Earlier entries in this journal keep the old names.
- `design.md` v36: section titles and text.

## 2026-12-04: reading lights (Zel)
- kid-wall-light-1 and guest-wall-light-1 are IKEA NYMÅNE up/down like the other wall lights; no shielding (no shielded up/down light in Croatian shops). `design.md` v37. Closes OPEN-DECISIONS item 4 (option B).

## 2026-12-04: simpler repo, stage 1: moves and renames only (Zel)
- What: the product and floor pictures moved here from `06-shopping/images/` (`images/`).
- Why: Zel wants the repo simpler and easy to follow by links. The name now says the kind of file: `scripts/` = the agent's tools, `.gen.` = generated, the rest hand-written (`AGENTS.md`, "Goals of this repo"). No content changed; every script gives the same output as before.
- Next: `README.md` and `design.md` become one file (stage 5).

## 2026-12-04: links only (simpler repo, stage 3)
- `design.md` and `README.md` point to `05-works/lights.md`, `boxes.md` and the room pages instead of the removed `light-points.md` and shopping-list section. No decision changed.

## 2026-12-04: one file (simpler repo, stage 5)
- `design.md` and `README.md` are now one `README.md`. Each room starts with a link to its room page (every light, switch and socket with drawings).
- Stale lines fixed: the "Lights" line of "Whole flat" no longer names LEDARE bulbs or VIMAR push-buttons (the lamps are in `05-works/lights.md`, the switches are Shelly fronts); "OD 4 (reading light)" removed from the Kid room and Guest room (decided 2026-12-04: NYMÅNE up/down).
- No decision changed.
