# Plan: VIMAR push-buttons instead of Shelly fronts

[Flat](../README.md) › [Works](README.md) › VIMAR plan

**A proposal, not applied** (2026-12-07). [`boxes.md`](boxes.md), the room pages and the print file still show Shelly fronts. A new session applies this plan and then deletes this file. The choice itself: [open decision 35](../OPEN-DECISIONS.md#d35).

## Why (Zel, 2026-12-07)
- A Shelly front is one 70 × 70 mm square. It cannot share a box with a socket, and two of them side by side need two frames' width.
- VIMAR is modular: narrow pieces under one plate, matching the sockets.
- It also ends two open points: does a Shelly front fit the Italian boxes ([21](../OPEN-DECISIONS.md#d21)), and its 2-button front is left-right, not up-down ([34](../OPEN-DECISIONS.md#d34)).

## What does not change
- Every Shelly module, every function, every position.
- The wiring: a button's wires go to the same screws as the front's wires did ([`wiring.md`](wiring.md)).
- masbed-switch-1 and the bed buttons: already VIMAR.

## Parts
VIMAR Neve Up, white, each 1 module wide ([catalogue](https://www.vimar.com/en/int/catalog/product/index/liv/A0L101L220), read 2026-12-07). Prices are estimates: ask the VIMAR dealer.

| Part | What | Used for | € est. |
|---|---|---|---|
| [09066](https://www.vimar.com/en/int/catalog/product/index/code/09066) | two push-buttons ("tipkala"), one above the other, no symbols | every ▲ ▼ pair | 12 |
| [09008](https://www.vimar.com/en/int/catalog/product/index/code/09008) | one push-button | "all off", a fan | 6 |
| [09062](https://www.vimar.com/en/int/catalog/product/index/code/09062) | two push-buttons with arrows; only one can be pressed at a time | a shutter, only if its switch must be replaced | 14 |
| 09041 | blank cover | a free module in a box | 2 |
| Plate | – | the builder fits all plates | – |

## Box by box
"Stays" = the VIMAR shutter switch that is there today.

| Box | Buttons, VIMAR version | Modules needed | Behind, as today |
|---|---|---|---|
| living-switch-1 | 09066: Living group ▲ ▼. Blank covers on the free modules | 1 of 4 | Shelly i4 |
| living-switch-2 | the 2 shutter switches stay · 09066: Terrace lights ▲ ▼ | 3 | 2 × Shelly 2PM, Shelly i4 |
| living-switch-3 | the shutter switch stays | 1 | Shelly 2PM |
| living-switch-4 | the shutter switch stays | 1 | Shelly 2PM |
| hall-switch-1 | 09066: Living group ▲ ▼ | 1 | Shelly Dimmer Gen3 |
| hall-switch-2 | 09008: all off · 09066: Living group ▲ ▼ | 2 | Shelly i4 |
| hall-switch-3 | 09066: Guest bathroom lights ▲ ▼ · 09008: fan | 2 of about 2 | Shelly 2PM, Shelly 1PM Mini |
| masbed-switch-1 | done: the three switches stay | 3 of 3 | 2 × Shelly 2PM, the lantern's 1PM Mini |
| masbed-switch-2 | 09066: Master bedroom lights ▲ ▼ | 1 | Shelly i4 |
| masbed-switch-3 | 09066: Master bathroom lights ▲ ▼ · 09008: fan | 2 | Shelly 2PM, Shelly 1PM Mini |
| tech-switch-1 | 09066: Technical room lights ▲ ▼ | 1 | Shelly Dimmer Gen3 |
| tech-switch-2 | the shutter switch stays | 1 | Shelly 2PM |
| kid-switch-1 | 09066: Kid room lights ▲ ▼ | 1 | Shelly i4 |
| kid-switch-2 | the shutter switch stays · 09066: Terrace lights ▲ ▼ | 2 | Shelly 2PM, Shelly i4 |
| kid-switch-3 | the shutter switch stays | 1 | Shelly 2PM |
| guest-switch-1 | the shutter switch stays | 1 | Shelly 2PM |
| guest-switch-2 | 09066: Guest room lights ▲ ▼ | 1 | Shelly i4 |

How many modules each box has today is known for three boxes only: living-switch-1 (4), masbed-switch-1 (3), hall-switch-3 (about 2).

## Counts and price
| | Shelly fronts (the files today) | VIMAR version |
|---|---|---|
| Fronts | 13 × Wall Switch 2, 4 × Wall Switch 4, 1 × Wall Switch 1: 160 € | 11 × 09066, 3 × 09008: about 150 € |
| Frames | 14 × 1-gang, 2 × 2-gang: 86 € | none: the builder's plates |
| Blank covers | – | one per free module: not counted yet |
| Bigger box at living-switch-1 | 10 € | likely not needed |
| For testing | – | 1 × Wall Switch 2, 1 × Wall Switch 4: 18 € |
| **Together** | **about 256 €** | **about 170 €, plus blank covers** |

## Zel chooses
1. **Shutter switches:** A keep the ones in the wall, no cost · B replace all 10 with 09062 (about 140 €). A works if the Shelly 2PM takes the kind that is there: see the first check.
2. **Free modules:** A blank covers · B a second pair there (for example Terrace lights at living-switch-1).
3. **living-switch-1:** A keep today's 4-module box: with three free modules the Shelly i4 has room beside the button · B the bigger box, as planned.
4. **Colour:** A white, as installed · B matt black ("carbon matt", codes ending .CM).
5. **If living-switch-2 has only 2 modules:** the Terrace pair goes to living-switch-1 (Zel's first idea, 2026-12-01), and one Shelly i4 is saved.

## Check on site first
- **The shutter switches:** do they spring back, or stay where they are pressed? A Shelly 2PM should take both kinds; this is from memory, not read on Shelly's page. Try it on the first one.
- **Every switch box:** how many modules, and how deep. A VIMAR button is deeper than a Shelly front (09066 needs 35 mm), and the Shelly module lies behind or beside it.
- **Tight boxes:** hall-switch-3 and masbed-switch-3 (two buttons and two modules each). If one is too shallow, the fan's 1PM Mini goes to the fan.

## Steps for the session that applies it
1. Ask Zel the five choices above. Read the site answers in [`OPEN-DECISIONS.md`](../OPEN-DECISIONS.md) and [`02-as-built`](../02-as-built/README.md).
2. **[`products.md`](../06-shopping/products.md):** new rows 09008 and 09041 (09062 if chosen), with real prices if a Croatian shop shows them. The Shelly fronts: one Wall Switch 2 and one Wall Switch 4 move to the table of extras, "for testing"; the "Buy" marks on their rows go. Wall Switch 1 and both frames leave the table once no box uses them.
3. **[`boxes.md`](boxes.md):** every row of the table above: columns "Box", "Front", "What it does", "Frame and box", "Work", "Waits" (21 goes).
4. **Model:** each `<code> – front: Shelly Wall Switch + Shelly frame …` becomes a VIMAR plate as wide as its box ([`04-model/README.md`](../04-model/README.md)).
5. **Drawings:** `scripts/rooms.py` (`front_kind`, `front_svg`) and `scripts/sheets.py` (`card`) draw a plate with its modules from the column "Front", instead of a Shelly square.
6. **Text:** the switch rule in [`smart-home.md`](smart-home.md); "front's wire" in [`wiring.md`](wiring.md); the rule about plates in [`README.md`](README.md); the "before buying" line written by `06-shopping/scripts/shopping.py`.
7. **Run** `rooms.py`, `sheets.py`, `shopping.py`. Fix every WARNING. Check the points for the electrician (57 today; one less "new box" if choice 3 is A) and the total.
8. **Journals and [`OPEN-DECISIONS.md`](../OPEN-DECISIONS.md):** the decision with its why; remove 21, 34 and 35; shorten 7 and 16; add what is still to measure. Delete this file and its row in the [README](README.md).
9. Commit per module, push, wait for the site.

Renders: only if Zel asks ([`07-blender`](../07-blender/README.md)).
