# 06-shopping: journal

Why things are the way they are in this folder. The full journal up to 2026-12-04 (every step, every version): [old journal](https://github.com/ZSvedic/Hrneticka-flat/blob/44eab2904cb3888c03ccbbf9d32c9d03516c112d/06-shopping/journal.md).

## Decisions in force, and why
- **Quantities** (Zel, 2026-12-04): counted by `scripts/shopping.py`, not typed (except the last table of [`products.md`](products.md)). Why: typed in four files, the numbers drifted apart.
- **Shutter modules** (Zel, 2026-12-04): one Shelly 2PM per shutter, counted from the switch boxes; two more switch the bathroom lamps. The shutters: [as-built](../02-as-built/README.md#electrics-as-built).
- **Picture lights** (Zel, 2026-12-01): Paulmann Xana, 24 V, dimmed by a Shelly. Why: the picture lights that ship to Croatia cannot be dimmed; dimmable ones with good colour (CRI 90+) are UK-only or expensive.
- **Reading lights** guest-wall-light-1, kid-wall-light-1 (Zel, 2026-12-04): IKEA NYMÅNE up/down. Why: no shielded up/down light was found in Croatian shops; the Nordlux Explore Long shines down only.
- **LED strips** (Claude's proposal, 2026-12-02): Shelly Plus RGBW PM (30.90 €), not Gledopto Zigbee (12.99 €). Why: Zel wants Matter and Wi-Fi first.
- **Profiles for the LED strips** (Zel, 2026-12-06): the small angled One Light 7908A/AL wherever a strip is hidden (TV shelf, Corridor niche, Hall niche, wardrobe tops); the flat 7902/AL only under the kitchen cabinets. Why: a flat profile under a shelf edge is a bump that shines into the eyes. The angled one sits at the edge with its closed side to the room. Colour: plain aluminium (Zel, 2026-12-06); One Light makes the angled one in no other colour, the flat ones also in white and black.
- **Plates** (Zel, 2026-12-16): Zel buys every carbon matt plate (switches, seen sockets); the builder fits them after the second painting. Why: the builder's plates are white.
- **Switch fronts: VIMAR Neve Up push-buttons** (Zel, 2026-12-07), from a VIMAR dealer. Why: [05-works journal](../05-works/journal.md). One Shelly Wall Switch 2 and one Wall Switch 4 are bought only to try them. Neve Up stays (Zel, 2026-12-08). Colour: carbon matt where people touch, white above eye height (Zel, 2026-12-16, [HRN039](../issues/done/HRN039-colour-of-the-vimar-buttons-and.md)). Shops: [HRN044](../issues/HRN044-vimar-carbon-matt-and-24-v-supplies.md).
- **Network: a 5-port switch beside the router**, no CAT6 cable and no network socket for the hub (Zel, 2026-12-17: Wi-Fi for now, [03-design](../03-design/README.md#technical-room)).
- **Hub: a used Dell mini PC**, backup a new Lenovo V100q Tiny (Zel, 2026-12-29; his brother is asked first, [HRN056](../issues/HRN056-smart-home-hub-order-again-which-one.md)). Why: the Green is hard to get, and a mini PC is strong enough for English voice commands without the cloud. The Lenovo uses a little less power but costs 150 € more.

## Looked at and not chosen
- **One Light 7909TR/AL** (on the list until 2026-12-06, 26.20 €): a profile that is plastered into a wall or ceiling, 48 mm wide with its holed strip. Our strips sit on furniture. Claude's mistake; nothing was ordered.
- **Paulmann Galeria Beam Fifty/Sixty** (Bauhaus HR; [Amazon.de](https://www.amazon.de/dp/B01DOOPEZE) 82.99 €): 2–4× too bright; the data sheet says "Dimmable: No".
- **Astro Renoir 520/680**: dims, right brightness, but about 3,290 € for 5 lights (Nedgis, MOHD). **Betec Angulus 100 cm** (Wunschlicht): 761 €.
- **[Freelight Matisse 45](https://www.lumories.hr/p/led-zidna-svjetiljka-matisse-sirina-45-cm-crna-3563259.html)** (156.51 €): CRI not given, own dimmer on the lamp, 34 and 45 cm only.
- **Home-made** (Zel, 2026-11-30): IKEA SKYDRAG on MOSSLANDA ledges (IKEA sells no bracket for it), One Light bar or strip. IKEA BRYNET is not sold in Croatia.
- **VIMAR Linea** (Zel's brother, 2026-12-08): about 250–300 € more for the 19 boxes with buttons. At Art Rasvjeta: 30061.B (one key with arrows) 23.00 €, 30062.B (two keys with arrows) 17.70 €, 30008.B 9.10 €, blank cover 1.60 €, frame and white plate about 6 € a box; the 30066.B is not in its web shop. Why not: [05-works journal](../05-works/journal.md).
- **Home Assistant Green** (2026-12-29): in stock at [nettop.gr](https://nettop.gr/index.php/en/smart-home/home-assistant/home-assistant-green.html), 195 € + 18 € delivery; not chosen: too weak for voice. Domadoo: no stock, no date. RaspberryPi.dk: in stock, 267.39 €. [Geizhals](https://geizhals.de/nabu-casa-home-assistant-green-nc-green-1175-a3092382.html): from 297 €, only eBay and Amazon Marketplace sellers. JDK Benelux: installers only. Smarterhome.sk: end of January. Sold out at the Shelly store, Botland, The Pi Hut (search results).
- **New mini PC as the hub** (2026-12-29, [HRN056](../issues/HRN056-smart-home-hub-order-again-which-one.md)): N100 without memory and disk from 217 €, complete from about 390 € ([nabava.net](https://www.nabava.net/pc-gotova-racunala/intel-n100?se=2569600)). Used ones with everything inside: 200–340 €.
- **Cheaper Zigbee stick** (2026-12-29): Sonoff Dongle Plus MG24, about 27–38 € (search results); fits the Green and a mini PC.
- **Humidity sensors for the fans** (Zel, 2026-12-02): the presence sensors do it.
- **Only the two double-socket plates bought** (2026-12-03): replaced by Zel buying every carbon matt plate (2026-12-16).
- **Weaker LED strips** (2026-12-06, at Art Rasvjeta, 2700 K, 5 m): One Light 7839/EW about 360 lm/m, CRI 90, 42.20 €; VK COB 3 W/m, 300 lm/m, 20.50 €, CRI and width not given; One Light 7820/EW 384 lm/m, single dots, 20.30 €. Open: [HRN031](../issues/HRN031-the-led-strips-are-brighter-than-the.md).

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
- **No picture lights** at IKEA Croatia, Pevex, Emmezeta; Art Rasvjeta: only a 4000 K one. "Prigine Rasvjeta": not found ([HRN018](../issues/HRN018-the-exact-name-of-the-prigine.md)).
- **Lux check, picture lights** (2026-11-30): lux = share × lumens ÷ painting area; share = 40–60 %. Target 150–250 lx: 3–4× the Living room's ambient light (65 lx), near the museum limit for oils (200 lx). Xana (420 lm a bar) at full power: living-picture-light-1 255–380 lx; hall-picture-light-1 135–200; living-picture-light-2 320–480; living-picture-light-3 265–400. The Shelly dims them down.
- **Xana sample**, beyond [HRN016](../issues/HRN016-buy-and-try-one-sample-of-each.md): can the cable come out of the wall behind the bracket? The spec table says the head is "fixed", the text "adjustable".
- **Philips Wyatt** (Zel, 2026-12-01): buy in person: Philips publishes no tilt or turn angles. Check: each head tilts flat along the wall; one points up, one down; the hinges hold. Fallback: [Nowodvorski Eye Spot 7022006](https://www.lumories.hr/p/zidni-reflektor-eye-spot-dvije-zarulje-crni-7022006.html) (51.90 €; tilt 85°, turn 315°).
- **If NYMÅNE is not black enough:** [Nordlux Canto Maxi 2](https://art-rasvjeta.hr/canto-maxi-2-zidna-svjetiljka-crna/30732/product/) (77 €).
- **SOLHETTA GU10:** beam angle not published; the renders assume 36°.
- **A switch box where no neutral (blue wire) can be pulled:** only the Shelly 1L, 2L and dimmers work, and only with a plain lamp. Fallbacks: [Sonoff ZBMINI-L2](https://www.protis.hr/products/details/sonoff-zigbee-smart-switch-zbminil2/226159) (21.10 €; Zigbee, plain lamps only); a remote ([HRN013](../issues/HRN013-remotes-where-no-module-fits-a-box.md)).
- **LED strips:** corridor 2.9 m, hall 1.4, masbed 1.6, kid 1.5, TV shelf 2.5 = 9.9 m in all; kitchen 3.0 m. Check the lengths against the rolls in [`products.md`](products.md) before buying: little is spare.
- **PILSKOTT** (picked by Inge, 2026-11-19): pendant 97 cm, 1,100 lm (IKEA 304.778.78); floor lamp 112 cm, 700 lm (IKEA 904.781.20).
- **Not found on sale** (web search, 2026-11-29): a picture light 100 cm wide; a wide shielded up/down bedside light; a remote with one AA battery.
- **A smaller 24 V power supply saves nothing:** LPV-20 and LPV-60 cost about the same (2026-12-06).
- **The Wall Display X2i ordered is black** (2026-12-08).
- **VIMAR USB outlet:** the 09292 without C is USB-A; the sensor needs USB-C (2026-12-09).
- **IKEA KAJPLATS GU10** was the only smart GU10 bulb found with CRI 90 (575 lm, 7.99 €; 2026-11-29). Not bought: the GU10 lamps got plain SOLHETTA bulbs behind a dimmer (Zel, 2026-11-30).

## Log
New entries go here, newest at the bottom: date, what, why, what's next.

- **2026-12-04:** the repo was simplified: every product once in [`products.md`](products.md); `scripts/shopping.py` counts the rest from `lights.md` and `boxes.md`. A reviewer checked the counts by hand.
- **2026-12-06:** the build-in profile 7909TR/AL replaced by angled and flat profiles; weaker strips looked at ([HRN031](../issues/HRN031-the-led-strips-are-brighter-than-the.md)); a router on the list.
- **2026-12-07:** VIMAR push-buttons instead of Shelly fronts; Zel's site notes (one wide Master bathroom mirror, more 1PM Minis, Technical room sockets); the Living room ceiling lamps on dimmers.
- **2026-12-08:** Zel ordered the Shelly modules, the hub and Zigbee stick, the corner holders, the router and one Xana sample. The energy meter on the list ([HRN038](../issues/HRN038-energy-meter-shelly-pro-3em-what-it.md)). Real VIMAR prices.
- **2026-12-09:** the VIMAR carbon matt page and Ellabo's prices. **Next:** the 09066.CM ([HRN036](../issues/HRN036-vimar-09066-cm-ask-ellabo-to-order-it.md)).
- **2026-12-12:** the README links the lamp rule.
- **2026-12-16:** sensor cable 10 cm angled; the display box; colours and plates; shop research ([HRN044](../issues/HRN044-vimar-carbon-matt-and-24-v-supplies.md)).
- **2026-12-17:** a 5-port switch instead of the hub's network socket.
- **2026-12-18:** the electrician's boxes fit the display box and the 24 V boxes. Cleanup: the blank covers and 2-module plates are measured now; issue links instead of old decision numbers.
- **2026-12-18:** USB-C outlet: the white 7.5 W 09292.C, not the 25 W 09292.C.25 (Zel; Shelly warns against fast chargers). No Zagreb shop showed it in stock; the 38.95 € price is not checked for the 7.5 W.
- **2026-12-26:** 17 Dimmer Gen3 instead of 15, 3 i4 instead of 6, plain E27 bulbs instead of 3 smart ones ([HRN054](../issues/done/HRN054-no-wi-fi-a-light-in-every-room-must.md)). **Next:** Zel orders 2 dimmers.
- **2026-12-29:** Domadoo could not deliver the hub and the Zigbee stick; order refunded in full (goods and delivery). The list has the Dell mini PC as the hub, and the stick from nettop.gr. **Next:** Zel asks his brother, then orders ([HRN056](../issues/HRN056-smart-home-hub-order-again-which-one.md)).
