# 05-works journal

Newest at the bottom. History before 2026-11-29: `../journal-archive.md`.

## 2026-11-29: module created (reorg, Zel option A)
- Moved here: `light-points.md` (was `Hrneticka-wall-light-points-DRAFT.md`; its as-built table went to `02-as-built`), `smart-home.md`, electrician files, `electrician.py`.
- `electrician.py` now writes the `.md` and ONE PDF (list + plan with routes + wall elevations, 11 pages for v25); the `.html`, `-shema.svg/.png/.pdf` and `-zidovi.png` go to `render/electrician/` (7 files → 2).

## 2026-11-30: dining point measured, decision deferred (Zel)
- Zel measured the dining ceiling point: 295 from the west wall, 232 from the north = model (908, 537); the electrical plan has it at the same place (overlay of Mapa III p. 56) with its table centred on it. Model v25 hangs the pendant at the table centre (872, 585), 60 off.
- Zel: decide later (A1 painted surface channel, A2 ceiling chase, or C move the table). Noted on point D in `light-points.md`. No electrician-file change yet.

## 2026-11-30: codes and canonical names (plan v3.1)
- `light-points.md` rewritten as one table by code (room, what, product, control/group, status); all positions, heights and distances removed (they come from the model via `electrician.py`). Per-version history (v16–v25 moves, the 2026-11-27 lighting-review list) lives in this journal and `../journal-archive.md`; the general rules (CRI, 2700 K, picture-light size) stay in the file.
- `smart-home.md`: old labels replaced by codes, canonical room names, positions removed. Section 7 "What changed" and the v24/v25 desk-light and mirror notes moved here (below).
- New `old-codes.md` (old label → code). 4 (wardrobe interior light) and R8 (laundry shutter, plan only) have no code: not in the model.
- README: electrician files are now `Hrneticka-elektricar.md/.pdf` with the issue number inside.

History moved from `smart-home.md` (2026-11-29):
- v24 (Zel): Kid room back to two desk lights left and right of the desk, LEDARE 36°, as in v15–v17 (was one 60° light over the desk centre). Guest room: only the light north of the desk, as in v15–v21; old 14 south of the desk does not come back. Lux at scene 1 (ambient 100 %), v23 → v24: Kid room 63 → 107, Kid desk 449 → 450, Guest room 60 → 67, Guest desk 205 → 64 (the light now lights the north end of the 160 desk).
- v24: wall-light feed changed from the nearest ceiling point to the nearest socket; four wired door dimmers (zones A–D, plain LEDARE) replaced by smart scenes per room; bed buttons go to their light's module; lamp sockets L1–L3 stay plain always-on; master switch, hub and shutters (7 boxes + laundry from the plan) added. Electrician files v23 34 points → v24 44 points.
- v25 (Zel): "room 5" renamed Guest room; guest lights 13 and 12 moved to face each other halfway between the open door leaf and the desk, both 175. Bathroom mirrors: Bedroom bathroom 140×95 → two 70×70, Bathroom 55×95 → one 70×70, LED border moved from the ceiling to the ambient group, 1,000 lm each, 2700 K. Basins: pedestal basins → oval vessel basins (black outside, white inside) on black floating vanities, Bedroom bathroom 160×46 with 2 basins 50×35, Bathroom 90×46 with 1 basin 60×40. Electrician v25: 45 points, new M1b (waits, open point 10).
- Dining (removed from `light-points.md`): moving the table (option C) leaves about 67 cm between the north chairs and the kitchen worktop for a full move, about 90 cm for a half move. A1 would move the outlet about 36 W and 47 S in a painted surface channel. Measured point: `02-as-built/as-built.md`.

## 2026-11-30 (evening): versions inside files, one open-point numbering
- Zel: no "izdanje", no architect names. Electrician files are now **v26 (2026-11-30)**: v25 was the last numbered list sent out, so "izdanje 1" (same day) became v26 to keep the number rising. Room headings put the canonical name first: "Kid room (dječja soba)".
- `electrician.py` reads `04-model/Hrneticka.sh3d` directly (the unzipped copy can be stale until a commit). Positions checked: all 45 rows identical to "izdanje 1".
- `smart-home.md` open points renumbered 1–10 → 5–14, the same numbers as `OPEN-DECISIONS.md`; references in `light-points.md`, `electrician.py` ("otvorena točka N") and the shopping list follow.
- GU10 count from the model: 9 wall lights × 2 = 18 (the four reading lights are modelled up/down), 14 if they become Explore Long (1 bulb, OPEN-DECISIONS item 4 A); plus 13 ceiling spots. Device rows 13–14 now say so.
- Version line v26 on `light-points.md` and `smart-home.md`.

## 2026-11-30 (late): open point 12 decided B
- Zel: wall lights = **B, plain LEDARE + module**. Per item 12's own text the 13 ceiling spots follow (plain bulbs, one Dimmer Gen4 per circuit: hall-switch-1 box for Hall + Corridor, laundry-switch-1 box). Bed buttons wire to their light's dimmer.
- LEDARE isn't on IKEA Croatia; SOLHETTA GU10 345 lm dimmable (2.5 W, 2700 K, 2.49 €) is the local equivalent. Beam angle not published; renders still assume LEDARE 36°.
- To check on a sample: Dimmer Gen4 minimum load with 2 × 2.5 W per light.
- Electrician files v27: control column now "Shelly Dimmer Gen4 uz svjetiljku ili utičnicu"; positions identical to v26. smart-home and light-points v27.
- Item 4 (reading lights): Zel searches again on 2026-12-01.

## 2026-11-30 (night): night-light sockets, box depths, VIMAR (Zel)
- Zel: night lights are IKEA MÖRKRÄDD (plug-in, light sensor, no motion sensor), replacing the Xiaomi battery lights. living-socket-1 (below the intercom, drywall) becomes a double socket; new double socket **hall-socket-1** on the Hall north wall at the T, fed from bedroom-socket-3 (F17) through the drywall, because the Hall and Corridor have no socket.
- Box depths measured (about 50–80 mm, `02-as-built/as-built.md`): smart-home open point 5 decided, option 1 (Shelly behind the switch). living-switch-1 box too small (Zel) → enlarged; in the electrician list it is now "BUŠITI" instead of "POSTOJEĆE".
- VIMAR Neve Up: Shelly modules don't care about the switch brand (they read a contact). Swap the rockers for VIMAR Neve Up push-buttons in the same carriers. Exact VIMAR article codes not verified (vimar.com refused the automated fetch).
- hall-picture-light-1 wall: "provjeriti" → gips-karton (IMG_2538).
- `electrician.py`: 2 new rows (hall-socket-1, living-socket-1), header says "zadnji: v{VER-1}", points without an old label are left out of the old-codes table. Electrician files **v28** (47 points, 7 wait). smart-home v28, light-points v28.
- Next: Zel corrects the depths if needed; neutral check (item 8).

## 2026-12-01: picture lights are Paulmann Xana, 24 V (Zel; OPEN-DECISIONS item 2 settled)
- Product: Paulmann Xana 95575 (35.3 cm, 420 lm, 2700 K, CRI > 90, 24 V, 6 W), 1 bar over the bicycle picture and the Hall artwork, 2 side by side over the east painting and the Canadair picture. Checked against Freelight Matisse 45 (CRI not given, its own dimmer on the lamp: a Shelly could only switch it).
- Chain (Zel chose B): 230 V socket circuit → 24 V power supply → Shelly Plus RGBW PM (PWM-dims the 24 V; the Shelly Dimmer Gen4 only dims 230 V) → 24 V cable → lamp. The Xana manual shows plain 24 V lamps chained behind Paulmann's own dimmer box, so a third-party 24 V dimmer should work: check on the sample.
- Where the power supply sits (Zel: flush box, not a plug-in adapter behind the sofa): a flush box with a white cover next to the feeding socket, so only a thin 24 V cable goes up the wall (no big hole behind the lamp, and the power supply can be replaced). Bicycle light: shares the TV shelf's 60 W power supply and one Shelly Plus RGBW PM (outputs: 1 strip, 2 pucks, 3 picture light); Zel suggested the route from the TV shelf, possibly through the shutter box (cable fixed away from the roller, 230 V-rated insulation). The east painting gets its own box rather than a long groove from the TV corner (Zel's question I vs II, 2026-12-01).
- Shutters stay 230 V (living-switch-2 wires: brown, black, grey = feed, up, down).
- light-points v29, smart-home v29 (rows 16, 17, new 25). `electrician.py`: markers `<code>: 24 V box` read as points "<code> (kutija 24 V)", 24 V sources in FEED, hall-socket-1 added to CIRC, box labels placed left in the wall views. Electrician files **v29**: 50 points (47 + 3 boxes), 10 wait.
- Next: the Xana sample (item 16); the pictures (item 3) release the 4 picture lights and their boxes.

## 2026-12-01: bedside lights are Philips Wyatt (Zel)
- bedroom-wall-light-2, -3 → Philips Wyatt 2× GU10, black: one head up, one down. Feed and control unchanged (Shelly Dimmer Gen4 at the bedside socket, bed buttons). Two GU10 per light, as before, so the smart-home bulb count stays 18 (16 if guest-wall-light-1 and kid-wall-light-1 become Explore Long).
- light-points v30, smart-home v30. `electrician.py`: description of the two points; electrician files **v30** (positions and heights identical to v29).
- Zel (2026-12-01, not yet recorded as a decision): the neutral for the switch boxes will be brought from the sockets below (open point 8).

## 2026-12-01 (evening): open point 8 decided; bedroom-socket-5 removed (Zel)
- Point 8 (neutral at the switch boxes): Zel decided that boxes without a neutral get one from the socket below. I added the rule that a module's phase and neutral must come from the same circuit (a neutral from another circuit can trip the RCD and breaks the wiring rules): i4 boxes (buttons only) take phase and neutral from the socket; boxes whose module switches a lamp or shutter take the neutral from that lighting circuit. smart-home v31; OPEN-DECISIONS item 8 removed, item 15 now asks which boxes already have one.
- bedroom-floor-lamp-1 and bedroom-socket-5 removed (Zel): light-points v31, smart-home rows, old-codes.md marked removed.
- `electrician.py`: socket-5 row dropped (kept in the old-codes table as "ukinuta"), neutral note rewritten, bed buttons' control "ovisi o točki 8" → "ulaz modula svoje svjetiljke (Shelly Dimmer Gen4)". Electrician files **v31**: 49 points, 10 wait.

## 2026-12-01 (late): a neutral in every switch box (Zel)
- Zel: every switch box gets a neutral, because every wall switch becomes a Shelly push-button. smart-home v32 point 8 and the electrician note (v32) now say so and give the source per box, measured in the model (path along the walls from the box to the nearest socket in the same room):
  - socket straight below (0–3 cm along): living-switch-1, bedroom-switch-2, kid-switch-1, guest-switch-2, living-switch-4; bedroom-switch-1 36 cm, bedroom-switch-3 44 cm, hall-switch-1 19 cm (bedroom-socket-3 behind the drywall), kid-switch-2 95 cm.
  - far: hall-switch-2 3.4 m (the distribution board is right above it), kid-switch-3 3.2 m, living-switch-2 and -3 2.4 m, laundry-switch-1 2.0 m round a corner, guest-switch-1 1.1 m round a corner; bath-switch-1 and bedroom-bath-switch-1 have no socket in their room.
  - Only the buttons-only boxes may use the socket (same-circuit rule); the far ones except hall-switch-2 switch a load (shutters, bathroom lights, spot dimmer) and take the neutral from their own circuit anyway.
- bedroom-bath-switch-1 is an as-built switch not in the smart-home switch table: what it controls is unknown.

## 2026-12-01 (night): control scheme and the brief for the smart-home consultants (Zel)
- Zel dictated how the flat should be controlled, then answered two rounds of questions. Decided:
  - **Room groups** with one up/down pair at each door: up = next brighter scene, down = next darker, then off. Living group = Living room + Hall + Corridor (Hall and Corridor are one open T, no door; the Living room is behind a door; Zel chose A), 4 steps: ambient (kitchen bar 40 %) → dining (+ pendant) → kitchen (bar 100 % + living-ceiling-light-3) → full. The other rooms 2 steps (ambient without the ceiling lamp, then full); Kid and Guest rooms likewise (small rooms).
  - **Terrace** and **Balcony** are separate groups: Terrace up/down at living-switch-1 and at the terrace door (living-switch-2); Balcony at the existing switch by the balcony door (bedroom-switch-1; the lantern balcony-wall-light-1 is real).
  - **Master** hall-switch-2: two switches, "all off" (everything in Home Assistant: lights, mirrors, AC, TV, later devices; not defined now) + living up/down.
  - **Display:** Shelly Wall Display X2i in a new box east of living-switch-1 (living-display-1, fed from living-socket-1).
  - **Bedroom bed pairs** (up 1× own light, 2× room ambient; down 1× own light off, 2× room off). Kid and Guest rooms keep one button.
  - **Bedroom bathroom:** both bedroom-switch-3 and bedroom-bath-switch-1 are scene switches; bedroom-bath-switch-1 also has the fan. bath-switch-1 stays by the basin.
  - **Fronts:** Shelly's own Wall Switch 2 / 1 instead of VIMAR push-buttons (fit in the Italian boxes to check).
  - **Shutters:** open point 9 decided: a Shelly 2PM per motor behind the existing switches; presence from the phones plus a sensor per room.
  - **Bathroom fans** smart (Shelly 1PM Mini + humidity).
  - Products in the brief are a proposal: the consultants may propose others. Brief in English.
- smart-home **v33**: sections 1, 4, 5 rewritten; points 7 and 9; device rows 5–15, new 26–29. light-points **v32**: control column = group and step. `electrician.py`: living-display-1 point (new box), bedroom-bath-switch-1 added, texts for the new fronts, terrace/balcony pairs, bed pairs, fans, shutters; electrician files **v33** (51 points, 10 wait).
- New `smart-home-brief.md/.pdf` + `brief.py` (plan with 22 numbered switch places from the model).
- Review by a consultant-role agent: the switch list was empty (marker regex in `brief.py` needed a blank line; fixed, now asserted); Wall Switch 2 23 not 24; 4 Shelly RGBW + 3 power supplies; presence sensors: Hall and Corridor share one; the "Hall + Corridor" plan label moved out of the Bathroom. Its other points (scope of the offer, shutter grouping, terrace dimmer place, AC/TV details, shorter tables) wait for Zel.
- Next: send the brief link; Zel's site checks (Shelly Wall Switch sample in a VIMAR box, the Balcony lantern feed, the Bathroom fan switch).

## 2026-12-02: Zel's answers to the review of the brief
- Scope: consultants offer the devices and the Home Assistant setup; Zel's electrician does all wiring and boxes; Zel buys lamps and bulbs. Claude's reading: strips, their power supplies and picture lights count as lamps; the Shelly modules are in the offer.
- Bedroom shutters move together (one pair). "All off" keeps the AC (2 Daikin) and TV; TV model and the Daikin heat pump later. Up at the last step does nothing; hold up/down = brighter/darker. Brief shortened; night lights stay listed.
- Point 10 decided: Matter and Wi-Fi first, Zigbee only backup; so the strips go from Zigbee controllers to Wi-Fi (proposal Shelly Plus RGBW PM). Point 11 decided: hub in the Laundry (laundry-hub-1), plus a water leak sensor there.
- smart-home v34, brief v34 (24 numbered places: the 8th shutter at the Laundry door and the hub added), electrician **v34** (51 points, 11 wait: living-display-1 too, until its box type is confirmed). The stamps in `brief.py` and `electrician.py` of 2026-12-01 23:30–00:30 were wrong (written about 19:20–19:45); now real.
- Not verified: whether Shelly Wall Switch 1/2 fits the VIMAR boxes (shelly.com refused the page); box type for the X2i.
- Next: send the brief; OPEN-DECISIONS 23.

## 2026-12-02: brief v35, shorter (Zel's feedback)
- Zel: too much text for the consultants, and the scope was wrong: they **also make the layout for the electrician and check and update the shopping list**. Removed: the intro with "in / not in your offer", "decided later", the daylight and radio bullets.
- Fans: off X minutes after someone leaves the bathroom, instead of humidity (Zel). So the 2 humidity sensors are out (the presence sensors do it).
- Also cut by Claude for the same reason: the glossary, the "detached mode" and neutral explanations, the long control legend, the line about open items; the hub and hall-switch-2 lines shortened.
- smart-home v35, electrician **v35** (fan text only; 51 points, 11 wait).
- Next: send the brief; OPEN-DECISIONS 23.

## 2026-12-02: brief v36, switch corrections (Zel)
- **hall-switch-2** was drawn under the distribution board; it is by the front door, handle side (Zel; IMG_2474 and Mapa III p. 56 agree). The switch under the board is the Bathroom light (Zel): new code **hall-switch-3**. Its photo shows 2 rockers; the second is probably the fan (Claude's guess, to check). Claude's reading: it becomes a Bathroom up/down pair, like bedroom-switch-3.
- hall-switch-2 has a socket straight below (hall-socket-2, F17 on the plan), so its phase and neutral come from there, not from the board.
- kid-button-1 and guest-button-1 removed (Zel: small rooms). They were left over from the November plan.
- bedroom-button-1, -2: in the existing socket boxes (Zel). IMG_2467: the north box is 3 modules (rocker + Schuko), the south box looks like 2 modules (Schuko only): to check. Open: an up/down front next to a Schuko in one box (item 21).
- Zel's own edits in the brief kept (title, "Claude proposal"); "check the fit" removed.
- smart-home v36, light-points and design +1, electrician **v36** (50 points, 11 wait), shopping v35.

## 2026-12-02: electrician v37 (Zel's feedback)
- Removed: the "replaces all earlier lists, changes" paragraph (and `CHANGES` in `electrician.py`; the version stays in the title) and the introduction sentences. The measuring rules stay.
- South bed box is smaller, one Schuko (Zel). Zel's idea (narrow switch + narrow socket) fits VIMAR parts: 09066 + 09755 and 09203 (item 24, waits for Zel). Not checked on a sample; that 09066 is 1 module is read from its buttons ("2 half buttons 1M").

## 2026-12-02: electrician v38, rules cut (Zel)
- "Pametna kuća" + "Rasvjetna tijela" (about 6,200 characters) became "Pravila za sve točke" (30 % or less): rules only, no product lists, nothing twice; what goes where is in the tables. Scenes, hub, fixtures, colour and CRI are in smart-home, light-points and the shopping list.
- The Shelly Wall Switch is 70×70×12 mm (Shelly documentation), no narrow version, so it cannot share a box with a socket. Item 24 rewritten: both bed sides must look the same.
- Also removed (Zel: the electrician will not get old plans): the "Stare oznake → nove" section, with it the "stara br." column and the sentence about removed points. `old-codes.md` stays as our own record.

## 2026-12-02: bed switches = VIMAR 09066 (Zel)
- The same switch on both sides, the box width may differ (Zel): 09066 in both existing boxes; north keeps the Schuko, south gets the narrow socket 09203. Item 24 settled and removed; a sample stays in item 16.
- Checked on Vimar's data sheet: 09066 is 1 module (22.3 mm), 2 rockers, 35 mm minimum box depth. Correction: the half-buttons 09755.2 belong to Vimar's wireless range, so they are dropped (Claude had added them).
- Brief and smart-home v37 (Wall Switch 2: 24 → 22), electrician **v39**, shopping v36.

## 2026-12-02: after Zel's check of the 3D model
- living-floor-lamp-1 and living-table-lamp-1 removed (light-points v34, smart-home v38, brief v38, old-codes); row 18 (smart bulb) out; three PILSKOTT floor lamps owned, one used, two spare. Electrician **v40**: Wyatt "okomita šipka", "podna lampa"; 50 points, outlets unchanged.

## 2026-12-02: site walk (Zel)
- No switches inside the bathrooms: they are hair-dryer sockets. The fan button moves outside: hall-switch-3 and bedroom-switch-3 get a Shelly Wall Switch 4 (Claude: up/down + fan in one square front). Their 2PM and the fan's 1PM Mini sit there; whether the mirror outlets have their own wire there is not checked.
- Terrace: one pair in the Living room (living-switch-2), removed from living-switch-1; a second at kid-switch-2 (Zel: "use Shelly 4 buttons?"; the product exists on shelly.com, its fit in the VIMAR box is not checked). kid-switch-2 switches a terrace light today, so two circuits may meet in that box.
- living-switch-2: two shutters, controlled separately, so 13 motors by the plan count instead of 14.
- laundry-switch-2 (the eighth shutter switch) and bath-mirror-light-1 (existing outlet) are now "POSTOJEĆE".
- smart-home v39, brief v39, light-points v35, electrician **v41**: 49 points. Device changes: i4 9 → 8, Wall Switch 2 22 → 15, Wall Switch 1 3 → 1, Wall Switch 4 new 4.

## 2026-12-03: room rename (Zel)
- Bedroom → Master bedroom (`masbed`), Bedroom bathroom → Master bathroom (`masbath`), Bathroom → Guest bathroom (`guesbath`), Laundry → Technical room (`tech`). Item codes keep type and number (e.g. bedroom-wall-light-2 → masbed-wall-light-2); full old → new table in `05-works/old-codes.md`. Earlier entries in this journal keep the old names.
- `electrician.py`: room dictionary (Croatian: glavna spavaća soba, glavna kupaonica, kupaonica za goste, tehnička prostorija), `ORDER`, all rows and texts; `brief.py`: switch rows and plan labels. Electrician **v42** (49 points, 11 wait, outlets unchanged), brief v40, light-points v36, smart-home v40; `old-codes.md`: Code column is today's code, new table "Room rename".

## 2026-12-04: consultant offer, presence sensors, fronts and frames, box drawings (Zel, 2026-12-03)
- What: the consultant's offer (2026-12-02; PDF in `private/`, never published) copied the brief's device table with errors (i4 Gen3, 4 bathroom modules, no fronts, no outdoor light sensor, no Zigbee stick, no layout, no shopping-list check, warranty only in the e-mail). Its one new fact: Shelly Presence Gen4 needs USB-C 5 V 1 A. Zel's decisions:
  - 8 × Shelly Presence Gen4 (`living-, hall-, masbed-, masbath-, guesbath-, tech-, kid-, guest-presence-1`), each just above a small round box with a VIMAR 09292.C USB-C outlet, fed from the box straight below, at 200 (bathrooms: at the hair-dryer socket's height 126, north of it; in its box if a module is free). living-presence-1 moved from above living-switch-2 (concrete, and it clashed with the Canadair picture) to the entrance drywall above the living-switch-1 column, on a 45° wedge (Shellyparts.de adapter, or Shelly's printed stand) turned to the sofa. hall-presence-1: 30 cm east of hall-socket-1, clear of the artwork and its light. Guest bathroom: 10 cm clear of the mirror. Master bathroom: straight, the room-boundary setting removes the mirror ghosts. Rule A: in the Master bedroom, Kid room and Guest room presence never turns a light on.
  - Fronts and frames per box: Shelly frames 14 × 1-gang, 3 × 2-gang; the builder fits all other plates after the second painting (end of December).
  - Dimmer Gen3 instead of Gen4 (sold out) in every document; with the neutral in every box no bypass is needed.
  - "All off" = lights + shutters; Daikin, TV and DIRIGERA integration later. Leak sensor: Shelly Flood Gen4.
- New `boxes.py`: front view of all 51 boxes from the model; 1 red (living-switch-1: 4-module oval box, replaced anyway) and 20 "?" (sizes not measured: `OPEN-DECISIONS.md` item 15). Pages appended to the electrician PDF (Croatian) and the brief (English).
- `electrician.py`: 8 presence rows (feeds: the switch box below, hall-socket-1, the two bathroom sockets, added to `CIRC` with "krug provjeriti"), frame text on every switch row, 2 new rules (plates, presence boxes), box pages; the plan's code list now says how many points it leaves out. Electrician **v43**: 57 points, 11 wait, 22 pages.
- `brief.py`: 8 presence places on the plan and in the list (29 places), box pages. Brief **v41**; smart-home **v41** (sections 1, 2, 3, 4 with a Frame column and a presence table, 5, 6); light-points v37 (Gen3).
- Next: Zel sends the corrections (draft reply in `private/`, never published) and brief v41; measure the boxes on site.

## 2026-12-04: electrician data out of the code (Zel)
- What: the per-point data moved from `electrician.py` into the new `electrician-points.md`: three Markdown tables (Points 57 rows, Feeding sockets 19, 24 V sources 4), UTF-8, one row per line. The shared texts (presence box `U`, `C`, `ABOVE`) are written out in full in each row; the frame rule (`FRAME2` and the switch/button test) became a column **frame** (1, 2, VIMAR, –). `electrician.py` lost about 90 lines of data and got a small table reader that stops with the line number if a row has the wrong number of cells.
- Why: Zel: data out of the code, simpler to read and edit by hand, clean diffs in git.
- Check: regenerated v43; `Hrneticka-elektricar.md` byte-identical, the PDF the same 22 pages, same text and pixel-identical page images. So no new version; the PDF was restored from git (only its timestamp differed). `brief.py` and `boxes.py` don't import `electrician.py`, so they are unchanged.
- Next: the lead changes step 6 of the light checklist in `AGENTS.md` to point at `electrician-points.md`.

## 2026-12-04: reading lights = NYMÅNE, 31 GU10 (Zel)
- guest-wall-light-1, kid-wall-light-1: up/down NYMÅNE (item 4 B). `light-points.md` v38, `smart-home.md` v42 (row 13: 18 wall-light bulbs), `electrician-points.md` text "gore/dolje, 2× GU10" instead of "zasjenjena"; electrician **v44** (outlet positions unchanged).

## 2026-12-04: simpler repo, stage 1: moves and renames only (Zel)
- What: `electrician.py`, `boxes.py`, `brief.py` moved to `scripts/`.
- Why: Zel wants the repo simpler and easy to follow by links. The name now says the kind of file: `scripts/` = the agent's tools, `.gen.` = generated, the rest hand-written (`AGENTS.md`, "Goals of this repo"). No content changed; every script gives the same output as before.
- Next: stage 2 below.

## 2026-12-04: simpler repo, stage 2: the Kid room as a sample (Zel)
- What: two new hand tables, `lights.md` (one row per light) and `boxes.md` (one row per box), Kid room rows only. New `scripts/rooms.py` reads them, the model and the walls table in `02-as-built/as-built.md`, and writes `rooms/kid.gen.md`: how it works, a plan with numbers, the four walls (north, east, south, west) seen from inside with doors, furniture, boxes, lights and cable lines, a short block per box and light with a front drawing, and the parts added up. Croatian trade terms come from the table "Terms" in `README.md`.
- Why: one path flat → room → wall → box or light → parts, from one row per item, instead of the same facts in `light-points.md`, `smart-home.md`, `electrician-points.md`, `boxes.py` and the brief.
- Found: where each wall-light dimmer sits is written nowhere → `OPEN-DECISIONS.md` item 24. Shutters are not in the model, so the wall drawings do not show them yet.
- Next: Zel looks at the Kid room page. Then all rooms, the shopping list from the same rows, the old documents go (stage 3); the print file (stage 4).
- Same day, Zel's check of the Kid room page (six points): drywall is "knauf" on the page; only trade terms get a Croatian word (not "check"); "How it works" shows each switch's number and wall, and the plan names the switches; a circuit is written with what it is ("F2 = lights and shutters of the Hall and the rooms (10 A)", from the new column "Short name" in the circuits table of `smart-home.md`); part names link to the product page (`06-shopping/products.md`). Walls: the architect's plan settles the material (hatched = concrete, thin plain = drywall), so the Kid room's south wall is concrete and its west wall drywall.

## 2026-12-04: simpler repo, stage 3: all rooms, one row per item (Zel: "much better than before")
- What: `lights.md` (54 lights) and `boxes.md` (51 boxes) now cover all 11 rooms. New `scripts/data.py` reads the tables and the model and checks them against each other (a light in the model without a row, a row not in the model, a product without a row, a feed that does not exist). `scripts/rooms.py` writes a page per room: how it works, plan, every wall with boxes, lights, cable lines, shutters, front drawings, parts with product links.
- Removed (all in `git log`): `light-points.md`, `electrician-points.md`, `Hrneticka-elektricar.md/.pdf`, `smart-home-brief.md/.pdf/-plan.png`, `old-codes.md`, `scripts/electrician.py`, `scripts/boxes.py`, `scripts/brief.py`. `smart-home.md` lost sections 4–6 (switches, room groups, devices): the tables and the room pages hold them now (v44).
- Why: the same fact stood in up to five files. Now a light or a box is one row, and the room page, the shopping list and the render input are made from it.
- Checked against the old electrician list v44: 57 points = 26 new + 11 waiting + 20 existing that change. Wall material per point is the same except two places → `OPEN-DECISIONS.md` item 27 (Master bathroom mirror wall; the outlet of living-picture-light-3).
- Wall material: no table any more. Per stretch of wall from the model: a room of the flat behind = drywall, else concrete (architect's plan). A wall checked on site goes in `02-as-built/as-built.md` "Walls" and wins.
- Hall and Corridor are one room in the model; `data.py` splits it at the Living room door wall. Every outside window and door is drawn with its shutter box above.
- New open decisions: 25 (closet-light cable, carpenter), 26 (box of the wall display), 27 (the two walls).
- Not done: Croatian text for the electrician is now only the trade terms in quotes (Zel's rule); the print file is stage 4.
- Next: stage 4, `print.gen.pdf`: A4 wall sheets and cut-outs at real size, Kid room on paper first.

## 2026-12-04: simpler repo, stage 4: the print file
- What: new `scripts/sheets.py` writes `print.gen.pdf`, all A4: 30 wall sheets (landscape; the drawing of the room page at a scale written on the sheet, 1:25 to 1:35, and a table: number, what, code, height, distance along the wall, what to do) and 19 sheets with 57 cut-outs at real size (the 57 points of the electrician). Dashed line = cut. Number = the dot on the wall sheet. Red cross = the point the height and distance refer to. A 100 mm bar on every page checks the print scale.
- Sizes come from the model, not from the script: the pieces `<code> – front: …` (frames, plates, the display, the sensor), the lamp bodies (NYMÅNE 7 × 16 cm, Wyatt), the 24 V box covers. `data.py` collects them as `SHAPES`. Not in the model: the plate of the two bed-button boxes (drawn as 120 × 80 mm).
- Too big for a sheet (LED strips, mirrors 70 × 70, picture lights 35 cm) or no body in the model (hub, closet cable): a card of 84 × 84 mm that marks the outlet.
- `rooms.py`: the wall drawing is now `draw_wall()`, used by the room pages and the print sheets.
- The date on the sheets is the date of the newest room page, so two runs give the same file (checked byte for byte).
- Why: Zel wants to stick every switch, socket and lamp on the walls before ordering (walk-through with Inge, his brother, the electrician).
- Not checked on paper: I looked at the pages on screen only. Zel prints one sheet first and measures the 100 mm bar.
- Next: Zel's notes from the walk-through; stage 5 (shorter texts).
