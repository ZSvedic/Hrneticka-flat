# 06-shopping journal

Newest at the bottom. History before 2026-11-29: `../journal-archive.md`.

## 2026-11-29: module created (reorg, Zel option A)
- `shopping-list.md` draft 1 (written earlier the same day, about 3,260 €) moved here.

## 2026-11-29: draft 2, links and pictures (Zel)
- Every product now links to the maker's page (item and picture) and to a shop in Zagreb/Croatia or one that ships to Croatia (from two research agents; all 28 picture URLs and 41 of 48 pages checked with curl, the rest block scripts: shelly.com 429, sonoff.tech 429, Conrad.hr, Domadoo, mall.hr 403).
- Price changes: 2PM 26.74 at iPoncomp (was 32.70), REA mirror 109 (Ksix gone), Hue sensor 65 at Art Rasvjeta, Gledopto 12.99, Mean Well 12.92, HA Green 188.03 and ZBT-2 47.27 at reichelt HR (out of stock), Paulmann on Amazon.de 80.11 / 96.44, Betec Angulus 100 cm 761.34 (Wunschlicht). RODRET discontinued (BILRESA scroll wheel instead). Total about 3,520 € (was 3,260).
- Open: the 100 cm picture light (price), mirror specs (colour temperature, IP44, hardwired), generic items (CAT6, wire, push buttons) until the switch range is known.

## 2026-11-29: draft 3, picture-light options (Zel: "find at least 10 options")
- Two research agents: 15 dedicated picture lights (local shops first) and 12 look-alikes (monitor bars, over-mirror lights, linear bars, IKEA, DIY). 20 kept in section 8 with maker and shop links and pictures; all 47 URLs checked (Bauhaus HR 403, Pooky 429 block scripts).
- Finding: nothing meets every wish. Picture lights that ship to HR are not dimmable; dimmable CRI 90+ ones are UK-only or expensive (Astro Renoir). Plans: A Paulmann Galeria at Bauhaus HR (502), B IKEA SKYDRAG + TRÅDFRI on brackets (about 250, Zigbee, CRI > 90, 2700 K), C DIY Ra97 strip (3000 K). Betec Angulus (761) dropped; total about 3,005 € with plan A.
- "Prigine Rasvjeta" not found (asked Zel for the exact name).

## 2026-11-30: plan B mount (Zel: "search for a bracket")
- IKEA sells no bracket for SKYDRAG (bar 1.8 × 1.8 cm, flat clips; IKEA HR product data). BRYNET picture light is not sold in HR. Bauhaus HR lists only fixed 90° wood brackets; adjustable LED-profile clips (Hiline, Superlighting) are for other profiles.
- Chosen: IKEA MOSSLANDA picture ledge as the "arm" (12 cm deep, lip hides the bar): 2 × 55 cm (5.99) + 2 × 115 cm (9.99) = 32 €. Plan B now about 240 € (was 250 with an estimated 40 € for brackets).
- Next: Zel picks plan A/B/C.

## 2026-11-30: draft 4, plan A chosen (Zel)
- Zel: plan A (Paulmann Galeria at Bauhaus HR, 502 €); second choice Astro Renoir if Paulmann is too bright or too dim. Non-DIY options kept in an "Alternatives" table; DIY ones dropped (One Light 100 cm bar, SKYDRAG + MOSSLANDA, Ra97 strip).
- Lux check (estimate: 40–60 % of the light on the painting; target 150–250 lx, living ambient median 65 lx): Paulmann 350–530 lx on 5, 400–600 on 8, 665–1,000 on 9 (too bright), 185–275 on 18 (OK). Paulmann's data sheet says "Dimmable: No"; a buyer review on its page says too bright. Renoir (520: 261 lm, 680: 367 lm, dimmable) gives 115–350 lx.
- Renoir prices: EU only at Nedgis (520 bronze 623 €, 680 bronze 753 €) and MOHD (680: 667 €), so about 3,290 € for 5 lights (680 at MOHD 667 €, checked; Nedgis prices from search snippets, its page blocks scripts); UK shops are cheaper but Amos ships UK only.
- Next: Zel decides Paulmann (too bright, cheap) vs Renoir (fits, about 3,290 €), or a cheaper dimmable alternative.

## 2026-11-30: product photos moved into the repo (Zel)
- Drive `Hrneticka-shopping/` images → `images/` (GPS removed). The Google Docs (shopping links with contractor contacts, flat changes) stay on Drive.
- Black boxes over the salesman's name, mobile, e-mail and QR code on the parquet business card (`images/Parketi/IMG_2324.jpeg`); the company lines stay.

## 2026-11-30: codes and canonical names (plan v3.1)
- `shopping-list.md`: old labels (DA, MS, KU1, TB1, M1b, 1–21, 7a, K, L3, T, HUB, paintings 5/8/9/18) replaced by codes; "Sara" → Kid room; "model v25" removed. Section numbers 0–9 unchanged (OPEN-DECISIONS points to them). README says items carry codes, not positions.
- Lux check moved here from section 8 (estimate: 40–60 % of the light lands on the painting, beam 100°, arm 19 cm; lux = share × lm ÷ area; target 150–250 lx = 3–4× the living room median 65 lx at ambient 100 % (20 lx dimmed, `08-renders/lux_table-v25.md`), near the museum limit of 200 lx for oils; the model assumed 600 lm/m, `07-blender/groups.json`). Paulmann / Renoir at full power: living-picture-light-1 (0.66 m²) Fifty 580 lm 350–530 lx / 520 261 lm 160–240; hall-picture-light-1 (1.26 m²) Fifty 185–275 / 680 367 lm 115–175; living-picture-light-2 (1.05 m²) Sixty 1,050 lm 400–600 / 680 140–210; living-picture-light-3 (1.26 m²) 2 × Sixty 665–1,000 / 2 × 680 235–350. Paulmann data sheet "Dimmable: No"; a buyer review on its page says far too bright.
- Draft history moved here from the total table (€, sections 1–9, total): draft 1 249, 408, 458, 288, 225, 501, 402, 630, 96 = 3,260; draft 2 260, 397, 374, 288, 225, 507, 339, 1,018, 113 = 3,520; draft 3 as draft 4 (picture lights 502, plan A instead of the 761 € Betec bar) = 3,005. Draft 2 changes: 2PM 26.74 at iPoncomp (was 32.70), REA mirror 109 (was est. 130).
- Next: unchanged (Zel: Paulmann vs Renoir; site checks and samples).

## 2026-11-30 (evening): versions inside files, one open-point numbering
- "draft 4" → **v26 (2026-11-30)** (Zel: versions inside files, format "v23 (date)").
- GU10 count block under section 4, counted in the model: 27 with Explore Long at the four reading lights (as listed), 31 with NYMÅNE up/down (item 4 B). The test reader's "18 vs 27" was smart-home counting the model (2 bulbs per reading light) vs this list counting Explore Long (1 bulb).
- [n] references renumbered to the OPEN-DECISIONS numbers (smart-home 1–10 → 5–14).

## 2026-11-30 (late): open point 12 decided B
- Bulbs: KAJPLATS GU10 (27 × 7.99 = 216) → SOLHETTA GU10 dimmable, 31 × 2.49 = 77 (31 covers item 4 either way). Section 4: 288 → 149.
- Section 2: + 12 Shelly Dimmer Gen4 × 39.90 (shelly.com, 2026-11-30) = 479 (9 wall lights, 2 spot circuits, 1 terrace); i4 7 → 5 (the two spot boxes take a dimmer instead). 397 → 842.
- Total about 3,005 → **about 3,310** € (6,100 with Renoir). v27.

## 2026-11-30 (night): v28, night lights and sockets
- Section 0: box depth and brand checked (about 50–80 mm, VIMAR Neve Up). Section 2: push-buttons now VIMAR Neve Up; + bigger box for living-switch-1 (10 est.) + 2 double sockets (40 est.) → 892. Section 9: + IKEA MÖRKRÄDD, 4.99 € per 2-pack (IKEA HR, 2026-11-30) → 118.
- Total about 3,310 → **about 3,370** € (6,150 with Renoir).

## 2026-12-01: v29, picture lights are Paulmann Xana (Zel)
- Section 8 rewritten: 6 × Paulmann Xana 95575 (Lumories, 46.73) + 4 Shelly Plus RGBW PM (30.90, shelly.com) + 3 Mean Well LPV-20-24 (12 est.) + 3 flush boxes (10 est.) + 24 V cable and channel (25 est.) = 495 (was 502 for the Paulmann Galeria plan A, not dimmable). Galeria, Renoir and the Freelight Matisse 45 listed as not chosen; the 2026-11-29 alternatives table kept below.
- Section 6: living-led-strip-1 and the pucks move to the TV Shelly Plus RGBW PM of section 8: Gledopto 6 → 5 (78 → 65), TRÅDFRI driver dropped (30). 507 → 464.
- Section 0: Xana + Shelly + LPV-20-24 added to the samples.
- Total about 3,370 → **about 3,320** €.
- Prices: Shelly Plus RGBW PM 30.90 on shelly.com (Alternate.de 28.29, Domadoo 30.86, from a web search; shelly.com answers 429 to scripts). LPV-20-24: 118×35×26 mm, about 8–9 € without VAT at DigiKey; reichelt not checked.

## 2026-12-01: v30, Philips Wyatt at the bed (Zel)
- Section 5: + 2 × Philips Wyatt black (Art Rasvjeta, 49.00, seen 2026-12-01) for bedroom-wall-light-2, -3; Explore Long black 3 → 1 (guest-wall-light-1). 225 → 243. Note: buy in person, check the heads on a display piece (flat to the wall, one up and one down, hinges hold); fallback Nowodvorski Eye Spot 7022006 (Lumories 51.90).
- GU10 count 27/31 → 29/31 (the bedside pair takes 2 bulbs each). SOLHETTA 31 unchanged.
- Total about 3,320 → **about 3,340** €.

## 2026-12-01 (evening): v31
- Section 0: the neutral check now asks only which boxes already have one (point 8 decided).
- "Not priced yet": 2 wall-mounted black nightstands 45×35 for the Bedroom (Zel's photo `images/Zidni nocni ormaric.jpeg`). Total unchanged, about 3,340 €.

## 2026-12-01 (night): v32, control scheme (Zel)
- Section 2: VIMAR push-buttons (150 est.) → Shelly Wall Switch 2 × 24 (8.95, shelly.com) + Wall Switch 1 × 5 (8 est.); Shelly i4 5 → 8 (85 → 135); bed push buttons → boxes only (60 → 20). 892 → 1,007.
- Section 3: open point 9 decided (modules, no new motors).
- New section 10: Shelly Wall Display X2i (199.53, Shelly EU store per Notebookcheck, Feb 2026) + box, about 8 presence sensors (40 est.), 3 Shelly 1PM Mini Gen4 (fans, Balcony lantern), 2 humidity sensors (35 est.) = 667.
- Total about 3,340 → **about 4,120** €.
- Correction (review, same night): Wall Switch 2 is 23 (15 scene pairs + 8 shutter pairs), not 24: 215 → 206; section 2 998; total **about 4,110** €.

## 2026-12-02: v33 (Zel: Matter and Wi-Fi first, leak sensor)
- Section 6: 5 Gledopto Zigbee (65) → 5 Shelly Plus RGBW PM (155), Claude's proposal; 464 → 554. Section 10: + water leak sensor (30 est.), 667 → 697. ZBT-2 stays as the backup radio. Total about 4,110 → **about 4,230** €.

## 2026-12-02: v34 (fans without humidity sensors)
- Section 10: − 2 humidity sensors (70 est.), the fans use the presence sensors (Zel); 697 → 627. Total about 4,230 → **about 4,160** €. The consultants will check and update the list (Zel).

## 2026-12-02: v35 (switch corrections)
- Section 2: i4 8 → 9, Wall Switch 2 23 → 24 (hall-switch-3), Wall Switch 1 5 → 3 and the 4 bed boxes out; 998 → 988. Total about 4,160 → **about 4,150** €.

## 2026-12-02: v36 (bed switches VIMAR)
- Section 2: Wall Switch 2 24 → 22; + 2 VIMAR 09066 (12 est.) and 1 narrow socket 09203 (6 est.); 988 → 1,000. Total about 4,150 → **about 4,160** €.

## 2026-12-02: v37
- KAJPLATS 8 → 7 (living-table-lamp-1 removed); section 4 149 → 140; total about 4,160 → **about 4,150** €.

## 2026-12-02: v38 (site walk)
- Section 2: i4 9 → 8, Wall Switch 2 22 → 15, Wall Switch 1 3 → 1, Wall Switch 4 new 4 (10 est. each); 1,000 → 944. Section 3: 14 → 13 motors, 374 → 348. Total about 4,150 → **about 4,070** €.

## 2026-12-03: room rename (Zel)
- Bedroom → Master bedroom (`masbed`), Bedroom bathroom → Master bathroom (`masbath`), Bathroom → Guest bathroom (`guesbath`), Laundry → Technical room (`tech`). Item codes keep type and number (e.g. bedroom-wall-light-2 → masbed-wall-light-2); full old → new table in `05-works/old-codes.md`. Earlier entries in this journal keep the old names.
- `shopping-list.md` v39: codes and room names; no quantity or price change.

## 2026-12-04: Shelly EU store prices of 2026-12-03, presence sensors, frames (Zel, 2026-12-03)
- `shopping-list.md` **v40**: Shelly prices from the Shelly EU store (2PM Gen4 29.90, 1PM Mini Gen4 21.90, i4 Gen4 16.90, Plus RGBW PM 30.90, Wall Display X2i 226.90, Wall Switch 1/2/4 8.90). Dimmer Gen4 (39.90) sold out → Dimmer Gen3 29.90 × 12. New: Shelly frames 14 × 1-gang (4.90, out of stock) + 3 × 2-gang (8.90); 8 × Shelly Presence Gen4 69.90; 8 × VIMAR 09292.C 16.16; 8 box sets (est.); 8 C-to-C cables (est.); 1 × 45° adapter 3.98 + shipping; Shelly Flood Gen4 34.90. Plates: the builder fits them after the second painting, so only the Shelly frames and the two double-socket plates are bought.
- Totals: section 2 944 → 924, 3 348 → 389, 9 118 → 114, 10 627 → 1,147; total about 4,070 → **about 4,600 €**.

## 2026-12-04: one lamp table (`lamps.md`, `lamps.py`) (Zel agreed)
- **What:** new `lamps.md`, one row per light code (53, all light codes of the model): product (short name as in the shopping list), lamps, bulbs per lamp, render role. New `lamps.py` (system python3) writes the lamp and bulb counts into `shopping-list.md` section 4 between `<!-- lamp-counts -->` markers (replaces the hand-written "GU10 count") and prints warnings: model codes ↔ table, role ↔ `07-blender/make_lights.py` RULES and `groups.json` lamp data, Qty cells ↔ table. `shopping-list.md` **v41**: the counts block and the "Quantities come from" line; no quantity or price changed.
- **Why:** the same lamp facts were kept by hand in `05-works/light-points.md`, `05-works/smart-home.md` section 6, `shopping-list.md` and `07-blender/groups.json`, and drifted apart.
- **First run:** all 53 model codes are in the table, all roles match RULES. One warning: SOLHETTA GU10 Qty 31, table 29 (the table counts Explore Long at guest-wall-light-1 and kid-wall-light-1 with 1 bulb, `OPEN-DECISIONS.md` item 4 A; 31 = item 4 B). Left at 31 for Zel to decide.
- **Next:** Zel decides GU10 31 or 29 (item 4). Later: `05-works/light-points.md` (Product column) and `smart-home.md` section 6 rows 11–13, 25 could point to `lamps.md` instead of repeating the products and counts (05-works agent).

## 2026-12-04: item 4 decided, 31 GU10 (Zel)
- Reading lights = NYMÅNE up/down: anthracite 4 (52 €), white 3 (39 €); both Explore Long rows and the sample line removed; section 5 = 189 €, total about 4,550 €. `lamps.md`: the two lights and the hall/corridor spots now role gu10. `lamps.py`: 31 GU10, 0 warnings. Shopping list **v42**.

## 2026-12-04: simpler repo, stage 1: moves and renames only (Zel)
- What: `lamps.py` moved to `scripts/` and reads the model file itself; `images/` moved to `03-design/images/` and `02-as-built/photos/Garage/`.
- Why: Zel wants the repo simpler and easy to follow by links. The name now says the kind of file: `scripts/` = the agent's tools, `.gen.` = generated, the rest hand-written (`AGENTS.md`, "Goals of this repo"). No content changed; every script gives the same output as before.
- Next: the shopping list is generated from the room tables (stage 3).

## 2026-12-04: products.md (Zel: part names should link to the product page)
- What: new `products.md`, one row per product (link, shop, price), Kid room parts so far; links and prices copied from `shopping-list.md`. `05-works/scripts/rooms.py` links the part names on the room pages to it.
- Next: all products move here and `shopping-list.md` is generated from it and the room tables (stage 3).
