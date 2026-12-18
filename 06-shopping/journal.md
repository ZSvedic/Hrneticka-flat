# 06-shopping: journal

Why things are the way they are in this folder. The full journal up to 2026-12-04 (every step, every version): [old journal](https://github.com/ZSvedic/Hrneticka-flat/blob/44eab2904cb3888c03ccbbf9d32c9d03516c112d/06-shopping/journal.md).

## Decisions in force, and why
- **Quantities** (Zel, 2026-12-04): counted by `scripts/shopping.py`, not typed (except the last table of [`products.md`](products.md)). Why: typed in four files, the numbers drifted apart.
- **Shutter modules** (Zel, 2026-12-04): one Shelly 2PM per shutter: 10, as counted from the switch boxes (the list shows 12: two more switch the bathroom lamps). Count the shutters in the flat ([open decision 15](../OPEN-DECISIONS.md#d15)).
- **Picture lights** (Zel, 2026-12-01): Paulmann Xana, 24 V, dimmed by a Shelly. Why: the picture lights that ship to Croatia cannot be dimmed; dimmable ones with good colour (CRI 90+) are UK-only or expensive.
- **Reading lights** guest-wall-light-1, kid-wall-light-1 (Zel, 2026-12-04): IKEA NYMÅNE up/down. Why: no shielded up/down light was found in Croatian shops; the Nordlux Explore Long shines down only.
- **LED strips** (Claude's proposal, 2026-12-02): Shelly Plus RGBW PM (30.90 €), not Gledopto Zigbee (12.99 €). Why: Zel wants Matter and Wi-Fi first.
- **Profiles for the LED strips** (Zel, 2026-12-06): the small angled One Light 7908A/AL wherever a strip is hidden (TV shelf, Corridor niche, Hall niche, wardrobe tops); the flat 7902/AL only under the kitchen cabinets. Why: a flat profile under a shelf edge is a bump that shines into the eyes. The angled one sits at the edge with its closed side to the room. Colour: plain aluminium (Zel, 2026-12-06); One Light makes the angled one in no other colour, the flat ones also in white and black.
- **Plates** (Zel, 2026-12-03): only the two double-socket plates are bought. Why: the builder fits the others after the second painting.
- **Switch fronts: VIMAR Neve Up push-buttons** (Zel, 2026-12-07), from a VIMAR dealer. Why: [05-works journal](../05-works/journal.md). One Shelly Wall Switch 2 and one Wall Switch 4 are bought only to try them. Neve Up stays (Zel, 2026-12-08). Colour: carbon matt, `.CM` (Zel, 2026-12-09), until the walls decide ([open decision 39](../OPEN-DECISIONS.md#d39)). Shop: Ellabo (Zel, 2026-12-09); Art Rasvjeta's web shop has only white.

## Looked at and not chosen
- **One Light 7909TR/AL** (on the list until 2026-12-06, 26.20 €): a profile that is plastered into a wall or ceiling, 48 mm wide with its holed strip. Our strips sit on furniture. Claude's mistake; nothing was ordered.
- **Paulmann Galeria Beam Fifty/Sixty** (Bauhaus HR; [Amazon.de](https://www.amazon.de/dp/B01DOOPEZE) 82.99 €): 2–4× too bright; the data sheet says "Dimmable: No".
- **Astro Renoir 520/680**: dims, right brightness, but about 3,290 € for 5 lights (Nedgis, MOHD). **Betec Angulus 100 cm** (Wunschlicht): 761 €.
- **[Freelight Matisse 45](https://www.lumories.hr/p/led-zidna-svjetiljka-matisse-sirina-45-cm-crna-3563259.html)** (156.51 €): CRI not given, own dimmer on the lamp, 34 and 45 cm only.
- **Home-made** (Zel, 2026-11-30): IKEA SKYDRAG on MOSSLANDA ledges (IKEA sells no bracket for it), One Light bar or strip. IKEA BRYNET is not sold in Croatia.
- **VIMAR Linea** (Zel's brother, 2026-12-08): about 250–300 € more for the 19 boxes with buttons. At Art Rasvjeta: 30061.B (one key with arrows) 23.00 €, 30062.B (two keys with arrows) 17.70 €, 30008.B 9.10 €, blank cover 1.60 €, frame and white plate about 6 € a box; the 30066.B is not in its web shop. Why not: [05-works journal](../05-works/journal.md).
- **Home Assistant Green elsewhere** (2026-12-08): sold out at reichelt, the Shelly store, BerryBase, Kubii, HAshop.nl, smartdomo, Alza.at; mediarath and Dinamotech: January; the eWeLink store showed it in stock at 217.50 €.
- **Humidity sensors for the fans** (Zel, 2026-12-02): the presence sensors do it.

More picture lights, seen 2026-11-29:

| Option | € each | Why not |
|---|---|---|
| [Paulmann Mingo](https://www.lampenwelt.at/p/paulmann-mingo-led-bilderleuchte-61-5-cm-alu-geb-7602863.html), Lucande [Thibaud](https://www.lampenwelt.at/p/lucande-led-bilderleuchte-thibaud-84-cm-nickel-aluminium-9626110.html), [Dimitrij](https://www.lampenwelt.at/p/lucande-led-bilderleuchte-dimitrij-nickel-metall-54cm-9626111.html), [Lindby Mailine](https://www.lampenwelt.at/p/lindby-led-bilderleuchte-mailine-69-cm-nickel-schalter-9624434.html), [Searchlight Piktura](https://www.lampenwelt.at/p/piktura-led-bilderleuchte-mit-schalter-silber-8570216.html) | 65–155 | no dimming; Lampenwelt.at: Austria only |
| [Pooky Larger Blake](https://www.pooky.com/products/dimmable-larger-blake-picture-light-in-antique-brass-finish) | about 125 | dims, but UK: import tax and duty |
| Monitor bars: [Xiaomi](https://www.links.hr/hr/svjetiljka-xiaomi-mi-computer-monitor-light-bar-740505006), [Yeelight Pro Libra 2](https://www.anodas.lt/en/yeelight-screen-light-bar-pro-libra-2-monitor-lamp), [BenQ ScreenBar Halo 2](https://www.benq.eu/en-eu/lighting/monitor-light/screenbar-halo-2.html) | 59–202 | desk beam; USB power at the wall |
| [IKEA FLASKPOST](https://www.ikea.com/hr/hr/p/flaskpost-led-rasvjeta-za-element-zid-kromirano-20591087/) | 34.99 | over-mirror light, chrome, on/off only |
| [Nordlux Marlee](https://www.nordlux.com/product/251035/2510351003) | 59.95 | no dimming |
| [IKEA SILVERGLANS](https://www.ikea.com/hr/hr/p/silverglans-led-rasvjetna-traka-za-kupaonicu-prigusivo-bijela-10529227/) + smart driver | 14.99 + 39.99 | bathroom strip; costly driver |

## Facts checked once
- **Shops that block automated checks** (they open in a browser): shelly.com, sonoff.tech, Conrad.hr, Domadoo, mall.hr, Bauhaus HR, Pooky, Nedgis.
- **Price dates:** most 2026-11-29; IKEA 2026-11-30; Wyatt, Xana 2026-12-01; Shelly EU store 2026-12-03. Lampenwelt.at prices included a Black Friday discount.
- **Cheaper elsewhere:** Shelly 2PM 26.74 € at iPoncomp (2026-11-29, version not noted); Shelly Plus RGBW PM 28.29 € at Alternate.de (2026-12-01).
- **No picture lights** at IKEA Croatia, Pevex, Emmezeta; Art Rasvjeta: only a 4000 K one. "Prigine Rasvjeta": not found ([open decision 18](../OPEN-DECISIONS.md#d18)).
- **Lux check, picture lights** (2026-11-30): lux = share × lumens ÷ painting area; share = 40–60 %. Target 150–250 lx: 3–4× the Living room's ambient light (65 lx), near the museum limit for oils (200 lx). Xana (420 lm a bar) at full power: living-picture-light-1 255–380 lx; hall-picture-light-1 135–200; living-picture-light-2 320–480; living-picture-light-3 265–400. The Shelly dims them down.
- **Xana sample**, beyond [open decision 16](../OPEN-DECISIONS.md#d16): can the cable come out of the wall behind the bracket? The spec table says the head is "fixed", the text "adjustable".
- **Philips Wyatt** (Zel, 2026-12-01): buy in person: Philips publishes no tilt or turn angles. Check: each head tilts flat along the wall; one points up, one down; the hinges hold. Fallback: [Nowodvorski Eye Spot 7022006](https://www.lumories.hr/p/zidni-reflektor-eye-spot-dvije-zarulje-crni-7022006.html) (51.90 €; tilt 85°, turn 315°).
- **If NYMÅNE is not black enough:** [Nordlux Canto Maxi 2](https://art-rasvjeta.hr/canto-maxi-2-zidna-svjetiljka-crna/30732/product/) (77 €).
- **SOLHETTA GU10:** beam angle not published; the renders assume 36°.
- **A switch box where no neutral (blue wire) can be pulled:** only the Shelly 1L, 2L and dimmers work, and only with a plain lamp. Fallbacks: [Sonoff ZBMINI-L2](https://www.protis.hr/products/details/sonoff-zigbee-smart-switch-zbminil2/226159) (21.10 €; Zigbee, plain lamps only); [IKEA BILRESA remote](https://www.ikea.com/hr/hr/p/bilresa-daljinski-upravljac-bijela-pametno-dvije-tipke-70617872/) (4.99 €, 2 × AAA; RODRET is discontinued).
- **LED strips:** corridor 2.9 m, hall 1.4, masbed 1.6, kid 1.5, TV shelf 2.5 = 9.9 m in all; kitchen 3.0 m. Check the lengths against the rolls in [`products.md`](products.md) before buying: little is spare.
- **PILSKOTT** (picked by Inge, 2026-11-19): pendant 97 cm, 1,100 lm (IKEA 304.778.78); floor lamp 112 cm, 700 lm (IKEA 904.781.20).
- **Not found on sale** (web search, 2026-11-29): a picture light 100 cm wide; a wide shielded up/down bedside light; a remote with one AA battery.
- **IKEA KAJPLATS GU10** was the only smart GU10 bulb found with CRI 90 (575 lm, 7.99 €; 2026-11-29). Not bought: the GU10 lamps got plain SOLHETTA bulbs behind a dimmer (Zel, 2026-11-30).

## Log
New entries go here, newest at the bottom: date, what, why, what's next.

### 2026-12-04: the repo was simplified
- Every product is once in [`products.md`](products.md): link, shop, price.
- `scripts/shopping.py` writes [`shopping-list.gen.md`](shopping-list.gen.md) from the rows of [`lights.md`](../05-works/lights.md) and [`boxes.md`](../05-works/boxes.md).
- The hand-written shopping list and the lamp table are gone. At the switch-over every quantity equalled the old list (31 GU10 bulbs).

### 2026-12-04: check after the simplification
- A reviewer counted all rows by hand: every quantity and the total match the tables.
- "Used in" links now open the parts table of the room page.
- LED strip 7844/EW: 9.9 m needed, 10 m bought ([open decision 27](../OPEN-DECISIONS.md#d27)).

### 2026-12-06: the profiles for the LED strips
- Zel could not see how the 7909TR/AL mounts: it is a build-in profile. Replaced by 7 angled and 2 flat profiles; about 92 € less.
- Checked on the maker's pages: both come with end caps and 6 clips and take strips up to 10 W/m (ours: 8 and 10 W/m).
- **Next:** when the profiles arrive, try how the clips hold the angled profile on a flat board; if they do not, small screws through its back.

### 2026-12-06: strip brightness, router
- **Weaker strips at Art Rasvjeta** (2700 K, 5 m rolls): One Light 7839/EW, about 360 lm/m, CRI 90, 42.20 €; VK COB 3 W/m, 300 lm/m, 20.50 €, CRI and width not given; One Light 7820/EW, 384 lm/m, single dots, 20.30 €. The 7844/EW on the list: 680 lm/m, 43.90 €. Why it was picked is not recorded. Not decided: [open decision 31](../OPEN-DECISIONS.md#d31).
- A smaller power supply saves nothing: LPV-20 and LPV-60 cost about the same.
- **Router** added: Ubiquiti UniFi Express (Zel's brother). Not checked: how many Wi-Fi devices it serves ([open decision 33](../OPEN-DECISIONS.md#d33)).

### 2026-12-07: VIMAR push-buttons instead of Shelly fronts
- New rows in [`products.md`](products.md): VIMAR 09062, 09008, 09041. Gone: Shelly Wall Switch 1, both Shelly frames, the bigger flush box for living-switch-1.
- The two test fronts are in the table of extras.
- The list: about 4,549 €. VIMAR dealer: 587 €, of it 140 € for the 10 new shutter push-buttons. Every VIMAR price is an estimate.
- Part numbers read on vimar.com, which shows no prices. A Croatian dealer with prices on its site: aleta.hr (not read for these parts).
- Blank covers: 3 counted at living-switch-1, 10 more estimated.
- **Next:** the dealer's prices; count the blank covers when the boxes are measured.

### 2026-12-07: Zel's site notes
- 2 REA 70×70 fewer: the Master bathroom gets one wide mirror, not chosen yet, not priced. The REA stays for the Guest bathroom.
- +2 Shelly 1PM Mini (one per mirror), +1 for the Technical room fan, −1 for the closet light (now on the 24 V dimmer).
- +2 VIMAR double socket sets (Technical room), +1 corner adapter (Hall sensor), +1 VIMAR 09008 (fan).
- Blank covers: 2 counted from the boxes now known (hall-switch-1, living-switch-2), 7 still estimated.
- The list: about 4,433 €, without the wide mirror.

### 2026-12-07: Living room ceiling lamps on dimmers
- +2 Shelly Dimmer Gen3 and +2 IKEA SOLHETTA E27 1055 lm (4.99 €, IKEA Croatia) for the sofa and kitchen lamps. −1 Shelly i4 at living-switch-1, −3 KAJPLATS (one lamp was a junction box).

### 2026-12-07: the dining pendant
- +1 Shelly Dimmer Gen3 for the dining pendant. The pendant itself is not chosen, so not priced.

### 2026-12-08: the Shelly order is placed
- Zel ordered every row of the Shelly EU store: 61 pieces, as counted in [`shopping-list.gen.md`](shopping-list.gen.md#shelly-eu-store).
- Paid: 2,037.14 € = goods 1,971.15 € + Express Courier 65.99 € (1 to 3 working days). The standard delivery was 8.96 €.
- A 10 % code from the shop's "you left your cart" e-mail took off 207.75 €. The Shelly i4 Gen4 got no discount: the shop excludes it.
- The Wall Display X2i is black, as in Zel's first cart.
- A 4-pack of the 2PM Gen4 (115.90 €) is dearer than 4 single ones with the code.
- **Next:** check the parcel against the list when it arrives.

### 2026-12-08: hub, Zigbee stick, corner holders, router
- **Ordered at Domadoo** (Zel): the Home Assistant Green (179.00 €) and the ZBT-2 stick (45.00 €); 242.90 € with delivery to a parcel locker. Both wait for the shop's stock, expected on 2026-12-18. Why Domadoo: the lowest price, and the hub is not needed before the modules are in the walls.
- **Ordered at Shellyparts.de** (Zel): 2 white corner holders, 17.26 € with shipping.
- **Ordered at Ubiquiti's EU store** (Zel): the UniFi Express 7, EU version, single unit: 197.00 € before VAT (179 € + 18 € memory surcharge), 246.25 € with VAT in the cart. Not the older Express (Wi-Fi 6, 149.24 € at Megabajt) his brother named: it was sold out at the maker, and Zel asked for the 7. Whether it serves all the Shelly devices: [open decision 33](../OPEN-DECISIONS.md#d33).
- **Next:** check each parcel against the list.

### 2026-12-08: energy meter, VIMAR prices
- **Shelly Pro 3EM v2** added (Zel's brother): 157.90 €, in stock. Not ordered: [open decision 38](../OPEN-DECISIONS.md#d38). The 10 % code is used up.
- **Real VIMAR prices** from Art Rasvjeta: 09062 12.00 € (was 14 est.), 09008 2.50 € (was 6 est.), 09041 0.70 € (was 2 est.). Its web shop gives 3–5 working days for each.
- **"Ordered" notes** in [`products.md`](products.md): the date and the number of pieces bought.
- **Next:** a shop and a price for the 14 × 09066.

### 2026-12-08: one Xana as a sample
- **Ordered at Lumories** (Zel): 1 Paulmann Xana, 50.58 € with delivery, 10–15 days. It is the sample of [open decision 16](../OPEN-DECISIONS.md#d16); the other 5 wait for the test and for the paintings ([open decision 3](../OPEN-DECISIONS.md#d3)).
- **Next:** the test also needs a 24 V power supply (Mean Well LPV, not ordered); the Shelly Plus RGBW PM is on its way.

### 2026-12-09: VIMAR carbon matt shortlist
- [`vimar-neve-up-shelly.html`](https://zsvedic.github.io/Hrneticka-flat/06-shopping/vimar-neve-up-shelly.html): Neve Up push-buttons in carbon matt (`.CM`) that suit Shelly inputs (NO, spring back). Filtered from vimar.com's search "push carbon matt" (37 results), plus 09066.CM, which that search misses.
- Not chosen: switches that stay put (09001, 09005, 09013, 09060 …), VIMAR dimmers (09135.1, 09153 …), the pull-cord 09052.
- Zel chose carbon matt: every VIMAR row of [`products.md`](products.md) now links the `.CM` part; prices are the white ones, as estimates.
- **Next:** the 09066.CM at Ellabo ([open decision 36](../OPEN-DECISIONS.md#d36)).

### 2026-12-09: VIMAR carbon matt prices at Ellabo
- Read on Ellabo's pages: 09062.CM 14.15 € (15 days), 09008.CM 3.44 €, 09041.CM 0.90 €, 09203.CM 3.70 € (these three in stock), 09292.C.25.CM 38.95 € (15 days). Ellabo's bot check blocks the Claude app's browser; the site opens in Zel's Chrome.
- USB outlet: 09292.C.25.CM (USB-C, 25 W). The 09292.CM is USB-A, so it does not fit the USB-C cable to the sensor.
- 09066.CM is not in Ellabo's web shop.

### 2026-12-12: a link to the lamp rule
- The README links the rule for which lamp goes on which dimmer ([smart-home.md](../05-works/smart-home.md#lamp-rule)), so it is checked before a lamp is bought.

### 2026-12-16: sensor cable, display box
- The sensor's USB-C cable is now 10 cm with an angled plug: the sensor is stuck on the blank half of its box ([HRN040](../issues/HRN040-presence-sensor-above-its-box-or.md)).
- The display's flush box: round Ø60, at least 40 mm deep (from the manual, [HRN026](../issues/done/HRN026-box-type-and-depth-for-the-wall.md)).

### 2026-12-16: colours, plates, shops
- VIMAR: carbon matt where people touch, white for the sensor boxes (Zel, [HRN039](../issues/done/HRN039-colour-of-the-vimar-buttons-and.md)). Zel buys the carbon matt plates: rows per size, counted for the switch boxes; the seen sockets follow [HRN045](../issues/HRN045-seen-or-hidden-the-colour-of-each.md).
- Shop research: [HRN044](../issues/HRN044-vimar-carbon-matt-and-24-v-supplies.md). Facts read on shop pages 2026-12-16: Art Rasvjeta lists most `.CM` parts (it was "only white" on 2026-12-09); nobody lists 09066.CM; LCR has both Mean Well supplies. The VIMAR page marks the parts the flat uses.
- Not checked: whether the electrician wants the Schuko 09208.CM or the 09209.CM.

### 2026-12-17: network, Wi-Fi for now
- A 5-port network switch (about 20 €) replaces the CAT6 cable and network socket for the hub. Why: Zel, 2026-12-17 ([03-design](../03-design/README.md)).

### 2026-12-18: the electrician's boxes
- His round box (Ø60, 60 mm deep) and his PA155 box (154×130×70 mm, with cover) fit the display box and the 24 V boxes. Noted in [products.md](products.md); the price estimates stay.
