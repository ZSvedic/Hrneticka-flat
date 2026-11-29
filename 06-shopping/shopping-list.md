# Hrnetička shopping list: lights, switches, smart home (draft 2, 2026-11-29)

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
| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://uk.paulmann.com/detail/d6a6a63fe7ea422a9d127cf5a5989cb2"><img src="https://content.paulmann.com/media/4c/05/7a/1601091879/99895fr01.jpg" width="90" alt="Paulmann Galeria Beam Fifty"></a> | [Paulmann Galeria Beam Fifty](https://uk.paulmann.com/detail/d6a6a63fe7ea422a9d127cf5a5989cb2) (99895): 45 cm, 580 lm, 2700 K, **not dimmable**, CRI not published | 2 (5, 18) | 80.11 | 160 | [Amazon.de](https://www.amazon.de/dp/B01DOOPH9M) | free delivery to Croatia |
| <a href="https://uk.paulmann.com/detail/a23577ee2cc14896babcbe39d9454c57"><img src="https://content.paulmann.com/media/9d/b5/c7/1601091882/99896fr01.jpg" width="90" alt="Paulmann Galeria Beam Sixty"></a> | [Paulmann Galeria Beam Sixty](https://uk.paulmann.com/detail/a23577ee2cc14896babcbe39d9454c57) (99896): 58.5 cm, 1,050 lm | 1 (8) | 96.44 | 96 | [Amazon.de](https://www.amazon.de/dp/B01DOOPHOM) | |
| <a href="https://vs-manufaktur.de/kollektionen/angulus-betec-kollektion/"><img src="https://vs-manufaktur.de/wp-content/uploads/2026/03/Angulus-03.jpeg" width="90" alt="Betec Angulus picture light"></a> | [Betec Angulus 100 cm](https://vs-manufaktur.de/kollektionen/angulus-betec-kollektion/), type 20: CRI > 90, 2700 K | 1 (9) | 761.34 | 761 | [Wunschlicht](https://www.wunschlicht.com/de-de/betec-angulus-100cm-typ20.html) | **far above the 300 € estimate in draft 1**; keep looking for a 100 cm light |
| | | | | **1,018** | | |

None found has CRI ≥ 95, the target for the pictures. The Paulmann lights can't be dimmed, so the smart home can only switch them on and off.

## 9 Sensor and other
| Picture | Item | Qty | € each | € | Shop | Note |
|---|---|---|---|---|---|---|
| <a href="https://www.philips-hue.com/de-at/p/hue-outdoor-sensor/8719514342262"><img src="https://www.assets.signify.com/is/image/Signify/8718699625474%20EU-Carousel-MainProduct-RTP_01" width="90" alt="Philips Hue outdoor sensor"></a> | [Philips Hue outdoor sensor](https://www.philips-hue.com/de-at/p/hue-outdoor-sensor/8719514342262): lux + motion, 2× AA, IP54, Zigbee | 1 | 65.00 | 65 | [Art Rasvjeta](https://art-rasvjeta.hr/outdoor-philips-hue-vanjski-senzor-pokreta/5771/product/) | terrace or balcony; scenes follow the outdoor light |
| <a href="https://www.shelly.com/products/shelly-1pm-mini-gen4"><img src="https://cdn.shopify.com/s/files/1/0871/9967/8813/files/Shelly-1PM-Mini-Gen4-main-image.png?v=1739957664" width="90" alt="Shelly 1PM Mini Gen4"></a> | [Shelly 1PM Mini Gen4](https://www.shelly.com/products/shelly-1pm-mini-gen4): 29×34×16, needs a neutral | 2 (bedroom wardrobe, laundry T) | 23.99 | 48 | [Conrad.hr](https://www.conrad.hr/hr/p/shelly-1pm-mini-gen4-bezicni-prekidac-wi-fi-3450579.html) | "coming soon" at Conrad |
| | | | | **113** | | |

Not priced yet: terrace lamps (2, type unknown), ceiling fittings for the 7 room ceiling points, closet light fittings.

## Total (estimate)
| Section | Draft 1 € | Draft 2 € |
|---|---|---|
| 1 Hub and network | 249 | 260 |
| 2 Switches and modules | 408 | 397 |
| 3 Shutters [5] | 458 | 374 |
| 4 Bulbs | 288 | 288 |
| 5 Wall lights | 225 | 225 |
| 6 LED strips | 501 | 507 |
| 7 Bathrooms | 402 | 339 |
| 8 Picture lights (later) | 630 | 1,018 |
| 9 Sensor and other | 96 | 113 |
| **Total** | **about 3,260** | **about 3,520** |

What changed: the 2PM is cheaper at iPoncomp (26.74, was 32.70) and so is the mirror (REA 109, was estimated at 130). The 100 cm picture light is the only one found, at 761 €.

**Buy now** (no open point in the way): sections 1, 4 (after the sample), 5 (after the samples), 6 and 9. The rest waits for the site checks (2, 3), a check of the mirror (7), or the pictures (8).
