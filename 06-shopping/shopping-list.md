# Hrnetička shopping list: lights, switches, smart home

**Version:** v41 (2026-12-04)

**How to read the tables:**
- **Item** links to the maker's product page, and so does the picture.
- **Shop** links to the product at a shop in Zagreb or Croatia, or one that ships to Croatia.
- Prices are from the shop pages on 2026-11-29; **Shelly prices from the Shelly EU store on 2026-12-03, VAT included** (Zel). "est." = not seen on the shop's own page.
- **[n]** = waits for open point n (`OPEN-DECISIONS.md`, same numbers in `05-works/smart-home.md`).
- Quantities come from `05-works/smart-home.md` (section 6); lamps and bulbs from `lamps.md` (one row per light code; `lamps.py` writes the counts in section 4 and checks the Qty cells).
- Codes (`kid-wall-light-2` …) are the light and point codes of the model; see `05-works/light-points.md`.

**Shops:**
- **In Zagreb or Croatia:** IKEA Zagreb, Art Rasvjeta, iPoncomp, Protis, Conrad.hr, mall.hr, Lumories (online).
- **EU shops that deliver to Croatia:**
  - reichelt (Croatian store front);
  - shelly.com (EU store);
  - Domadoo (FR; €20.90 shipping to HR);
  - Amazon.de;
  - Wunschlicht (DE).
- Conrad.hr, mall.hr, Domadoo, shelly.com and sonoff.tech block automated checks, so I confirmed those pages through the research agents, not myself. They open normally in a browser.

## 0 Before buying in bulk
1. **One sample each first:**
   - SOLHETTA GU10 + Shelly Dimmer Gen3 on one wall light: does it dim smoothly down to low levels with only 2 × 2.5 W? Beam angle is not published (the renders assume LEDARE, 36°).
   - NYMÅNE up/down light: is anthracite black enough? Where does the cable enter?
   - Explore Long (guest-wall-light-1, kid-wall-light-1).
   - Philips Wyatt (masbed-wall-light-2, -3): buy in person at Art Rasvjeta after checking the heads on a display piece (section 5).
   - Paulmann Xana + Shelly Plus RGBW PM + Mean Well LPV-20-24 (section 8): smooth dimming, cable from the wall behind the bracket, does the head tilt?
2. **Site checks**, about 15 minutes with the power off:
   - ~~box depth~~: done, about 50–80 mm in the Living room (Zel, 2026-11-30): the modules fit behind the switches;
   - which switch boxes already have a neutral (point 8 decided: the rest get one from the socket below, `05-works/smart-home.md`);
   - number of shutter motors (open point 9 decided: one Shelly 2PM per motor);
   - ~~the brand~~: **VIMAR Neve Up** (IMG_2541) boxes. The switch fronts are now Shelly Wall Switch 1 / 2 / 4 with Shelly frames (Zel, 2026-12-01, 2026-12-03); box sizes and shapes still to measure (list in `OPEN-DECISIONS.md` item 15; drawings in the electrician PDF): one front and frame first, to check the fit;
   - free module in the bathroom hair-dryer socket boxes (masbath-socket-1, guesbath-socket-1): if there is one, the USB-C outlet for the presence sensor goes there (2 fewer box sets in section 10).
4. **Plates:** the builder fits plates on all boxes after the second painting (end of December). Only the Shelly frames (section 2) and the two double-socket plates are bought here; the USB-C boxes take a VIMAR plate only if the builder has none (Zel, 2026-12-03).
3. **Radios** (open point 10 decided, Zel 2026-12-02): **Matter and Wi-Fi first; the ZBT-2 Zigbee stick is only a backup.** The DIRIGERA keeps the owned IKEA Zigbee lamps and the IKEA Matter-over-Thread bulbs (KAJPLATS; to confirm on it) and passes them to Home Assistant over Matter.

## 1 Hub and network
| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://www.home-assistant.io/green/"><img src="https://www.home-assistant.io/images/blog/2023-09-ha10/green-intro.png" width="90" alt="Home Assistant Green"></a> | [Home Assistant Green](https://www.home-assistant.io/green/) | 1 | 188.03 | 188 | [reichelt HR](https://www.reichelt.com/hr/en/shop/product/home_assistant_green-441682) | out of stock on 2026-11-29; no radio built in |
| <a href="https://www.home-assistant.io/connect/zbt-2/"><img src="https://www.home-assistant.io/images/connect/zbt-2/og.jpg" width="90" alt="Home Assistant Connect ZBT-2"></a> | [Home Assistant Connect ZBT-2](https://www.home-assistant.io/connect/zbt-2/) + 1 m USB extension cable | 1 | 47.27 | 47 | [reichelt HR](https://www.reichelt.com/hr/en/shop/product/home_assistant_connect_zbt-2-441685) | out of stock; Zigbee, backup only (Zel, 2026-12-02) |
| | CAT6 cable, RJ45 socket, box | 1 set | – | 25 est. | local | hub in the Technical room (tech-hub-1) |
| | | | | **260** | | |

## 2 Switches and modules
| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://www.shelly.com/products/shelly-i4-gen4"><img src="https://cdn.shopify.com/s/files/1/0871/9967/8813/files/Shelly-i4-Gen4_main-image_e2ac5f5f-e1ff-4866-ba2b-a429292dece2.png?v=1791267466" width="90" alt="Shelly i4 Gen4"></a> | [Shelly i4 Gen4](https://www.shelly.com/products/shelly-i4-gen4): 4 inputs, 37×42×15, **needs a neutral** | 8: living-switch-1, living-switch-2 (Terrace pair), hall-switch-2, masbed-switch-1 (Balcony pair), masbed-switch-2, kid-switch-1, kid-switch-2 (Terrace pair), guest-switch-2 (hall-switch-1 and tech-switch-1 get a Dimmer Gen3) | 16.90 | 135 | [Shelly EU store](https://www.shelly.com/products/shelly-i4-gen4) | [8]; Gen4, not Gen3 |
| <a href="https://www.shelly.com/products/shelly-2pm-gen4"><img src="https://cdn.shopify.com/s/files/1/0871/9967/8813/files/Shelly-2PM-Gen4-main-image.png?v=1747723952" width="90" alt="Shelly 2PM Gen4"></a> | [Shelly 2PM Gen4](https://www.shelly.com/products/shelly-2pm-gen4): 2 channels, 37×42×16, needs a neutral | 2: masbed-switch-3 (Master bathroom), hall-switch-3 (Guest bathroom) | 29.90 | 60 | [Shelly EU store](https://www.shelly.com/products/shelly-2pm-gen4) | bathroom ceiling light + mirror; 26.74 at [iPoncomp.hr](https://iponcomp.hr/shop/proizvod/shelly-2pm-gen4-wifi-bt-relej-s-mjerenjem-potrosnje-za-dva-strujna-kruga/2450506) (shipping €15 per order) |
| | Blue 1.5 mm² wire, for the neutral in the switch boxes | 30 m | – | 15 est. | local | [8] |
| | [Shelly Wall Switch 2](https://www.shelly.com/products/shelly-wall-switch-with-2-buttons-white): wired 2-button wall switch (up, down) for Shelly modules, white or black | 15: 9 scene pairs + 6 shutter pairs (list in `05-works/smart-home.md` section 6, row 7) | 8.90 | 134 | [Shelly EU store](https://www.shelly.com/products/shelly-wall-switch-with-2-buttons-white) | Zel, 2026-12-01: Shelly's own switches instead of VIMAR push-buttons. 70×70 mm; **frame not included** (below); fit per box: electrician PDF, box pages |
| | [Shelly Wall Switch 4](https://www.shelly.com/products/shelly-wall-switch-with-4-buttons-white): the 4-button version | 4: living-switch-2 (2 shutters), kid-switch-2 (shutter + Terrace), hall-switch-3 and masbed-switch-3 (up/down + fan) | 8.90 | 36 | [Shelly EU store](https://www.shelly.com/products/shelly-wall-switch-with-4-buttons-white) | Zel, 2026-12-02 |
| | Shelly Wall Switch 1: the 1-button version | 1: hall-switch-2 "all off" | 8.90 | 9 | Shelly EU store | Zel, 2026-12-01 |
| | [Shelly frame for the Wall Switch, 1-gang, white](https://www.shelly.com/products/shelly-frame-for-wall-switch-white) | 14 (every Shelly box with one front) | 4.90 | 69 | Shelly EU store | out of stock on 2026-12-03; per box: `05-works/smart-home.md` section 4 |
| | Shelly frame for the Wall Switch, 2-gang, white (with plate) | 3: living-switch-2, hall-switch-2, masbed-switch-1 (two fronts each) | 8.90 | 27 | Shelly EU store | Zel, 2026-12-03 |
| | VIMAR Neve Up [09066](https://www.vimar.com/en/int/catalog/product/index/code/09066): two push-buttons in 1 module, white | 2: masbed-button-1, -2 | 12 est. | 24 est. | local (VIMAR dealer) | Zel, 2026-12-02; same switch on both sides |
| | VIMAR Neve Up [09203](https://www.vimar.com/en/int/catalog/product/index/code/09203): narrow socket P17/11 with earth, 1 module, white | 1: south side of the bed, instead of the Schuko | 6 est. | 6 est. | local (VIMAR dealer) | takes a Euro plug, not a Schuko plug |
| | Bigger box for living-switch-1 (drywall, room for the module) | 1 | – | 10 est. | electrician | Zel: the box is too small (IMG_2540) |
| | Double socket: VIMAR Neve Up, 2 universal sockets, 4-module box, carrier, plate | 2: living-socket-1 (replaces the single one), hall-socket-1 (new, fed from masbed-socket-3) | 20 est. | 40 est. | local (VIMAR dealer) | for the night lights (section 9) |
| | [Shelly Dimmer Gen3](https://www.shelly.com/products/shelly-dimmer-gen3): dimmer for plain lamps, 2 inputs; with the neutral every box gets, no bypass | 12: 9 wall lights + 2 spot circuits (hall-switch-1 box: Hall + Corridor; tech-switch-1 box) + 1 terrace (terrace-wall-light-1, -2) | 29.90 | 359 | [Shelly EU store](https://www.shelly.com/products/shelly-dimmer-gen3) | open point 12 B (Zel, 2026-11-30). The Dimmer Gen4 (39.90) is sold out, so Gen3 (Zel, 2026-12-03). In the two spot boxes it replaces the i4 (its inputs take the up/down buttons) |
| | | | | **924** | | |

**If there is no neutral and none can be pulled:** the i4 can't be used. The only Shelly modules without a neutral are the 1L, 2L and the dimmers (Gen3, Gen4); they work only with a plain lamp behind them, not a smart bulb.

| Picture | Fallback | € | Shop | Note |
|---|---|---|---|---|
| <a href="https://sonoff.tech/en-eu/products/sonoff-zbmini-extreme-zigbee-smart-switch-zbminil2"><img src="https://cdn.shopify.com/s/files/1/0742/9963/8001/files/sonoff-zbminil2-extreme-zigbee-smart-switch-no-neutral-required-1.jpg?v=1774343804" width="90" alt="Sonoff ZBMINI-L2"></a> | [Sonoff ZBMINI-L2](https://sonoff.tech/en-eu/products/sonoff-zbmini-extreme-zigbee-smart-switch-zbminil2): Zigbee, no neutral, 40×32×19 | 21.10 | [Protis](https://www.protis.hr/products/details/sonoff-zigbee-smart-switch-zbminil2/226159) | for plain lamps only, like the 1L/2L |
| <a href="https://www.ikea.com/hr/hr/p/bilresa-daljinski-upravljac-bijela-pametno-dvije-tipke-70617872/"><img src="https://www.ikea.com/hr/hr/images/products/bilresa-daljinski-upravljac-bijela-pametno-dvije-tipke__1402959_pe969197_s5.jpg" width="90" alt="IKEA BILRESA remote"></a> | [IKEA BILRESA remote, 2 buttons](https://www.ikea.com/hr/hr/p/bilresa-daljinski-upravljac-bijela-pametno-dvije-tipke-70617872/): 2× AAA, Thread | 4.99 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/bilresa-daljinski-upravljac-bijela-pametno-dvije-tipke-70617872/) | battery option 3. RODRET (1× AAA) is discontinued; [BILRESA scroll wheel](https://www.ikea.com/hr/hr/p/bilresa-daljinski-upravljac-bijela-pametno-pokretni-kotacic-90617456/) 7.99 replaces it. No single-AA remote exists |

## 3 Shutters (open point 9 decided: a module per motor, no new motors)
| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://www.shelly.com/products/shelly-2pm-gen4"><img src="https://cdn.shopify.com/s/files/1/0871/9967/8813/files/Shelly-2PM-Gen4-main-image.png?v=1747723952" width="90" alt="Shelly 2PM Gen4"></a> | [Shelly 2PM Gen4](https://www.shelly.com/products/shelly-2pm-gen4) in cover mode, one per motor | 13 (plan, with 2 at the Living-room terrace door; count on site) | 29.90 | 389 | [Shelly EU store](https://www.shelly.com/products/shelly-2pm-gen4) | no Gen4 "Shutter" model exists; the 2PM does it. 26.74 at iPoncomp.hr |

## 4 Bulbs
| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| | [IKEA SOLHETTA GU10 345 lm, dimmable](https://www.ikea.com/hr/hr/p/solhetta-led-zarulja-gu10-345-lm-prigusivo-20584096/): 2.5 W, 2700 K, plain (not smart). LEDARE (the renders' bulb) is not on IKEA Croatia | 31 = 18 wall lights + 13 ceiling spots (see the lamp counts below) | 2.49 | 77 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/solhetta-led-zarulja-gu10-345-lm-prigusivo-20584096/) | open point 12 B (Zel, 2026-11-30); 31 also covers item 4 B; the price was seen on the IKEA page 2026-11-30 |
| <a href="https://www.ikea.com/hr/hr/p/kajplats-led-zarulja-e27-1055-lm-pametno-bijeli-spektar-kugla-opalno-bijela-20608592/"><img src="https://www.ikea.com/hr/hr/images/products/kajplats-led-zarulja-e27-1055-lm-pametno-bijeli-spektar-kugla-opalno-bijela__1452572_pe991091_s5.jpg" width="90" alt="IKEA KAJPLATS E27"></a> | [IKEA KAJPLATS E27, 1,055 lm, opal](https://www.ikea.com/hr/hr/p/kajplats-led-zarulja-e27-1055-lm-pametno-bijeli-spektar-kugla-opalno-bijela-20608592/) | 7: living-ceiling-light-1–3, masbed-ceiling-light-1, kid-ceiling-light-1–2, guest-ceiling-light-1 | 8.99 | 63 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/kajplats-led-zarulja-e27-1055-lm-pametno-bijeli-spektar-kugla-opalno-bijela-20608592/) | the ceiling fittings themselves are not chosen yet |
| | | | | **140** | | |

**Lamp and bulb counts** (written by `lamps.py` from `lamps.md`, one row per light code; don't edit between the markers, edit `lamps.md` and run the script):
<!-- lamp-counts -->
| Product | Qty | For |
|---|---|---|
| IKEA BARLAST ceiling light | 2 | masbath-ceiling-light-1, guesbath-ceiling-light-1 |
| IKEA MITTLED LED spot | 2 | living-shelf-light-1, -2 |
| IKEA NYMÅNE up/down, hardwired, anthracite | 3 | masbed-wall-light-1, tech-wall-light-1, guest-wall-light-2 |
| IKEA NYMÅNE up/down, hardwired, white | 2 | kid-wall-light-2, -3 |
| Nordlux Explore Long, black | 1 | guest-wall-light-1 |
| Nordlux Explore Long, white | 1 | kid-wall-light-1 |
| One Light COB strip 7843E/EW | 1 strip (bought by the roll) | living-led-strip-2 |
| One Light COB strip 7844/EW | 5 strips (bought by the roll) | living-led-strip-1, hall-led-strip-1, corridor-led-strip-1, masbed-led-strip-1, kid-led-strip-1 |
| Paulmann Xana 95575 | 6 | living-picture-light-1, -2, -3, hall-picture-light-1 |
| Philips Wyatt | 2 | masbed-wall-light-2, -3 |
| REA LED mirror 70×70 TOP | 3 | masbath-mirror-light-1, -2, guesbath-mirror-light-1 |
| IKEA KAJPLATS E27 | 7 bulbs | living-ceiling-light-1, -2, -3, masbed-ceiling-light-1, kid-ceiling-light-1, -2, guest-ceiling-light-1 |
| IKEA SOLHETTA GU10 | 29 bulbs | hall-spot-1, -2, -3, -4, -5, corridor-spot-1, -2, masbed-wall-light-1, -2, -3, tech-spot-1, -2, -3, -4, -5, -6, tech-wall-light-1, kid-wall-light-1, -2, -3, guest-wall-light-1, -2 |
| **GU10 bulbs in all** | **29** | |

Bulbs not known yet: terrace-wall-light-1, -2, balcony-wall-light-1.

Not bought here: (not chosen) ceiling fitting: living-ceiling-light-1, -2, -3, masbed-ceiling-light-1, kid-ceiling-light-1, -2, guest-ceiling-light-1; (owned) IKEA PILSKOTT LED pendant 97: living-pendant-1; (owned) IKEA PILSKOTT LED floor lamp 112: living-floor-lamp-2; (model only): living-table-lamp-2, guest-table-lamp-1; (as built): hall-spot-1, -2, -3, -4, -5, corridor-spot-1, -2, tech-spot-1, -2, -3, -4, -5, -6; (installed) facade lamp, type unknown: terrace-wall-light-1, -2; (installed) outdoor wall lantern: balcony-wall-light-1.
<!-- /lamp-counts -->

GU10: the table counts the Explore Long at guest-wall-light-1 and kid-wall-light-1 with 1 bulb each (`OPEN-DECISIONS.md` item 4 A, as listed); NYMÅNE up/down there (item 4 B) takes 2 each, 2 more.

## 5 Wall lights
| Picture | Item | Qty | € each | € | Shop | For |
|---|---|---|---|---|---|---|
| <a href="https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-gore-dolje-umrezena-antracit-20415211/"><img src="https://www.ikea.com/hr/hr/images/products/nymane-zidna-lampa-gore-dolje-umrezena-antracit__0611154_pe685363_s5.jpg" width="90" alt="IKEA NYMÅNE up/down, anthracite"></a> | [IKEA NYMÅNE up/down, hardwired, anthracite](https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-gore-dolje-umrezena-antracit-20415211/): 2× GU10, 15×Ø7 | 3 | 12.99 | 39 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-gore-dolje-umrezena-antracit-20415211/) | masbed-wall-light-1, tech-wall-light-1, guest-wall-light-2 |
| <a href="https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-gore-dolje-umrezena-bijela-60397861/"><img src="https://www.ikea.com/hr/hr/images/products/nymane-zidna-lampa-gore-dolje-umrezena-bijela__0556059_pe660485_s5.jpg" width="90" alt="IKEA NYMÅNE up/down, white"></a> | [IKEA NYMÅNE up/down, hardwired, white](https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-gore-dolje-umrezena-bijela-60397861/) | 2 | 12.99 | 26 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-gore-dolje-umrezena-bijela-60397861/) | kid-wall-light-2, kid-wall-light-3 |
| <a href="https://art-rasvjeta.hr/wyatt-philips-led-reflektor-spot-2xgu10-crni/41232/product/"><img src="https://art-rasvjeta.hr/slike/velike/wyatt-philips-led-reflektor-spot-2xgu10-crni-93880-02079111.webp" width="90" alt="Philips Wyatt 2× GU10, black"></a> | [Philips Wyatt ceiling/wall spot 2× GU10, black](https://www.assets.signify.com/is/content/Signify/DE.de_DE.8721103143419): bar 24 × 12 × 9.4 cm, two heads that turn and tilt, hardwired, no switch or USB, bulbs not included. Mounted with one head up and one down | 2 | 49.00 | 98 | [Art Rasvjeta](https://art-rasvjeta.hr/wyatt-philips-led-reflektor-spot-2xgu10-crni/41232/product/) | masbed-wall-light-2, masbed-wall-light-3 (Zel, 2026-12-01). **Buy in person**, see the note below |
| <a href="https://www.nordlux.com/en-GB/product/261248/2612481003"><img src="https://nordluxpimdata.blob.core.windows.net/nordlux-product-images/Explore%202612481003_1.jpg" width="90" alt="Nordlux Explore Long, black"></a> | [Nordlux Explore Long, black](https://www.nordlux.com/en-GB/product/261248/2612481003): 1× GU10, swing arm, aimable head | 1 | 40.00 | 40 | [Art Rasvjeta](https://art-rasvjeta.hr/explore-long-zidna-lampa-crna-gu10ip205w220-240v/38399/product/) | guest-wall-light-1 |
| <a href="https://www.nordlux.com/en-GB/product/261248/2612481001"><img src="https://nordluxpimdata.blob.core.windows.net/nordlux-product-images/Explore%202612481001_1.jpg" width="90" alt="Nordlux Explore Long, white"></a> | [Nordlux Explore Long, white](https://www.nordlux.com/en-GB/product/261248/2612481001) | 1 | 40.00 | 40 | [Art Rasvjeta](https://art-rasvjeta.hr/explore-long-zidna-lampa-bijela-gu10ip205w220-240v/38400/product/) | kid-wall-light-1 |
| | | | | **243** | | |

**Alternatives:**

| Picture | Item | € each | Shop | Instead of |
|---|---|---|---|---|
| <a href="https://www.nordlux.com/en-GB/product/4972/49721203"><img src="https://nordluxpimdata.blob.core.windows.net/nordlux-product-images/Canto%2049721203_1.jpg" width="90" alt="Nordlux Canto Maxi 2"></a> | [Nordlux Canto Maxi 2, black](https://www.nordlux.com/en-GB/product/4972/49721203): true black, IP44, aluminium | 77.00 | [Art Rasvjeta](https://art-rasvjeta.hr/canto-maxi-2-zidna-svjetiljka-crna/30732/product/) | NYMÅNE up/down (all 5: 385 € in total) |
| <a href="https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-za-citanje-umrezena-antracit-10415216/"><img src="https://www.ikea.com/hr/hr/images/products/nymane-zidna-lampa-za-citanje-umrezena-antracit__0652464_pe707536_s5.jpg" width="90" alt="IKEA NYMÅNE reading lamp"></a> | [IKEA NYMÅNE reading lamp, hardwired, anthracite](https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-za-citanje-umrezena-antracit-10415216/) | 19.99 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-za-citanje-umrezena-antracit-10415216/) | Explore Long |

**Philips Wyatt: buy in person at Art Rasvjeta** (Zel, 2026-12-01). Philips publishes no tilt or turn angles, so check a display piece in the showroom before paying (phone first: is one on display?):
1. Each head tilts until it lies flat along the wall (about 90°).
2. Each head turns around its stem far enough that, with the bar on the wall, one head points straight up and the other straight down. If a stop blocks one direction, check whether a vertical bar would free it.
3. The hinges hold their position (a head must not sag).

If it fails: [Nowodvorski Eye Spot 7022006](https://www.lumories.hr/p/zidni-reflektor-eye-spot-dvije-zarulje-crni-7022006.html) (Lumories, 51.90 €, 6–7 weeks; tilt 85°, turn 315° from its manual; mount the bar vertically if the stop is in the way).

**Difference from the model:** Explore Long shines down only, but the renders assume a wide shielded **up/down** light at guest-wall-light-1 and kid-wall-light-1. No such fixture was found in Croatian shops. Choose (`OPEN-DECISIONS.md` item 4):
- A: down only (Explore Long, as listed);
- B: NYMÅNE up/down there as well; the shielding is lost.

## 6 LED strips, profiles, pucks (24 V, 2700 K)
Lengths:
- corridor-led-strip-1 (shelf niche): 5 × 0.58 = 2.9 m
- hall-led-strip-1 (under the top cabinet): 1.4 m
- masbed-led-strip-1 (wardrobe top): 1.6 m
- kid-led-strip-1 (wardrobe top): 1.5 m
- living-led-strip-1 (TV shelf): 2.5 m
- living-led-strip-2 (kitchen cabinets): 0.56 + 0.78 + 1.68 = 3.0 m

| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://www.1-light.eu/en/product/7844ew"><img src="https://www.1-light.eu/Assets/materials/images/NEW2022EDITION3/7844.jpg" width="90" alt="One Light COB strip 680 lm/m"></a> | [One Light COB strip 7844/EW](https://www.1-light.eu/en/product/7844ew): 8 W/m, 680 lm/m, CRI 90, 5 m | 2 rolls (9.9 m: all strips except living-led-strip-2) | 43.90 | 88 | [Art Rasvjeta](https://art-rasvjeta.hr/led-traka-24vdc-8wm-cob-led-680lmm-2700k-ip20-8mm-5m-cri90/4907/product/) | dimmed to 150–300 lm/m |
| <a href="https://www.1-light.eu/en/product/7843eew"><img src="https://www.1-light.eu/Assets/materials/images/NEW%202025%20EDITION%202/7843E.jpg" width="90" alt="One Light COB strip 790 lm/m"></a> | [One Light COB strip 7843E/EW](https://www.1-light.eu/en/product/7843eew): 10 W/m, 790 lm/m, CRI 90, 5 m | 1 roll (living-led-strip-2, 3.0 m) | 30.40 | 30 | [Art Rasvjeta](https://art-rasvjeta.hr/led-traka-cob-24vdc-10wm-400ledm-790lmm-2700k-ip20-5mm-cri90/30022/product/) | 790 instead of the planned 900 lm/m: about 12 % less light on the worktop |
| <a href="https://www.1-light.eu/en/product/7909tral"><img src="https://www.1-light.eu/Assets/materials/images/NEW2022EDITION3/7909TR.jpg" width="90" alt="One Light aluminium profile"></a> | [One Light aluminium profile 7909TR/AL](https://www.1-light.eu/en/product/7909tral), 2 m, opal cover | 7 (12.9 m) | 26.20 | 183 | [Art Rasvjeta](https://art-rasvjeta.hr/alu-profil-2m-pc-opal-diffuser/5113/product/) | |
| | [Shelly Plus RGBW PM](https://www.shelly.com/products/shelly-plus-rgbw-pm): Wi-Fi 24 V dimmer (as in section 8) | 5 (one per strip; living-led-strip-1 is on the TV Shelly, section 8) | 30.90 | 155 | [Shelly EU store](https://www.shelly.com/products/shelly-plus-rgbw-pm) | replaces the Gledopto GL-C-009P (Zigbee, 12.99), because Zel prefers Matter and Wi-Fi (2026-12-02); Claude's proposal |
| <a href="https://www.meanwell.com/webapp/product/search.aspx?prod=LPV-60"><img src="https://cdn-reichelt.de/resize/600%2F-/web/xxl_ws/A500%2FLPV-60.png?type=ProductXxl&resize=600%252F-&" width="90" alt="Mean Well LPV-60-24"></a> | [Mean Well LPV-60-24](https://www.meanwell.com/webapp/product/search.aspx?prod=LPV-60): 24 V, 60 W, IP67 | 6 | 12.92 | 78 | [reichelt HR](https://www.reichelt.com/hr/en/shop/product/switching_power_supply_for_led_60_w_24_v_0_25_a-100627) | in stock; check the watts per run when ordering. The one behind the TV shelf also feeds the pucks and living-picture-light-1 (about 29 W in all) |
| <a href="https://www.ikea.com/hr/hr/p/mittled-led-reflektor-prigusivo-bijela-00528662/"><img src="https://www.ikea.com/hr/hr/images/products/mittled-led-reflektor-prigusivo-bijela__0869946_pe781540_s5.jpg" width="90" alt="IKEA MITTLED"></a> | [IKEA MITTLED LED spot](https://www.ikea.com/hr/hr/p/mittled-led-reflektor-prigusivo-bijela-00528662/): 150 lm, 2700 K, CRI > 90 | 2: living-shelf-light-1, living-shelf-light-2 | 9.99 | 20 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/mittled-led-reflektor-prigusivo-bijela-00528662/) | on the TV Shelly (section 8), not IKEA's driver; if IKEA's plug can't be cut and wired, any 24 V puck |
| | | | | **554** | | |

## 7 Bathrooms
| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://lazienka-rea.com.pl/lustro-scienne-led-70x70cm-top"><img src="https://lazienka-rea.com.pl/picture/smart/filters:quality(75):fill(white)/417408b464a85bf0c8de52cf38747066.jpg" width="90" alt="REA LED mirror 70x70 TOP"></a> | [REA LED mirror 70×70 TOP](https://lazienka-rea.com.pl/lustro-scienne-led-70x70cm-top) | 3: masbath-mirror-light-1, masbath-mirror-light-2, guesbath-mirror-light-1 | 109.00 | 327 | [mall.hr](https://www.mall.hr/ogledala/rea-ogledalo-led-70x70cm-top-100169672243) | **check before buying:** colour temperature, IP44, hardwired, and whether the light frames the edge. A mirror with adjustable colour may go back to a default colour after the relay cuts power. The Ksix 70×70 from draft 1 is no longer sold |
| <a href="https://www.ikea.com/hr/hr/p/barlast-led-stropna-zidna-lampa-bijela-00525908/"><img src="https://www.ikea.com/hr/hr/images/products/barlast-led-stropna-zidna-lampa-bijela__0772861_pe756185_s5.jpg" width="90" alt="IKEA BARLAST"></a> | [IKEA BARLAST ceiling light](https://www.ikea.com/hr/hr/p/barlast-led-stropna-zidna-lampa-bijela-00525908/): IP44, 900 lm, 2700 K | 2 | 5.99 | 12 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/barlast-led-stropna-zidna-lampa-bijela-00525908/) | plain lamp, switched by the 2PM |
| | | | | **339** | | |

## 8 Picture lights: Paulmann Xana (Zel, 2026-12-01)
The four paintings and their lights (`05-works/light-points.md`):

| Light | Painting | Painting size | Xana bars | Width |
|---|---|---|---|---|
| living-picture-light-1 | Living room, bicycle | 72×91 | 1 | 35 cm |
| hall-picture-light-1 | Hall, not chosen yet | about 90×140 | 1 | 35 cm |
| living-picture-light-2 | Living room, not chosen yet | about 150×70 | 2 side by side | 70 cm |
| living-picture-light-3 | Living room, Canadair | 210×60 | 2 side by side | 70 cm |

**How it is wired:** socket circuit 230 V → 24 V power supply → Shelly Plus RGBW PM (dims the 24 V) → thin cable in the wall → lamp. The power supply and the Shelly sit in a flush box with a white cover next to the socket that feeds the light. For living-picture-light-1 they sit behind the TV shelf and are shared with the TV strip (section 6). Two bars over one picture share one cable and dim together.

| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://uk.paulmann.com/p/led-picture-light-xana-2700k-420lm-24v-5-5w-dimmable-brushed-aluminium/95575"><img src="https://content.paulmann.com/media/68/54/4b/1651750832/95575fr01.jpg?ts=1796114651" width="90" alt="Paulmann Xana"></a> | [Paulmann Xana 95575](https://uk.paulmann.com/p/led-picture-light-xana-2700k-420lm-24v-5-5w-dimmable-brushed-aluminium/95575): 35.3 cm, 420 lm (LED 500 lm), 2700 K, CRI > 90, beam 97°, 24 V, 6 W, sticks out 27.4 cm. The lamp only: no power supply, no remote | 6 | 46.73 | 280 | [Lumories](https://www.lumories.hr/p/paulmann-assistance-xana-led-svjetlo-za-slike-dodatak-10002116.html) | delivery 9–13 days; £44.95 at Paulmann UK |
| | [Shelly Plus RGBW PM](https://www.shelly.com/products/shelly-plus-rgbw-pm): 24 V dimmer, 4 outputs, 42×37×12 mm, Wi-Fi, powered by the 24 V | 4: TV shelf (living-led-strip-1, the pucks, living-picture-light-1), living-picture-light-2, -3, hall-picture-light-1 | 30.90 | 124 | [Shelly EU store](https://www.shelly.com/products/shelly-plus-rgbw-pm) | the TV one replaces a Gledopto and the TRÅDFRI driver of section 6; 28.29 at Alternate.de |
| | [Mean Well LPV-20-24](https://www.meanwell.com/webapp/product/search.aspx?prod=LPV-20): 24 V, 20 W, 118×35×26 mm | 3: living-picture-light-2, -3, hall-picture-light-1 | 12 est. | 36 | reichelt or local | 2 bars = 12 W; about 8–9 € without VAT at DigiKey |
| | Flush box with a blank white cover, about 16×10×7 cm | 3 (concrete: living-picture-light-2; drywall: -3, hall-picture-light-1) | 10 est. | 30 | local (electrician) | next to the feeding socket; holds the power supply and the Shelly |
| | 24 V cable 2 × 1.5 mm², rated for 230 V; thin wall channel (2 × 35 cm) for the two-bar lights | about 15 m | – | 25 est. | local | |
| | | | | **495** | | |

**Lux check** (target 150–250 lx on the painting; method in `journal.md`, 2026-11-30; 40–60 % of 420 lm per bar lands on the painting), at full power: living-picture-light-1 255–380, hall-picture-light-1 135–200, living-picture-light-2 (2 bars) 320–480, living-picture-light-3 (2 bars) 265–400. The Shelly dims them into the target.

**Check on one sample first** (section 0):
1. The Shelly dims it smoothly to low levels.
2. A cable can come out of the wall behind the bracket (Paulmann shows a flat stick-on cable running over the wall).
3. The head tilts (the spec table says "fixed", the text says "adjustable").
4. Paulmann reviews (2.4/5) mention missing parts and a stick-on cable that won't hold; we use neither.

**Not chosen:** Paulmann Galeria Beam Fifty/Sixty at Bauhaus HR (old plan A, 502 €: 2–4× too bright, can't be dimmed); Astro Renoir (about 3,290 €); [Freelight Matisse 45](https://www.lumories.hr/p/led-zidna-svjetiljka-matisse-sirina-45-cm-crna-3563259.html) (156.51 €: CRI not given, its own dimmer on the lamp, 34 and 45 cm only).

### Other options looked at (2026-11-29, not chosen)
| Picture | Option | Width cm | lm | K | CRI | Dim | € each | Shop | Fits | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| <a href="https://www.amazon.de/dp/B01DOOPEZE"><img src="https://m.media-amazon.com/images/I/71-RiTVXtwL._AC_SL1500_.jpg" width="90" alt="Paulmann Galeria Beam Sixty chrome"></a> | P3 [Paulmann Galeria Beam Sixty, chrome](https://www.amazon.de/dp/B01DOOPEZE) | 58.5 | 1,050 | 2700 | n/a | no | 82.99 | [Amazon.de](https://www.amazon.de/dp/B01DOOPEZE) | living-picture-light-2; 2× for living-picture-light-3 | free delivery to Croatia |
| <a href="https://uk.paulmann.com/p/led-picture-light-mingo-3000k-810lm-230v-11w-black/95565"><img src="https://content.paulmann.com/media/9d/c1/bc/1633072725/95565fr01.jpg" width="90" alt="Paulmann Mingo"></a> | P4 [Paulmann Mingo 61.5](https://uk.paulmann.com/p/led-picture-light-mingo-3000k-810lm-230v-11w-black/95565) | 61.5 | 810 | 3000 | > 80 | no | 154.90 | [Lampenwelt.at](https://www.lampenwelt.at/p/paulmann-mingo-led-bilderleuchte-61-5-cm-alu-geb-7602863.html) | living-picture-light-2 | delivers in Austria only |
| <a href="https://www.lampenwelt.at/p/lucande-led-bilderleuchte-thibaud-84-cm-nickel-aluminium-9626110.html"><img src="https://lw-cdn.com/images/307D188E9DCC/k_ca2ff1f09d81f33646478d9a4f5d76f5;w_535;h_535;q_90/9626110.jpg" width="90" alt="Lucande Thibaud 84"></a> | P5 [Lucande Thibaud 84](https://www.lampenwelt.at/p/lucande-led-bilderleuchte-thibaud-84-cm-nickel-aluminium-9626110.html) | 83.4 | 1,393 | 3000 | 80 | no | 129.90 | [Lampenwelt.at](https://www.lampenwelt.at/p/lucande-led-bilderleuchte-thibaud-84-cm-nickel-aluminium-9626110.html) | living-picture-light-3 | the brightest single bar found for it; Austria only |
| <a href="https://www.lampenwelt.at/p/lucande-thibaud-led-bilderleuchte-nickel-51-4-cm-9626109.html"><img src="https://lw-cdn.com/images/E6FB62CA58FA/k_b2a167d2611272e8dad5c540a3a5b909;w_535;h_535;q_90/9626109.jpg" width="90" alt="Lucande Thibaud 51"></a> | P6 [Lucande Thibaud 51.4](https://www.lampenwelt.at/p/lucande-thibaud-led-bilderleuchte-nickel-51-4-cm-9626109.html) | 51.4 | 920 | 3000 | 80 | no | 99.90 | [Lampenwelt.at](https://www.lampenwelt.at/p/lucande-thibaud-led-bilderleuchte-nickel-51-4-cm-9626109.html) | living-picture-light-1, hall-picture-light-1 | Austria only |
| <a href="https://www.lampenwelt.at/p/lucande-led-bilderleuchte-dimitrij-nickel-metall-54cm-9626111.html"><img src="https://lw-cdn.com/images/5F9D3CAC0146/k_528c09b62250fed976532379b79d118c;w_535;h_535;q_90/9626111.jpg" width="90" alt="Lucande Dimitrij"></a> | P7 [Lucande Dimitrij 54](https://www.lampenwelt.at/p/lucande-led-bilderleuchte-dimitrij-nickel-metall-54cm-9626111.html) | 54.1 | 960 | 3000 | 80 | no | 89.90 | [Lampenwelt.at](https://www.lampenwelt.at/p/lucande-led-bilderleuchte-dimitrij-nickel-metall-54cm-9626111.html) | living-picture-light-1, hall-picture-light-1 | curved arm 24 cm; switch on the lamp; Austria only |
| <a href="https://www.lampenwelt.at/p/lindby-led-bilderleuchte-mailine-69-cm-nickel-schalter-9624434.html"><img src="https://lw-cdn.com/images/7BE0D09B0C59/k_1f35493d6d9d5f9d05367f5207511ff9;w_535;h_535;q_90/9624434.jpg" width="90" alt="Lindby Mailine"></a> | P8 [Lindby Mailine 69](https://www.lampenwelt.at/p/lindby-led-bilderleuchte-mailine-69-cm-nickel-schalter-9624434.html) | 69 | 678 | 3000 | 80 | no | 64.90 | [Lampenwelt.at](https://www.lampenwelt.at/p/lindby-led-bilderleuchte-mailine-69-cm-nickel-schalter-9624434.html) | living-picture-light-2 | the cheapest proper picture light; Austria only |
| <a href="https://www.lampenwelt.at/p/piktura-led-bilderleuchte-mit-schalter-silber-8570216.html"><img src="https://lw-cdn.com/images/1A6EE370F725/k_d8927e382d26be7a4e9c658b40e39214;w_535;h_535;q_90/8570216.jpg" width="90" alt="Searchlight Piktura"></a> | P9 [Searchlight Piktura](https://www.lampenwelt.at/p/piktura-led-bilderleuchte-mit-schalter-silber-8570216.html) | 68 | 600 | 3000 | n/a | no | 111.36 | [Lampenwelt.at](https://www.lampenwelt.at/p/piktura-led-bilderleuchte-mit-schalter-silber-8570216.html) | living-picture-light-2 | switch on the lamp; Austria only |
| <a href="https://www.pooky.com/products/dimmable-larger-blake-picture-light-in-antique-brass-finish"><img src="https://cdn.shopify.com/s/files/1/0550/1075/4765/files/PIBLZ101ALUBRA_AI_L_1.jpg?v=1769435102" width="90" alt="Pooky Larger Blake"></a> | P11 [Pooky Dimmable Larger Blake](https://www.pooky.com/products/dimmable-larger-blake-picture-light-in-antique-brass-finish) | 75.5 | 390 | 2700 | 80 | yes | about 125 est. (£108) | [Pooky (UK)](https://www.pooky.com/products/dimmable-larger-blake-picture-light-in-antique-brass-finish) | living-picture-light-2 | the Pooky look you liked; delivers to Europe, but you pay import tax and duty |
| <a href="https://www.mi.com/hu/product/mi-computer-monitor-light-bar/"><img src="https://www.links.hr/images/thumbs/0305899_svjetiljka-xiaomi-mi-computer-monitor-light-bar-740505006_550.jpg" width="90" alt="Xiaomi monitor light bar"></a> | L1 [Xiaomi Mi Computer Monitor Light Bar](https://www.mi.com/hu/product/mi-computer-monitor-light-bar/) | 44.8 | 270 | 2700–6500 | **95** | yes, dial (not smart) | 58.99 | [Links](https://www.links.hr/hr/svjetiljka-xiaomi-mi-computer-monitor-light-bar-740505006) | living-picture-light-1, hall-picture-light-1 | asymmetric beam meant for a desk; turn the head to the wall; needs USB power at the wall; weak |
| <a href="https://www.anodas.lt/en/yeelight-screen-light-bar-pro-libra-2-monitor-lamp"><img src="https://www.anodas.lt/image/cache/catalog/data/yeelight-screen-light-bar-pro-libra-2-monitoriaus-lempa-443606-500x500.jpg" width="90" alt="Yeelight Libra 2"></a> | L2 [Yeelight Screen Light Bar Pro Libra 2](https://www.anodas.lt/en/yeelight-screen-light-bar-pro-libra-2-monitor-lamp) | 48.6 | 350 | 2700–6000 | **95+** | yes, **Matter** | 79.90 | [Anodas (LT)](https://www.anodas.lt/en/yeelight-screen-light-bar-pro-libra-2-monitor-lamp) | living-picture-light-1, hall-picture-light-1 | smart and high CRI; USB-C power at the wall; delivery to Croatia not confirmed |
| <a href="https://www.benq.eu/en-eu/lighting/monitor-light/screenbar-halo-2.html"><img src="https://www.nabava.net/slike/artikli/512/BenQ-ScreenBar-Halo-2-monitor-light-Grey_106ab49b.jpeg" width="90" alt="BenQ ScreenBar Halo 2"></a> | L3 [BenQ ScreenBar Halo 2](https://www.benq.eu/en-eu/lighting/monitor-light/screenbar-halo-2.html) | 50 | n/a | 2700–6500 | **96** | yes, puck (not smart) | 202 | [Croatian shops (nabava.net)](https://www.nabava.net/svjetiljke-za-monitore/benq-screenbar-halo-2-cijena-1015872311) | living-picture-light-1, hall-picture-light-1 | best optics of the monitor bars; expensive, not smart |
| <a href="https://www.ikea.com/hr/hr/p/flaskpost-led-rasvjeta-za-element-zid-kromirano-20591087/"><img src="https://www.ikea.com/hr/hr/images/products/flaskpost-led-rasvjeta-za-element-zid-kromirano__1334601_pe946848_s5.jpg?f=u" width="90" alt="IKEA FLASKPOST"></a> | L4 [IKEA FLASKPOST](https://www.ikea.com/hr/hr/p/flaskpost-led-rasvjeta-za-element-zid-kromirano-20591087/), chrome, hardwired | 82 (56: 24.99) | 1,100 | 2700 | > 90 | no | 34.99 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/flaskpost-led-rasvjeta-za-element-zid-kromirano-20591087/) | living-picture-light-3 (82); living-picture-light-2 (56) | over-mirror light with a tilting head; cheap, local, high CRI; chrome look; on/off only |
| <a href="https://www.nordlux.com/product/251035/2510351003"><img src="https://nordluxpimdata.blob.core.windows.net/nordlux-product-images/M%20Marlee%202510351003_1.jpg" width="90" alt="Nordlux Marlee 80"></a> | L5 [Nordlux Marlee 80, black](https://www.nordlux.com/product/251035/2510351003) (also 50 cm, 800 lm) | 80 | 1,000 | 3000 | 90 | no | 59.95 | [Nordlux](https://www.nordlux.com/product/251035/2510351003) | living-picture-light-3; 50 cm for living-picture-light-1, hall-picture-light-1 | black bar on a 14 cm arm; ask Art Rasvjeta to order it (they stock Nordlux) |
| <a href="https://www.ikea.com/hr/hr/p/silverglans-led-rasvjetna-traka-za-kupaonicu-prigusivo-bijela-10529227/"><img src="https://www.ikea.com/hr/hr/images/products/silverglans-led-rasvjetna-traka-za-kupaonicu-prigusivo-bijela__0869954_pe781547_s5.jpg?f=u" width="90" alt="IKEA SILVERGLANS"></a> | L8 [IKEA SILVERGLANS 40 / 60](https://www.ikea.com/hr/hr/p/silverglans-led-rasvjetna-traka-za-kupaonicu-prigusivo-bijela-10529227/) + smart driver 39.99 | 40 / 60 | 320–360 (60) | 2700 | > 90 | yes, IKEA smart | 14.99 (60) | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/silverglans-led-rasvjetna-traka-za-kupaonicu-prigusivo-bijela-10529227/) | living-picture-light-1, hall-picture-light-1, living-picture-light-2 | IP44 (bathroom); dearer driver |

Monitor bars (L1–L3) hang on the top edge of a canvas frame like on a monitor; they need USB power at the wall. Dropped as DIY (they need home-made brackets or a ledge): One Light 100 cm bar, IKEA SKYDRAG with MOSSLANDA ledges (plan B), One Light Ra97 strip (plan C).

**Not found:**
- "Prigine Rasvjeta": no shop by that name or a similar one (Prigo, Pragma, Prima, Prigorje, Prizma); the nearest lighting shops in Zagreb are Interlamp (Savska 159) and Art Rasvjeta. What is the shop's exact name?
- IKEA HR, Pevex and Emmezeta sell no picture lights. Art Rasvjeta has only a 4000 K Rabalux and bulb-type ones.
- Not checked (blocked or unreachable): mall.hr, lampe.hr, lampandlight.eu, Elipso, Lumenart, Lampa.hr.

Lampenwelt.at prices include a Black Friday discount.

## 9 Sensor and other
| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://www.philips-hue.com/de-at/p/hue-outdoor-sensor/8719514342262"><img src="https://www.assets.signify.com/is/image/Signify/8718699625474%20EU-Carousel-MainProduct-RTP_01" width="90" alt="Philips Hue outdoor sensor"></a> | [Philips Hue outdoor sensor](https://www.philips-hue.com/de-at/p/hue-outdoor-sensor/8719514342262): lux + motion, 2× AA, IP54, Zigbee | 1 | 65.00 | 65 | [Art Rasvjeta](https://art-rasvjeta.hr/outdoor-philips-hue-vanjski-senzor-pokreta/5771/product/) | terrace or balcony; scenes follow the outdoor light |
| <a href="https://www.shelly.com/products/shelly-1pm-mini-gen4"><img src="https://cdn.shopify.com/s/files/1/0871/9967/8813/files/Shelly-1PM-Mini-Gen4-main-image.png?v=1739957664" width="90" alt="Shelly 1PM Mini Gen4"></a> | [Shelly 1PM Mini Gen4](https://www.shelly.com/products/shelly-1pm-mini-gen4): 29×34×16, needs a neutral | 2: Master bedroom wardrobe interior, Technical room closet (tech-cable-end-1) | 21.90 | 44 | [Shelly EU store](https://www.shelly.com/products/shelly-1pm-mini-gen4) | 23.99 at Conrad.hr ("coming soon") |
| <a href="https://www.ikea.com/hr/hr/p/moerkraedd-led-nocno-svjetlo-sa-senzorom-bijela-70349860/"><img src="https://www.ikea.com/hr/hr/images/products/moerkraedd-led-nocno-svjetlo-sa-senzorom-bijela__0546092_pe655892_s5.jpg?f=u" width="90" alt="IKEA MÖRKRÄDD"></a> | [IKEA MÖRKRÄDD LED night light with sensor, white](https://www.ikea.com/hr/hr/p/moerkraedd-led-nocno-svjetlo-sa-senzorom-bijela-70349860/): plug-in, 0.45 W, 5 lm, 2700 K, light sensor (on when dark, off at dawn), no motion sensor | 1 pack of 2: living-socket-1, hall-socket-1 | 4.99 | 5 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/moerkraedd-led-nocno-svjetlo-sa-senzorom-bijela-70349860/) | Zel, 2026-11-30; replaces the Xiaomi battery night lights |
| | | | | **114** | | |

Not priced yet: terrace-wall-light-1 and -2 (type unknown), ceiling fittings for the 7 room ceiling lights of section 4, closet light fittings, 2 wall-mounted black nightstands 45×35 for the Master bedroom (drawer + top shelf, like `images/Zidni nocni ormaric.jpeg`; Zel, 2026-12-01).

## 10 Display, sensors, fans (Zel, 2026-12-01; presence 2026-12-03)
| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| | [Shelly Wall Display X2i](https://www.shelly.com/blogs/documentation/Shelly-Wall-Display-X2i): touch display, fits a standard wall box, 87 mm high × 178 mm wide × 36 mm deep with its power base, 230 V, Wi-Fi + Bluetooth | 1: living-display-1 (new box east of living-switch-1) | 226.90 | 227 | Shelly EU store | |
| | Flush wall box for the display (drywall) | 1 | – | 5 est. | electrician | |
| | [Shelly Presence Gen4, white](https://www.shelly.com/products/shelly-presence-gen4-white): radar presence sensor, 64×41×26 mm, USB-C 5 V 1 A ([manual](https://kb.shelly.cloud/knowledge-base/shelly-presence-gen4)) | 8: living-, hall-, masbed-, masbath-, guesbath-, tech-, kid-, guest-presence-1 | 69.90 | 559 | Shelly EU store | Zel, 2026-12-03; with the phones: presence for shutters, scenes and the bathroom fans. Comes with a USB-A → C cable |
| | [VIMAR Neve Up 09292.C](https://www.vimar.com/en/int/catalog/product/index/code/09292.C): USB-C outlet 5 V 1.5 A, 1 module, white | 8 (one under each sensor) | 16.16 | 129 | local (VIMAR dealer) | Zel, 2026-12-03 |
| | Box set for each USB-C outlet: round Ø60 flush box, VIMAR 2M frame 09603.1, blank 09041, plate 09662.01 | 8 (6 if the bathroom socket boxes have a free module) | 9 est. | 72 est. | local (VIMAR dealer) | the plate only if the builder has none (section 0) |
| | Short USB-C to USB-C cable, white, about 0.3 m | 8 | 5 est. | 40 est. | local | from the USB-C outlet to the sensor |
| | [Shellyparts.de corner adapter for the Shelly Presence](https://shellyparts.de/en/products/eckadapter-fur-shelly-presence-sensor): 45° wedge, printed PLA, white | 1: living-presence-1 (turned to the sofa) | 3.98 | 14 est. | Shellyparts.de (DE) | + about 10 € shipping est.; fallback: Shelly's printed [angle stand](https://www.thingiverse.com/thing:7159207) |
| | [Shelly 1PM Mini Gen4](https://www.shelly.com/products/shelly-1pm-mini-gen4) | 3: 2 bathroom fans, balcony-wall-light-1 | 21.90 | 66 | Shelly EU store | as in section 9 |
| | [Shelly Flood Gen4](https://kb.shelly.cloud/knowledge-base/shelly-flood-gen4): water leak sensor, 4 × AA, Wi-Fi, Zigbee or Matter | 1: Technical room | 34.90 | 35 | Shelly EU store | Zel, 2026-12-02; model 2026-12-03 |
| | | | | **1,147** | | |

## Total (estimate, v40)
| Section | € |
|---|---|
| 1 Hub and network | 260 |
| 2 Switches and modules | 924 |
| 3 Shutters | 389 |
| 4 Bulbs | 140 |
| 5 Wall lights | 243 |
| 6 LED strips | 554 |
| 7 Bathrooms | 339 |
| 8 Picture lights (Paulmann Xana) | 495 |
| 9 Sensor and other | 114 |
| 10 Display, sensors, fans | 1,147 |
| **Total** | **about 4,600** |

Not in this list (Zel, 2026-12-03): the Daikin AC, TV and DIRIGERA integrations, done later.

Totals of earlier drafts and what changed: `journal.md`.

**Buy now** (no open point in the way): sections 1, 4 (after the sample), 5 (after the samples; the Wyatt after the showroom check), 6 and 9. The rest waits for the site checks (2, 3), a check of the mirror (7), or the pictures (8; one Xana, one Shelly Plus RGBW PM and one LPV-20-24 can be bought now as a sample).
