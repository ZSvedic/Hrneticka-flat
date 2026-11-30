# Hrnetička shopping list: lights, switches, smart home (draft 3, 2026-11-29)

**How to read the tables:**
- **Item** links to the maker's product page, and so does the picture.
- **Shop** links to the product at a shop in Zagreb or Croatia, or one that ships to Croatia.
- Prices are from the shop pages on 2026-11-29. "est." = not seen on the shop's own page.
- **[n]** = waits for smart-home open point n (`05-works/smart-home.md`).
- Quantities come from `05-works/smart-home.md` (section 6) and `05-works/light-points.md`, model v25.

**Shops:**
- **In Zagreb or Croatia:** IKEA Zagreb, Art Rasvjeta, iPoncomp, Protis, Conrad.hr, mall.hr.
- **EU shops that deliver to Croatia:**
  - reichelt (Croatian store front);
  - shelly.com (EU store);
  - Domadoo (FR; €20.90 shipping to HR);
  - Amazon.de;
  - Wunschlicht (DE).
- Conrad.hr, mall.hr, Domadoo, shelly.com and sonoff.tech block automated checks, so I confirmed those pages through the research agents, not myself. They open normally in a browser.

## 0 Before buying in bulk
1. **One sample each first:**
   - KAJPLATS GU10 bulb: IKEA doesn't publish the beam angle; check the light at 2700 K.
   - NYMÅNE up/down light: is anthracite black enough? Where does the cable enter?
   - Explore Long.
2. **Site checks**, about 15 minutes with the power off:
   - box depth (point 1);
   - neutral in the switch box (point 4);
   - number of shutter motors (point 5);
   - the brand on the switch carriers. The hall switch (IMG_1958) has **no cover plate yet**, so the push buttons and plates are still to buy.
3. **Radios** (open point 6): IKEA's current smart range is **Matter over Thread**, not Zigbee: KAJPLATS, BILRESA, DUBBELKISEL. Your DIRIGERA serves these (to confirm on it) and shares them with Home Assistant. Proposal: **DIRIGERA for the IKEA parts, one ZBT-2 as a Zigbee radio** for the rest (Hue sensor, Gledopto controllers).

## 1 Hub and network
| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://www.home-assistant.io/green/"><img src="https://www.home-assistant.io/images/blog/2023-09-ha10/green-intro.png" width="90" alt="Home Assistant Green"></a> | [Home Assistant Green](https://www.home-assistant.io/green/) | 1 | 188.03 | 188 | [reichelt HR](https://www.reichelt.com/hr/en/shop/product/home_assistant_green-441682) | out of stock on 2026-11-29; no radio built in |
| <a href="https://www.home-assistant.io/connect/zbt-2/"><img src="https://www.home-assistant.io/images/connect/zbt-2/og.jpg" width="90" alt="Home Assistant Connect ZBT-2"></a> | [Home Assistant Connect ZBT-2](https://www.home-assistant.io/connect/zbt-2/) + 1 m USB extension cable | 1 | 47.27 | 47 | [reichelt HR](https://www.reichelt.com/hr/en/shop/product/home_assistant_connect_zbt-2-441685) | out of stock; Zigbee [6] |
| | CAT6 cable, RJ45 socket, box | 1 set | – | 25 est. | local | hub place [7] |
| | | | | **260** | | |

## 2 Switches and modules
| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://www.shelly.com/products/shelly-i4-gen4"><img src="https://cdn.shopify.com/s/files/1/0871/9967/8813/files/Shelly-i4-Gen4_main-image_e2ac5f5f-e1ff-4866-ba2b-a429292dece2.png?v=1791267466" width="90" alt="Shelly i4 Gen4"></a> | [Shelly i4 Gen4](https://www.shelly.com/products/shelly-i4-gen4): 4 inputs, 37×42×15, **needs a neutral** | 7 (DA, MS, HB, DB, DC, DD, S10) | 16.90 | 118 | [Shelly EU store](https://www.shelly.com/products/shelly-i4-gen4) | [1] [4] |
| <a href="https://www.shelly.com/products/shelly-2pm-gen4"><img src="https://cdn.shopify.com/s/files/1/0871/9967/8813/files/Shelly-2PM-Gen4-main-image.png?v=1747723952" width="90" alt="Shelly 2PM Gen4"></a> | [Shelly 2PM Gen4](https://www.shelly.com/products/shelly-2pm-gen4): 2 channels, 37×42×16, needs a neutral | 2 (KU1, KU2) | 26.74 | 53 | [iPoncomp.hr](https://iponcomp.hr/shop/proizvod/shelly-2pm-gen4-wifi-bt-relej-s-mjerenjem-potrosnje-za-dva-strujna-kruga/2450506) | bathroom ceiling + mirror; shipping €15 per order |
| | Blue 1.5 mm² wire, for the neutral in the switch boxes | 30 m | – | 15 est. | local | [4] |
| | Momentary push-button inserts + cover plates in the chosen range | 9 positions (2 buttons each; MS and DA 3) | – | 150 est. | local | range to choose (plates not fitted yet) |
| | Push button in its own box at the beds | 4 (TB1, TB2, TC, TD) | – | 60 est. | local | [8] |
| | | | | **397** | | |

**If there is no neutral and none can be pulled:** the i4 can't be used. The only Gen4 modules without a neutral are the 1L, 2L and Dimmer Gen4; they work only with a plain lamp behind them, not a smart bulb.

| Picture | Fallback | € | Shop | Note |
|---|---|---|---|---|
| <a href="https://sonoff.tech/en-eu/products/sonoff-zbmini-extreme-zigbee-smart-switch-zbminil2"><img src="https://cdn.shopify.com/s/files/1/0742/9963/8001/files/sonoff-zbminil2-extreme-zigbee-smart-switch-no-neutral-required-1.jpg?v=1774343804" width="90" alt="Sonoff ZBMINI-L2"></a> | [Sonoff ZBMINI-L2](https://sonoff.tech/en-eu/products/sonoff-zbmini-extreme-zigbee-smart-switch-zbminil2): Zigbee, no neutral, 40×32×19 | 21.10 | [Protis](https://www.protis.hr/products/details/sonoff-zigbee-smart-switch-zbminil2/226159) | for plain lamps only, like the 1L/2L |
| <a href="https://www.ikea.com/hr/hr/p/bilresa-daljinski-upravljac-bijela-pametno-dvije-tipke-70617872/"><img src="https://www.ikea.com/hr/hr/images/products/bilresa-daljinski-upravljac-bijela-pametno-dvije-tipke__1402959_pe969197_s5.jpg" width="90" alt="IKEA BILRESA remote"></a> | [IKEA BILRESA remote, 2 buttons](https://www.ikea.com/hr/hr/p/bilresa-daljinski-upravljac-bijela-pametno-dvije-tipke-70617872/): 2× AAA, Thread | 4.99 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/bilresa-daljinski-upravljac-bijela-pametno-dvije-tipke-70617872/) | battery option 3. RODRET (1× AAA) is discontinued; [BILRESA scroll wheel](https://www.ikea.com/hr/hr/p/bilresa-daljinski-upravljac-bijela-pametno-pokretni-kotacic-90617456/) 7.99 replaces it. No single-AA remote exists |

## 3 Shutters [5]
| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://www.shelly.com/products/shelly-2pm-gen4"><img src="https://cdn.shopify.com/s/files/1/0871/9967/8813/files/Shelly-2PM-Gen4-main-image.png?v=1747723952" width="90" alt="Shelly 2PM Gen4"></a> | [Shelly 2PM Gen4](https://www.shelly.com/products/shelly-2pm-gen4) in cover mode, one per motor | 14 (plan; count on site) | 26.74 | 374 | [iPoncomp.hr](https://iponcomp.hr/shop/proizvod/shelly-2pm-gen4-wifi-bt-relej-s-mjerenjem-potrosnje-za-dva-strujna-kruga/2450506) | no Gen4 "Shutter" model exists; the 2PM does it |

## 4 Bulbs
| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://www.ikea.com/hr/hr/p/kajplats-led-zarulja-gu10-575-lumena-pametno-bijeli-spektar-50611442/"><img src="https://www.ikea.com/hr/hr/images/products/kajplats-led-zarulja-gu10-575-lumena-pametno-bijeli-spektar__1452573_pe991092_s5.jpg" width="90" alt="IKEA KAJPLATS GU10"></a> | [IKEA KAJPLATS GU10, 575 lm, white spectrum](https://www.ikea.com/hr/hr/p/kajplats-led-zarulja-gu10-575-lumena-pametno-bijeli-spektar-50611442/): **CRI 90**, Matter over Thread | 27: 14 wall lights (5 up/down × 2 + 4 reading × 1) + 13 ceiling spots (hall 5, corridor 2, laundry 6) | 7.99 | 216 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/kajplats-led-zarulja-gu10-575-lumena-pametno-bijeli-spektar-50611442/) | [8] A. The only smart GU10 found with CRI ≥ 90. Brighter than LEDARE (345 lm): about 60 % gives the rendered light. Beam not published, so buy a sample first |
| <a href="https://www.ikea.com/hr/hr/p/kajplats-led-zarulja-e27-1055-lm-pametno-bijeli-spektar-kugla-opalno-bijela-20608592/"><img src="https://www.ikea.com/hr/hr/images/products/kajplats-led-zarulja-e27-1055-lm-pametno-bijeli-spektar-kugla-opalno-bijela__1452572_pe991091_s5.jpg" width="90" alt="IKEA KAJPLATS E27"></a> | [IKEA KAJPLATS E27, 1,055 lm, opal](https://www.ikea.com/hr/hr/p/kajplats-led-zarulja-e27-1055-lm-pametno-bijeli-spektar-kugla-opalno-bijela-20608592/) | 8: room ceilings (living 3, bedroom 1, Sara 2, guest room 1) + L3 table lamp | 8.99 | 72 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/kajplats-led-zarulja-e27-1055-lm-pametno-bijeli-spektar-kugla-opalno-bijela-20608592/) | the ceiling fittings themselves are not chosen yet |
| | | | | **288** | | |

## 5 Wall lights
| Picture | Item | Qty | € each | € | Shop | For |
|---|---|---|---|---|---|---|
| <a href="https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-gore-dolje-umrezena-antracit-20415211/"><img src="https://www.ikea.com/hr/hr/images/products/nymane-zidna-lampa-gore-dolje-umrezena-antracit__0611154_pe685363_s5.jpg" width="90" alt="IKEA NYMÅNE up/down, anthracite"></a> | [IKEA NYMÅNE up/down, hardwired, anthracite](https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-gore-dolje-umrezena-antracit-20415211/): 2× GU10, 15×Ø7 | 3 | 12.99 | 39 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-gore-dolje-umrezena-antracit-20415211/) | 1, 10, 13 |
| <a href="https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-gore-dolje-umrezena-bijela-60397861/"><img src="https://www.ikea.com/hr/hr/images/products/nymane-zidna-lampa-gore-dolje-umrezena-bijela__0556059_pe660485_s5.jpg" width="90" alt="IKEA NYMÅNE up/down, white"></a> | [IKEA NYMÅNE up/down, hardwired, white](https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-gore-dolje-umrezena-bijela-60397861/) | 2 | 12.99 | 26 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-gore-dolje-umrezena-bijela-60397861/) | 16, 17 (Sara) |
| <a href="https://www.nordlux.com/en-GB/product/261248/2612481003"><img src="https://nordluxpimdata.blob.core.windows.net/nordlux-product-images/Explore%202612481003_1.jpg" width="90" alt="Nordlux Explore Long, black"></a> | [Nordlux Explore Long, black](https://www.nordlux.com/en-GB/product/261248/2612481003): 1× GU10, swing arm, aimable head | 3 | 40.00 | 120 | [Art Rasvjeta](https://art-rasvjeta.hr/explore-long-zidna-lampa-crna-gu10ip205w220-240v/38399/product/) | 2, 3, 12 |
| <a href="https://www.nordlux.com/en-GB/product/261248/2612481001"><img src="https://nordluxpimdata.blob.core.windows.net/nordlux-product-images/Explore%202612481001_1.jpg" width="90" alt="Nordlux Explore Long, white"></a> | [Nordlux Explore Long, white](https://www.nordlux.com/en-GB/product/261248/2612481001) | 1 | 40.00 | 40 | [Art Rasvjeta](https://art-rasvjeta.hr/explore-long-zidna-lampa-bijela-gu10ip205w220-240v/38400/product/) | 15 (Sara) |
| | | | | **225** | | |

**Alternatives:**

| Picture | Item | € each | Shop | Instead of |
|---|---|---|---|---|
| <a href="https://www.nordlux.com/en-GB/product/4972/49721203"><img src="https://nordluxpimdata.blob.core.windows.net/nordlux-product-images/Canto%2049721203_1.jpg" width="90" alt="Nordlux Canto Maxi 2"></a> | [Nordlux Canto Maxi 2, black](https://www.nordlux.com/en-GB/product/4972/49721203): true black, IP44, aluminium | 77.00 | [Art Rasvjeta](https://art-rasvjeta.hr/canto-maxi-2-zidna-svjetiljka-crna/30732/product/) | NYMÅNE up/down (all 5: 385 € in total) |
| <a href="https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-za-citanje-umrezena-antracit-10415216/"><img src="https://www.ikea.com/hr/hr/images/products/nymane-zidna-lampa-za-citanje-umrezena-antracit__0652464_pe707536_s5.jpg" width="90" alt="IKEA NYMÅNE reading lamp"></a> | [IKEA NYMÅNE reading lamp, hardwired, anthracite](https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-za-citanje-umrezena-antracit-10415216/) | 19.99 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-za-citanje-umrezena-antracit-10415216/) | Explore Long |

**Difference from the model:** Explore Long shines down only, but the renders assume a wide shielded **up/down** light at 2, 3, 12 and 15. No such fixture was found in Croatian shops. Choose:
- A: down only (Explore Long, as listed);
- B: NYMÅNE up/down at those four as well; the shielding is lost.

## 6 LED strips, profiles, pucks (24 V, 2700 K)
Lengths:
- 11 niche: 5 × 0.58 = 2.9 m
- 19 hall: 1.4 m
- 20 bedroom wardrobe: 1.6 m
- 21 Sara wardrobe: 1.5 m
- 7a TV shelf: 2.5 m
- K kitchen: 0.56 + 0.78 + 1.68 = 3.0 m

| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://www.1-light.eu/en/product/7844ew"><img src="https://www.1-light.eu/Assets/materials/images/NEW2022EDITION3/7844.jpg" width="90" alt="One Light COB strip 680 lm/m"></a> | [One Light COB strip 7844/EW](https://www.1-light.eu/en/product/7844ew): 8 W/m, 680 lm/m, CRI 90, 5 m | 2 rolls (9.9 m: 11, 19, 20, 21, 7a) | 43.90 | 88 | [Art Rasvjeta](https://art-rasvjeta.hr/led-traka-24vdc-8wm-cob-led-680lmm-2700k-ip20-8mm-5m-cri90/4907/product/) | dimmed to 150–300 lm/m |
| <a href="https://www.1-light.eu/en/product/7843eew"><img src="https://www.1-light.eu/Assets/materials/images/NEW%202025%20EDITION%202/7843E.jpg" width="90" alt="One Light COB strip 790 lm/m"></a> | [One Light COB strip 7843E/EW](https://www.1-light.eu/en/product/7843eew): 10 W/m, 790 lm/m, CRI 90, 5 m | 1 roll (K, 3.0 m) | 30.40 | 30 | [Art Rasvjeta](https://art-rasvjeta.hr/led-traka-cob-24vdc-10wm-400ledm-790lmm-2700k-ip20-5mm-cri90/30022/product/) | 790 instead of the planned 900 lm/m: about 12 % less light on the worktop |
| <a href="https://www.1-light.eu/en/product/7909tral"><img src="https://www.1-light.eu/Assets/materials/images/NEW2022EDITION3/7909TR.jpg" width="90" alt="One Light aluminium profile"></a> | [One Light aluminium profile 7909TR/AL](https://www.1-light.eu/en/product/7909tral), 2 m, opal cover | 7 (12.9 m) | 26.20 | 183 | [Art Rasvjeta](https://art-rasvjeta.hr/alu-profil-2m-pc-opal-diffuser/5113/product/) | |
| <a href="https://www.gledopto.com/GL-C-009P.html"><img src="https://10558736.s21i.faiusr.com/2/ABUIABACGAAgq4WwyAYor-G29QEw6Ac46Ac.jpg" width="90" alt="Gledopto GL-C-009P"></a> | [Gledopto GL-C-009P](https://www.gledopto.com/GL-C-009P.html): Zigbee dimmer, 12–54 V | 6 (11, 19, 20, 21, 7a, K) | 12.99 | 78 | [Domadoo](https://www.domadoo.fr/en/smart-home-products/9700-gledopto-gl-c-009p-zigbee-pro-ultra-thin-single-colour-led-controller.html) | back in stock 11 Dec 2026; shipping €20.90 to HR |
| <a href="https://www.meanwell.com/webapp/product/search.aspx?prod=LPV-60"><img src="https://cdn-reichelt.de/resize/600%2F-/web/xxl_ws/A500%2FLPV-60.png?type=ProductXxl&resize=600%252F-&" width="90" alt="Mean Well LPV-60-24"></a> | [Mean Well LPV-60-24](https://www.meanwell.com/webapp/product/search.aspx?prod=LPV-60): 24 V, 60 W, IP67 | 6 | 12.92 | 78 | [reichelt HR](https://www.reichelt.com/hr/en/shop/product/switching_power_supply_for_led_60_w_24_v_0_25_a-100627) | in stock; check the watts per run when ordering |
| <a href="https://www.ikea.com/hr/hr/p/mittled-led-reflektor-prigusivo-bijela-00528662/"><img src="https://www.ikea.com/hr/hr/images/products/mittled-led-reflektor-prigusivo-bijela__0869946_pe781540_s5.jpg" width="90" alt="IKEA MITTLED"></a> | [IKEA MITTLED LED spot](https://www.ikea.com/hr/hr/p/mittled-led-reflektor-prigusivo-bijela-00528662/): 150 lm, 2700 K, CRI > 90 | 2 (pucks 6, 7) | 9.99 | 20 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/mittled-led-reflektor-prigusivo-bijela-00528662/) | |
| <a href="https://www.ikea.com/hr/hr/p/tradfri-transformator-za-bezicn-upravljanj-pametno-siva-60342656/"><img src="https://www.ikea.com/hr/hr/images/products/tradfri-transformator-za-bezicn-upravljanj-pametno-siva__0625253_pe692161_s5.jpg" width="90" alt="IKEA TRÅDFRI driver"></a> | [IKEA TRÅDFRI driver 30 W](https://www.ikea.com/hr/hr/p/tradfri-transformator-za-bezicn-upravljanj-pametno-siva-60342656/) (for the pucks) | 1 | 29.99 | 30 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/tradfri-transformator-za-bezicn-upravljanj-pametno-siva-60342656/) | the newer DUBBELKISEL 30 W (Matter) is 24.99 |
| | | | | **507** | | |

## 7 Bathrooms
| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://lazienka-rea.com.pl/lustro-scienne-led-70x70cm-top"><img src="https://lazienka-rea.com.pl/picture/smart/filters:quality(75):fill(white)/417408b464a85bf0c8de52cf38747066.jpg" width="90" alt="REA LED mirror 70x70 TOP"></a> | [REA LED mirror 70×70 TOP](https://lazienka-rea.com.pl/lustro-scienne-led-70x70cm-top) | 3 (M1, M1b, M2) | 109.00 | 327 | [mall.hr](https://www.mall.hr/ogledala/rea-ogledalo-led-70x70cm-top-100169672243) | **check before buying:** colour temperature, IP44, hardwired, and whether the light frames the edge. A mirror with adjustable colour may go back to a default colour after the relay cuts power. The Ksix 70×70 from draft 1 is no longer sold |
| <a href="https://www.ikea.com/hr/hr/p/barlast-led-stropna-zidna-lampa-bijela-00525908/"><img src="https://www.ikea.com/hr/hr/images/products/barlast-led-stropna-zidna-lampa-bijela__0772861_pe756185_s5.jpg" width="90" alt="IKEA BARLAST"></a> | [IKEA BARLAST ceiling light](https://www.ikea.com/hr/hr/p/barlast-led-stropna-zidna-lampa-bijela-00525908/): IP44, 900 lm, 2700 K | 2 | 5.99 | 12 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/barlast-led-stropna-zidna-lampa-bijela-00525908/) | plain lamp, switched by the 2PM |
| | | | | **339** | | |

## 8 Picture lights (wait until the pictures are chosen)
The four paintings and the light each needs (`05-works/light-points.md`):

| Painting | Wall | Painting size | Light width |
|---|---|---|---|
| 5 | living N, bicycle | 72×91 | about 45 cm |
| 18 | hall T | about 90×140 | about 45 cm |
| 8 | living E | about 150×70 | about 60 cm |
| 9 | living S, Canadair | 210×60 | 80–120 cm, or two shorter lights |

**Wishes:**
- 2700 K;
- CRI ≥ 90 (95 for paintings);
- dimmable by the smart home;
- mains powered;
- arm 15–20 cm.

**No product meets all of them.** Real picture lights from shops that deliver to Croatia aren't dimmable, and the dimmable, high-CRI picture lights are UK-only or expensive. Light bars made for other jobs come closer.

**Choose a plan (A/B/C):**

| Plan | What | 5 | 18 | 8 | 9 | € (4 paintings) | Dimmable | CRI |
|---|---|---|---|---|---|---|---|---|
| **A** local picture lights | Paulmann Galeria at Bauhaus HR, one look everywhere | Beam Fifty | Beam Fifty | Beam Sixty | 2 × Beam Sixty (117 cm) | 5 × 99 + 6.95 = **502** (Amazon.de about 410) | no (on/off by Shelly) | not published |
| **B** smart IKEA bars | IKEA SKYDRAG strips under an IKEA MOSSLANDA ledge (the "arm"), TRÅDFRI driver each | 40 cm | 40 cm | 60 cm | 2 × 60 cm | strips 86 + 4 drivers 120 + ledges 32 = **about 240** | yes, Zigbee | > 90, 2700 K |
| **C** DIY bar | One Light Ra97 strip in a 45° profile on two arms, Gledopto Zigbee dimmer | 45 cm | 45 cm | 60 cm | 100 cm | **about 125–180** | yes, Zigbee | 97, but 3000 K |

**Plan B mount (no IKEA bracket exists).** SKYDRAG is a 1.8 × 1.8 cm bar with flat clips, so it can't tilt by itself. Mount it under a picture ledge fixed just above the painting; the ledge's front lip hides the bar, and the light falls from 12 cm off the wall:

| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://www.ikea.com/hr/hr/p/mosslanda-letva-za-sliku-bijela-40291766/"><img src="https://www.ikea.com/hr/hr/images/products/mosslanda-letva-za-sliku-bijela__0634119_pe696315_s5.jpg" width="90" alt="IKEA MOSSLANDA 55 cm"></a> | [IKEA MOSSLANDA picture ledge, 55 cm](https://www.ikea.com/hr/hr/p/mosslanda-letva-za-sliku-bijela-40291766/), 12 cm deep | 2 | 5.99 | 12 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/mosslanda-letva-za-sliku-bijela-40291766/) | paintings 5, 18 (40 cm bar); also black or oak |
| <a href="https://www.ikea.com/hr/hr/p/mosslanda-letva-za-sliku-bijela-90292103/"><img src="https://www.ikea.com/hr/hr/images/products/mosslanda-letva-za-sliku-bijela__0634121_pe696313_s5.jpg" width="90" alt="IKEA MOSSLANDA 115 cm"></a> | [IKEA MOSSLANDA picture ledge, 115 cm](https://www.ikea.com/hr/hr/p/mosslanda-letva-za-sliku-bijela-90292103/), 12 cm deep | 2 | 9.99 | 20 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/mosslanda-letva-za-sliku-bijela-90292103/) | paintings 8 (60 cm bar) and 9 (2 × 60 cm bars, 2.5 cm past each end) |

Trade-off: it reads as a shelf, not a picture light, and the bar shines straight down (more light at the top of the painting). For a real tilt (30–45°), the alternative is a 3D-printed clip ([SKYDRAG mount on Printables](https://www.printables.com/model/693020-ikea-skydrag-25mm-shelf-mount) shows people print them) on a small arm; no shop in Croatia sells one that fits.

Mixes also work, for example plan A for 5, 18 and 8, plus IKEA FLASKPOST 82 cm (L4, 34.99, CRI > 90, 2700 K, tilting head, not dimmable) for painting 9. Draft 2's Betec Angulus 100 cm (761 €) is dropped.

**All options (20):**

| Picture | Option | Width cm | lm | K | CRI | Dim | € each | Shop | Fits | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| <a href="https://uk.paulmann.com/indoor-lighting/wall-lights/picture-lights/"><img src="https://media.cdn.bauhaus/m/512178/15.webp" width="90" alt="Paulmann Galeria Beam Fifty"></a> | P1 [Paulmann Galeria Beam Fifty](https://uk.paulmann.com/indoor-lighting/wall-lights/picture-lights/) | 45 | 580–850 | 2700 | n/a | no | 99 | [Bauhaus HR](https://www.bauhaus.hr/svjetiljke-za-slike/paulmann-galeria-led-svjetiljka-za-slike-beam-fifty/p/24777368) | 5, 18 | arm 19 cm; 80.11 at [Amazon.de](https://www.amazon.de/dp/B01DOOPH9M) |
| <a href="https://uk.paulmann.com/detail/7c9a77031066462691bba7f80f65e7f1"><img src="https://media.cdn.bauhaus/m/290497/15.webp" width="90" alt="Paulmann Galeria Beam Sixty"></a> | P2 [Paulmann Galeria Beam Sixty](https://uk.paulmann.com/detail/7c9a77031066462691bba7f80f65e7f1) | 58.5 | 1,050 | 2700 | n/a | no | 99 | [Bauhaus HR](https://www.bauhaus.hr/svjetiljke-za-slike/paulmann-galeria-led-svjetiljka-za-slike-beam-sixty/p/24777377) | 8; 2× for 9 | nickel or white; external driver |
| <a href="https://www.amazon.de/dp/B01DOOPEZE"><img src="https://m.media-amazon.com/images/I/71-RiTVXtwL._AC_SL1500_.jpg" width="90" alt="Paulmann Galeria Beam Sixty chrome"></a> | P3 [Paulmann Galeria Beam Sixty, chrome](https://www.amazon.de/dp/B01DOOPEZE) | 58.5 | 1,050 | 2700 | n/a | no | 82.99 | [Amazon.de](https://www.amazon.de/dp/B01DOOPEZE) | 8; 2× for 9 | free delivery to Croatia |
| <a href="https://uk.paulmann.com/p/led-picture-light-mingo-3000k-810lm-230v-11w-black/95565"><img src="https://content.paulmann.com/media/9d/c1/bc/1633072725/95565fr01.jpg" width="90" alt="Paulmann Mingo"></a> | P4 [Paulmann Mingo 61.5](https://uk.paulmann.com/p/led-picture-light-mingo-3000k-810lm-230v-11w-black/95565) | 61.5 | 810 | 3000 | > 80 | no | 154.90 | [Lampenwelt.at](https://www.lampenwelt.at/p/paulmann-mingo-led-bilderleuchte-61-5-cm-alu-geb-7602863.html) | 8 | delivers in Austria only |
| <a href="https://www.lampenwelt.at/p/lucande-led-bilderleuchte-thibaud-84-cm-nickel-aluminium-9626110.html"><img src="https://lw-cdn.com/images/307D188E9DCC/k_ca2ff1f09d81f33646478d9a4f5d76f5;w_535;h_535;q_90/9626110.jpg" width="90" alt="Lucande Thibaud 84"></a> | P5 [Lucande Thibaud 84](https://www.lampenwelt.at/p/lucande-led-bilderleuchte-thibaud-84-cm-nickel-aluminium-9626110.html) | 83.4 | 1,393 | 3000 | 80 | no | 129.90 | [Lampenwelt.at](https://www.lampenwelt.at/p/lucande-led-bilderleuchte-thibaud-84-cm-nickel-aluminium-9626110.html) | 9 | the brightest single bar found for 9; Austria only |
| <a href="https://www.lampenwelt.at/p/lucande-thibaud-led-bilderleuchte-nickel-51-4-cm-9626109.html"><img src="https://lw-cdn.com/images/E6FB62CA58FA/k_b2a167d2611272e8dad5c540a3a5b909;w_535;h_535;q_90/9626109.jpg" width="90" alt="Lucande Thibaud 51"></a> | P6 [Lucande Thibaud 51.4](https://www.lampenwelt.at/p/lucande-thibaud-led-bilderleuchte-nickel-51-4-cm-9626109.html) | 51.4 | 920 | 3000 | 80 | no | 99.90 | [Lampenwelt.at](https://www.lampenwelt.at/p/lucande-thibaud-led-bilderleuchte-nickel-51-4-cm-9626109.html) | 5, 18 | Austria only |
| <a href="https://www.lampenwelt.at/p/lucande-led-bilderleuchte-dimitrij-nickel-metall-54cm-9626111.html"><img src="https://lw-cdn.com/images/5F9D3CAC0146/k_528c09b62250fed976532379b79d118c;w_535;h_535;q_90/9626111.jpg" width="90" alt="Lucande Dimitrij"></a> | P7 [Lucande Dimitrij 54](https://www.lampenwelt.at/p/lucande-led-bilderleuchte-dimitrij-nickel-metall-54cm-9626111.html) | 54.1 | 960 | 3000 | 80 | no | 89.90 | [Lampenwelt.at](https://www.lampenwelt.at/p/lucande-led-bilderleuchte-dimitrij-nickel-metall-54cm-9626111.html) | 5, 18 | curved arm 24 cm; switch on the lamp; Austria only |
| <a href="https://www.lampenwelt.at/p/lindby-led-bilderleuchte-mailine-69-cm-nickel-schalter-9624434.html"><img src="https://lw-cdn.com/images/7BE0D09B0C59/k_1f35493d6d9d5f9d05367f5207511ff9;w_535;h_535;q_90/9624434.jpg" width="90" alt="Lindby Mailine"></a> | P8 [Lindby Mailine 69](https://www.lampenwelt.at/p/lindby-led-bilderleuchte-mailine-69-cm-nickel-schalter-9624434.html) | 69 | 678 | 3000 | 80 | no | 64.90 | [Lampenwelt.at](https://www.lampenwelt.at/p/lindby-led-bilderleuchte-mailine-69-cm-nickel-schalter-9624434.html) | 8 | the cheapest proper picture light; Austria only |
| <a href="https://www.lampenwelt.at/p/piktura-led-bilderleuchte-mit-schalter-silber-8570216.html"><img src="https://lw-cdn.com/images/1A6EE370F725/k_d8927e382d26be7a4e9c658b40e39214;w_535;h_535;q_90/8570216.jpg" width="90" alt="Searchlight Piktura"></a> | P9 [Searchlight Piktura](https://www.lampenwelt.at/p/piktura-led-bilderleuchte-mit-schalter-silber-8570216.html) | 68 | 600 | 3000 | n/a | no | 111.36 | [Lampenwelt.at](https://www.lampenwelt.at/p/piktura-led-bilderleuchte-mit-schalter-silber-8570216.html) | 8 | switch on the lamp; Austria only |
| <a href="https://www.lightingstyles.co.uk/contemporary-led-picture-light-90cri-dimmable-portrait-landscape-tapestry"><img src="https://prismalighting.co.uk/cdn/shop/files/1f9cf8e53903b4095575b039cbc95e865be77d47_fe1291b6-416d-4383-814b-37b72df3c21c.jpg?v=1747925666" width="90" alt="Astro Renoir"></a> | P10 [Astro Renoir 35 / 52 / 68](https://www.lightingstyles.co.uk/contemporary-led-picture-light-90cri-dimmable-portrait-landscape-tapestry) | 35–68 | 367 (68) est. | 2700 | **90+** | **yes**, wall dimmer | about 480 est. (68, brass); nickel £110–170 (end of line) | [Lighting Styles (UK)](https://www.lightingstyles.co.uk/contemporary-led-picture-light-90cri-dimmable-portrait-landscape-tapestry) | all (2 × 68 for 9) | the only picture light that meets the CRI, colour and dimming wishes; dim, arm 24.5 cm, UK shop (delivery to Croatia not confirmed) |
| <a href="https://www.pooky.com/products/dimmable-larger-blake-picture-light-in-antique-brass-finish"><img src="https://cdn.shopify.com/s/files/1/0550/1075/4765/files/PIBLZ101ALUBRA_AI_L_1.jpg?v=1769435102" width="90" alt="Pooky Larger Blake"></a> | P11 [Pooky Dimmable Larger Blake](https://www.pooky.com/products/dimmable-larger-blake-picture-light-in-antique-brass-finish) | 75.5 | 390 | 2700 | 80 | yes | about 125 est. (£108) | [Pooky (UK)](https://www.pooky.com/products/dimmable-larger-blake-picture-light-in-antique-brass-finish) | 8 | the Pooky look you liked; delivers to Europe, but you pay import tax and duty |
| <a href="https://www.mi.com/hu/product/mi-computer-monitor-light-bar/"><img src="https://www.links.hr/images/thumbs/0305899_svjetiljka-xiaomi-mi-computer-monitor-light-bar-740505006_550.jpg" width="90" alt="Xiaomi monitor light bar"></a> | L1 [Xiaomi Mi Computer Monitor Light Bar](https://www.mi.com/hu/product/mi-computer-monitor-light-bar/) | 44.8 | 270 | 2700–6500 | **95** | yes, dial (not smart) | 58.99 | [Links](https://www.links.hr/hr/svjetiljka-xiaomi-mi-computer-monitor-light-bar-740505006) | 5, 18 | asymmetric beam meant for a desk; turn the head to the wall; needs USB power at the wall; weak |
| <a href="https://www.anodas.lt/en/yeelight-screen-light-bar-pro-libra-2-monitor-lamp"><img src="https://www.anodas.lt/image/cache/catalog/data/yeelight-screen-light-bar-pro-libra-2-monitoriaus-lempa-443606-500x500.jpg" width="90" alt="Yeelight Libra 2"></a> | L2 [Yeelight Screen Light Bar Pro Libra 2](https://www.anodas.lt/en/yeelight-screen-light-bar-pro-libra-2-monitor-lamp) | 48.6 | 350 | 2700–6000 | **95+** | yes, **Matter** | 79.90 | [Anodas (LT)](https://www.anodas.lt/en/yeelight-screen-light-bar-pro-libra-2-monitor-lamp) | 5, 18 | smart and high CRI; USB-C power at the wall; delivery to Croatia not confirmed |
| <a href="https://www.benq.eu/en-eu/lighting/monitor-light/screenbar-halo-2.html"><img src="https://www.nabava.net/slike/artikli/512/BenQ-ScreenBar-Halo-2-monitor-light-Grey_106ab49b.jpeg" width="90" alt="BenQ ScreenBar Halo 2"></a> | L3 [BenQ ScreenBar Halo 2](https://www.benq.eu/en-eu/lighting/monitor-light/screenbar-halo-2.html) | 50 | n/a | 2700–6500 | **96** | yes, puck (not smart) | 202 | [Croatian shops (nabava.net)](https://www.nabava.net/svjetiljke-za-monitore/benq-screenbar-halo-2-cijena-1015872311) | 5, 18 | best optics of the monitor bars; expensive, not smart |
| <a href="https://www.ikea.com/hr/hr/p/flaskpost-led-rasvjeta-za-element-zid-kromirano-20591087/"><img src="https://www.ikea.com/hr/hr/images/products/flaskpost-led-rasvjeta-za-element-zid-kromirano__1334601_pe946848_s5.jpg?f=u" width="90" alt="IKEA FLASKPOST"></a> | L4 [IKEA FLASKPOST](https://www.ikea.com/hr/hr/p/flaskpost-led-rasvjeta-za-element-zid-kromirano-20591087/), chrome, hardwired | 82 (56: 24.99) | 1,100 | 2700 | > 90 | no | 34.99 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/flaskpost-led-rasvjeta-za-element-zid-kromirano-20591087/) | 9 (82); 8 (56) | over-mirror light with a tilting head; cheap, local, high CRI; chrome look; on/off only |
| <a href="https://www.nordlux.com/product/251035/2510351003"><img src="https://nordluxpimdata.blob.core.windows.net/nordlux-product-images/M%20Marlee%202510351003_1.jpg" width="90" alt="Nordlux Marlee 80"></a> | L5 [Nordlux Marlee 80, black](https://www.nordlux.com/product/251035/2510351003) (also 50 cm, 800 lm) | 80 | 1,000 | 3000 | 90 | no | 59.95 | [Nordlux](https://www.nordlux.com/product/251035/2510351003) | 9; 50 cm for 5, 18 | black bar on a 14 cm arm; ask Art Rasvjeta to order it (they stock Nordlux) |
| <a href="https://art-rasvjeta.hr/led-svjetiljka-10w3000k750lm9024v-dc-1000x25x9mm/2949/product/"><img src="https://art-rasvjeta.hr/slike/velike/led-svjetiljka-10w3000k750lm9024v-dc-1000x25x9mm-48966-02090801.webp" width="90" alt="One Light linear bar 100 cm"></a> | L6 [One Light linear bar 100 cm, 24 V](https://art-rasvjeta.hr/led-svjetiljka-10w3000k750lm9024v-dc-1000x25x9mm/2949/product/) | 100 | 750 | 3000 | n/a | with a 24 V dimmer | 29.60 | [Art Rasvjeta](https://art-rasvjeta.hr/led-svjetiljka-10w3000k750lm9024v-dc-1000x25x9mm/2949/product/) | 9 | needs angled brackets; marked unavailable |
| <a href="https://www.ikea.com/hr/hr/p/-60529376/"><img src="https://www.ikea.com/hr/hr/images/products/skydrag-led-rasvj-traka-za-rad-plc-orm-senz-prigusivo-bijela__0812910_pe772205_s5.jpg?f=u" width="90" alt="IKEA SKYDRAG"></a> | L7 [IKEA SKYDRAG strip 40 / 60 / 80](https://www.ikea.com/hr/hr/p/-60529376/) + [TRÅDFRI driver](https://www.ikea.com/hr/hr/p/tradfri-transformator-za-bezicn-upravljanj-pametno-siva-60342656/) 29.99 | 40 / 60 / 80 | 190 / 350 / 500 | 2700 | > 90 | yes, **Zigbee** | 12.99 / 19.99 / 24.99 | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/-60529376/) | all (plan B) | flat white strip: needs a 30–45° bracket to aim it at the picture; has a motion sensor |
| <a href="https://www.ikea.com/hr/hr/p/silverglans-led-rasvjetna-traka-za-kupaonicu-prigusivo-bijela-10529227/"><img src="https://www.ikea.com/hr/hr/images/products/silverglans-led-rasvjetna-traka-za-kupaonicu-prigusivo-bijela__0869954_pe781547_s5.jpg?f=u" width="90" alt="IKEA SILVERGLANS"></a> | L8 [IKEA SILVERGLANS 40 / 60](https://www.ikea.com/hr/hr/p/silverglans-led-rasvjetna-traka-za-kupaonicu-prigusivo-bijela-10529227/) + smart driver 39.99 | 40 / 60 | 320–360 (60) | 2700 | > 90 | yes, IKEA smart | 14.99 (60) | [IKEA Zagreb](https://www.ikea.com/hr/hr/p/silverglans-led-rasvjetna-traka-za-kupaonicu-prigusivo-bijela-10529227/) | 5, 18, 8 | like L7, IP44 (bathroom); dearer driver |
| <a href="https://art-rasvjeta.hr/led-traka-24vdc-144wm-60ledm-950lmm-3000k-ip20-10mm-ra97-5m/4336/product/"><img src="https://art-rasvjeta.hr/slike/velike/led-traka-24vdc-144wm-60ledm-950lmm-3000k-ip20-10mm-ra95-51204-02091493.webp" width="90" alt="One Light Ra97 strip"></a> | L9 DIY: [One Light strip Ra97, 950 lm/m, 5 m](https://art-rasvjeta.hr/led-traka-24vdc-144wm-60ledm-950lmm-3000k-ip20-10mm-ra97-5m/4336/product/) (40.50) + [45° profile with opal cover, 2 m](https://art-rasvjeta.hr/alu-profil-za-led-traku-2mopal-difuzor-kutni/4899/product/) (10.20) + [Gledopto GL-C-009P](https://www.gledopto.eu/zigbee-controller-thin-gledopto-gl-c-009p-mini-eng) (18.99) + 24 V driver + arms | any | 950/m | **3000** | **97** | yes, **Zigbee** | about 125–180 for all four | [Art Rasvjeta](https://art-rasvjeta.hr/led-traka-24vdc-144wm-60ledm-950lmm-3000k-ip20-10mm-ra97-5m/4336/product/) | all (plan C) | best colour rendering found; arms home-made; strip and profile marked unavailable, Gledopto out of stock |
| <a href="https://uk.paulmann.com/detail/7c9a77031066462691bba7f80f65e7f1"><img src="https://media.cdn.bauhaus/m/290497/15.webp" width="90" alt="Two Beam Sixty side by side"></a> | L10 two shorter lights side by side | 2 × 51–60 | 2 × 900–1,050 | 2700–3000 | – | – | 2 × 82–99 | P2, P3, P6 | 9 | one way to light the wide painting with a matching pair; the gap in the middle shows less light |

**Not found:**
- "Prigine Rasvjeta": no shop by that name or a similar one (Prigo, Pragma, Prima, Prigorje, Prizma); the nearest lighting shops in Zagreb are Interlamp (Savska 159) and Art Rasvjeta. What is the shop's exact name?
- IKEA HR, Pevex and Emmezeta sell no picture lights. Art Rasvjeta has only a 4000 K Rabalux and bulb-type ones.
- Not checked (blocked or unreachable): mall.hr, lampe.hr, lampandlight.eu, Elipso, Lumenart, Lampa.hr.

Lampenwelt.at prices include a Black Friday discount.

## 9 Sensor and other
| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://www.philips-hue.com/de-at/p/hue-outdoor-sensor/8719514342262"><img src="https://www.assets.signify.com/is/image/Signify/8718699625474%20EU-Carousel-MainProduct-RTP_01" width="90" alt="Philips Hue outdoor sensor"></a> | [Philips Hue outdoor sensor](https://www.philips-hue.com/de-at/p/hue-outdoor-sensor/8719514342262): lux + motion, 2× AA, IP54, Zigbee | 1 | 65.00 | 65 | [Art Rasvjeta](https://art-rasvjeta.hr/outdoor-philips-hue-vanjski-senzor-pokreta/5771/product/) | terrace or balcony; scenes follow the outdoor light |
| <a href="https://www.shelly.com/products/shelly-1pm-mini-gen4"><img src="https://cdn.shopify.com/s/files/1/0871/9967/8813/files/Shelly-1PM-Mini-Gen4-main-image.png?v=1739957664" width="90" alt="Shelly 1PM Mini Gen4"></a> | [Shelly 1PM Mini Gen4](https://www.shelly.com/products/shelly-1pm-mini-gen4): 29×34×16, needs a neutral | 2 (bedroom wardrobe, laundry T) | 23.99 | 48 | [Conrad.hr](https://www.conrad.hr/hr/p/shelly-1pm-mini-gen4-bezicni-prekidac-wi-fi-3450579.html) | "coming soon" at Conrad |
| | | | | **113** | | |

Not priced yet: terrace lamps (2, type unknown), ceiling fittings for the 7 room ceiling points, closet light fittings.

## Total (estimate)
| Section | Draft 1 € | Draft 2 € | Draft 3 € |
|---|---|---|---|
| 1 Hub and network | 249 | 260 | 260 |
| 2 Switches and modules | 408 | 397 | 397 |
| 3 Shutters [5] | 458 | 374 | 374 |
| 4 Bulbs | 288 | 288 | 288 |
| 5 Wall lights | 225 | 225 | 225 |
| 6 LED strips | 501 | 507 | 507 |
| 7 Bathrooms | 402 | 339 | 339 |
| 8 Picture lights (later) | 630 | 1,018 | 502 (plan A); B about 240, C about 125–180 |
| 9 Sensor and other | 96 | 113 | 113 |
| **Total** | **about 3,260** | **about 3,520** | **about 3,005** (plan A) |

Draft 3: picture lights by plan A (5 × Paulmann Galeria at Bauhaus HR) instead of the 761 € Betec bar. Draft 2: the 2PM is cheaper at iPoncomp (26.74, was 32.70) and so is the mirror (REA 109, was estimated at 130).

**Buy now** (no open point in the way): sections 1, 4 (after the sample), 5 (after the samples), 6 and 9. The rest waits for the site checks (2, 3), a check of the mirror (7), or the pictures (8).
