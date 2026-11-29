# Hrnetička shopping list: lights, switches, smart home (draft 1, 2026-11-29)

Sources:
- Quantities: `Hrneticka-smart-home.md` (section 6) and `Hrneticka-wall-light-points-DRAFT.md`, model v25.
- Prices: shop pages checked on 2026-11-29. "est." = seen only in a search result or a price comparison, not on the shop's own page.
- **[n]** = waits for smart-home open point n.

**Shops:**
- IKEA hr, Art Rasvjeta (art-rasvjeta.hr) and Conrad: Croatian, or with Croatian prices (found via nabava.net).
- Domadoo (FR): official Home Assistant reseller, with almost all the smart-home parts.
- alternate.de, shelly.com: EU.

## 0 Before buying in bulk
1. **One sample each:**
   - KAJPLATS GU10 bulb: check the beam angle, which IKEA doesn't publish, and the light at 2700 K;
   - NYMÅNE up/down light: anthracite or truly black? where does the cable enter?
   - Explore Long reading light.

   Buying 27 GU10 bulbs untested would cost more than a sample.
2. **Site checks**, about 15 minutes with the power off:
   - box depth (point 1);
   - neutral in the switch box (point 4);
   - number of shutter motors (point 5);
   - the brand on the switch carriers. The hall switch (IMG_1958) has **no cover plate yet**: only a white rocker on a black carrier. So the push-button inserts and the plates are still to buy, and the range may still be open.
3. **New finding about radios** (open point 6): IKEA's current smart range is **Matter over Thread**, not Zigbee: the KAJPLATS bulbs, the BILRESA remotes, MYGGSPRAY and DUBBELKISEL.
   - Your DIRIGERA already serves these, as a Thread border router and Matter bridge, and shares them with Home Assistant (to confirm on your DIRIGERA).
   - Proposal: **DIRIGERA for the IKEA parts, one ZBT-2 as a Zigbee radio** for the rest (Hue sensor, Gledopto strip controllers). No second ZBT-2.

## 1 Hub and network
| # | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| 1 | Home Assistant Green | 1 | 179 (alza.at 138.90 est.) | 179 | Domadoo / alza.at | no radio built in |
| 2 | Home Assistant Connect ZBT-2 + 1 m USB extension cable | 1 | 45 | 45 | Domadoo | Zigbee [6] |
| 3 | CAT6 cable, RJ45 socket, box | 1 set | – | 25 est. | local | hub place [7] |
| | | | | **249** | | |

## 2 Switches and modules
| # | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| 4 | Shelly i4 Gen4 (37×42×15, **needs neutral**) | 7 (DA, MS, HB, DB, DC, DD, S10) | 16.90 est. | 118 | Domadoo | [1] [4] |
| 5 | Shelly 2PM Gen4 (37×42×16, needs neutral) | 2 (KU1, KU2) | 32.70 | 65 | Protis (nabava.net) | bathroom ceiling + mirror |
| 6 | Blue 1.5 mm² wire (neutral into the switch boxes) | 30 m | – | 15 est. | local | [4] |
| 7 | Momentary push-button inserts + cover plates in the chosen range | 9 positions (2 buttons each; MS and DA 3) | – | 150 est. | local | brand and range on site |
| 8 | Push button in its own box at the beds | 4 (TB1, TB2, TC, TD) | – | 60 est. | local | [8] |
| | | | | **408** | | |

**If there is no neutral and it can't be pulled:** an i4 has no alternative, because it needs a neutral. The only Gen4 modules without one are the 1L, 2L and Dimmer Gen4. They draw power through the lamp, so they need a plain lamp behind them, not a smart bulb. Sonoff ZBMINI-L2 (Zigbee, 40×32×19, no neutral, 13.00 €, tinytronics.nl) has the same limit.

**Battery fallback** (option 3): no remote runs on a single AA (confirmed again). Options:
- IKEA BILRESA dual button (2× AAA, Thread), 4.99 € at IKEA hr;
- RODRET or SOMRIG (1× AAA): not sold at IKEA hr;
- Senic kinetic switch (no battery), about 63 € est.

## 3 Shutters [5]
| # | Item | Qty | € each | € | Note |
|---|---|---|---|---|---|
| 9 | Shelly 2PM Gen4 in cover mode, one per motor | 14 (plan; count on site) | 32.70 | 458 | there is no Gen4 "Shutter" model; the 2PM does it |

## 4 Bulbs
| # | Item | Qty | € each | € | Note |
|---|---|---|---|---|---|
| 10 | **IKEA KAJPLATS GU10**, white spectrum, **CRI 90**, 575 lm, Matter over Thread | 14 wall lights (5 up/down × 2 + 4 reading × 1) | 7.99 | 112 | [8] A: the only smart GU10 found with CRI ≥ 90. Brighter than LEDARE (345 lm), so about 60 % gives the rendered light. Beam not published (sample) |
| 11 | KAJPLATS GU10 for the ceiling spots | 13 (hall 5, corridor 2, laundry 6) | 7.99 | 104 | [8] |
| 12 | KAJPLATS E27, 1,055 lm | 7 (living 3, bedroom 1, Sara 2, guest room 1) + 1 (L3 table lamp) | 8.99 | 72 | the ceiling fittings themselves are not chosen yet |
| | | | | **288** | |

Other smart GU10 bulbs are CRI 80–83 (Hue 80, Innr 83, LEDVANCE 80). Nanoleaf Essentials has the widest beam (60°), but its CRI is uncertain and it costs 19.99 € est.

## 5 Wall lights
| # | Item | Qty | € each | € | Shop | For |
|---|---|---|---|---|---|---|
| 13 | IKEA NYMÅNE up/down, hardwired, 2× GU10, 15×Ø7 | 3 anthracite + 2 white | 12.99 | 65 | IKEA hr | 1, 10, 13 (black); 16, 17 (white, Sara) |
| 14 | Nordlux Explore Long, 1× GU10, swing arm, black or white | 3 black + 1 white | 40.00 | 160 | Art Rasvjeta | 2, 3, 12 (black); 15 (white) |
| | | | | **225** | | |

- **Alternative to 13:** Nordlux Canto Maxi 2 (true black, IP44, aluminium), 77.00 each, 385 € in total (Art Rasvjeta).
- **Alternative to 14:** IKEA NYMÅNE reading lamp, 19.99 each.
- **Difference from the model:**
  - Explore Long shines down only. The renders assume a wide shielded **up/down** light at 2, 3, 12 and 15, and no such fixture was found in Croatian shops.
  - Choose: A, down only (Explore Long, as listed); B, NYMÅNE up/down at those four as well (shielding lost).

## 6 LED strips, profiles, pucks (24 V, 2700 K)
Lengths:
- 11 niche: 5 × 0.58 = 2.9 m
- 19 hall: 1.4 m
- 20 bedroom wardrobe: 1.6 m
- 21 Sara wardrobe: 1.5 m
- 7a TV shelf: 2.5 m
- K kitchen: 0.56 + 0.78 + 1.68 = 3.0 m

| # | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| 15 | One Light COB strip, 680 lm/m, CRI 90, 5 m | 2 rolls (9.9 m: 11, 19, 20, 21, 7a) | 43.90 | 88 | Art Rasvjeta, Mall.hr | dimmed to 150–300 lm/m |
| 16 | One Light COB strip, 790 lm/m, CRI 90, 5 m | 1 roll (K, 3.0 m) | 30.40 | 30 | Art Rasvjeta | 790 instead of the 900 lm/m planned for the kitchen: about 12 % less on the worktop |
| 17 | One Light aluminium profile with opal cover, 2 m | 7 (12.9 m) | 26.20 | 183 | Art Rasvjeta | |
| 18 | Gledopto GL-C-009P, Zigbee, 12–54 V | 6 (11, 19, 20, 21, 7a, K) | 8.99 est. | 54 | Domadoo | |
| 19 | Mean Well 24 V power supply (LPV-60-24 or LRS-75-24) | 6 | 16 est. | 96 | Chipoteka / nabava.net | size per run when ordering |
| 20 | IKEA MITTLED puck, 150 lm, 2700 K, CRI > 90 | 2 (6, 7) | 9.99 | 20 | IKEA hr | |
| 21 | IKEA TRÅDFRI driver 30 W (for the pucks) | 1 | 29.99 | 30 | IKEA hr | |
| | | | | **501** | | |

## 7 Bathrooms
| # | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| 22 | Mirror 70×70 with LED border, IP44, hardwired, 2700–3000 K | 3 (M1, M1b, M2) | 130 est. | 390 | – | **not found yet**: Ksix Aqua 70×70 is 3000 K and IP44 but has speakers, and only one is left at Mall.hr (139.30 €). REA 70×70 TOP (109–127 €) doesn't list its colour temperature. Mirrors with adjustable colour may go back to a default colour after the relay cuts power |
| 23 | IKEA BARLAST ceiling light, IP44, 900 lm, 2700 K | 2 | 5.99 | 12 | IKEA hr | plain lamp, switched by the 2PM |
| | | | | **402** | | |

## 8 Picture lights (wait until the pictures are chosen)
| # | Item | Qty | € each | € | Note |
|---|---|---|---|---|---|
| 24 | Paulmann Galeria Beam Fifty, 45 cm, 2700 K, hardwired, **not dimmable**, CRI not published | 2 (5, 18) | 104.99 | 210 | Conrad (nabava.net) |
| 25 | Paulmann Galeria Beam Sixty, 58.5 cm, 1,050 lm | 1 (8) | 119.99 | 120 | |
| 26 | 100 cm picture light (9) | 1 | 300 est. | 300 | **not found**: Betec Angulus 100 (CRI > 90) has no price |
| | | | | **630** | |

None found has CRI ≥ 95, the target for the pictures. The Paulmann lights can't be dimmed, so only on/off from the smart home. Pooky is CRI 80 and a UK shop, so customs apply.

## 9 Sensor and other
| # | Item | Qty | € each | € | Note |
|---|---|---|---|---|---|
| 27 | Philips Hue outdoor sensor (lux, 2× AA, IP54, Zigbee) | 1 | 59.99 | 60 | terrace or balcony; for scenes that follow outdoor light |
| 28 | Shelly 1PM Mini Gen4 for the closet lights | 2 (bedroom wardrobe, laundry T) | 18.19 | 36 | alternate.de |
| | | | | **96** | |

Not priced yet: terrace lamps (2, type unknown), ceiling fittings for 7 room ceiling points, closet light fittings.

## Total (estimate)
| Section | € |
|---|---|
| 1 Hub and network | 249 |
| 2 Switches and modules | 408 |
| 3 Shutters [5] | 458 |
| 4 Bulbs | 288 |
| 5 Wall lights | 225 |
| 6 LED strips | 501 |
| 7 Bathrooms | 402 |
| 8 Picture lights (later) | 630 |
| 9 Sensor and other | 96 |
| **Total** | **about 3,260** |

Can be bought now, with no open point in the way: sections 1, 4 (after the sample), 5 (after the samples), 6 and 9. The rest waits for the site checks (2, 3), the mirror search (7) or the pictures (8).
