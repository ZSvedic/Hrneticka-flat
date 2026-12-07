# Open decisions

What waits for Zel. A number never changes. A settled item is removed: the decision goes into the file that owns it and into that module's journal.

## To decide
| # | Decision | Options | Where |
|---|---|---|---|
| <a id="d1"></a>1 | **The pendant is not over the dining table.** The real ceiling outlet is over the table's north edge, about 60 cm off | A1 move the outlet in a painted channel on the ceiling · A2 cut the ceiling (breaks the no-cut rule) · C move the table | [Living room](05-works/rooms/living.gen.md#living-pendant-1) |
| <a id="d3"></a>3 | **Paintings not chosen** for the Living room east wall and the Hall (sizes assumed 150×70 and 90×140); real sizes of the bicycle and Canadair pictures. The 4 picture lights and their 24 V boxes wait | – | [Living room](05-works/rooms/living.gen.md) · [Hall](05-works/rooms/hall.gen.md) |
| <a id="d19"></a>19 | **Terrace and Balcony floor** | A wood decking · B tiles 60×60 · C artificial grass | [Design](03-design/README.md#terrace) |
| <a id="d20"></a>20 | **Terrace shade.** Fixing to the building likely needs the co-owners' approval | A pergola · B sails | [Design](03-design/README.md#terrace) |
| <a id="d23"></a>23 | **The hub's network cable.** The hub stands on the shelf, plugged into a double socket: no wall box (Zel, 2026-12-07). But Home Assistant Green has no Wi-Fi, only a network socket | A a network cable from the Hall cabinet to a small network box by the shelf · B the hub in the Hall cabinet, beside the router · C a hub on Wi-Fi (a Raspberry Pi 5 with Home Assistant; Home Assistant advises a cable) | [Technical room](05-works/rooms/tech.gen.md#tech-hub-1) |
| <a id="d24"></a>24 | **Where each wall-light dimmer sits** (about 40×40×20 mm) | A behind the feeding socket · B a new flush box at the lamp · C inside the lamp's base | [lights.md](05-works/lights.md) |
| <a id="d27"></a>27 | **LED strips: nothing spare.** 9.9 m is needed and 2 rolls give 10 m, so one piece is made of two rests joined | A 2 rolls and one joint · B 3 rolls (+43.90 €) | [products.md](06-shopping/products.md) |
| <a id="d31"></a>31 | **The LED strips are brighter than the design asks.** The strip gives 680 lm/m; the design asks 150 (TV shelf), 200 (Corridor niche) and 300 lm/m (Hall niche, wardrobe tops). Every strip has a dimmer | A keep the strip and write a limit into `lights.md`: about 22 %, 29 % and 44 %, final by eye · B the 360 lm/m One Light strip (3.40 € less, no reserve) · C the 300 lm/m VK strip (about 47 € less; colour quality and width not given) | [lights.md](05-works/lights.md) · [why](06-shopping/journal.md) |
| <a id="d32"></a>32 | **A line per LED strip on the room page and the wall sheet** (Zel's brother): length, width, brightness, direction of the light | A add it · B no | [Works](05-works/README.md) |
| <a id="d28"></a>28 | **The light inside the Master bedroom wardrobe has no code.** It is bought (a Shelly 1PM Mini) but is on no page and no drawing | A give it the code `masbed-cable-end-1`: one more point for the electrician (58) · B leave it as a note | [Design](03-design/README.md#master-bedroom) |
| <a id="d37"></a>37 | **living-switch-1 with dimmers** (Zel, 2026-12-07, option C: dimmable bulbs, a Shelly dimmer per lamp wire). Three questions: 1. The model has 4 Living room ceiling points: kitchen (ceiling-light-3), dining (the pendant), ceiling-light-1 between the dining table and the terrace door, ceiling-light-2 over the sofa. Is the "sofa" rocker ceiling-light-2, and what switches ceiling-light-1? 2. The PILSKOTT pendant dims itself: on a dimmer it flickers. A: its output gets a relay (1PM Mini) that stays on · B: a plain dimmable pendant. 3. Two dimmers and a relay (about 12 cm side by side) may not fit behind the plate of the 5–6 cm box: then a dimmer goes into the ceiling box of its lamp | A · B, and the lamps | [Living room](05-works/rooms/living.gen.md#living-switch-1) |
| <a id="d29"></a>29 | **The strip behind the Hall → Living room door** is part of the Hall in the model, but a worker sees it as Living room. The pages already measure from the corners a worker sees | A also correct the two room outlines in the model · B leave the model | [model journal](04-model/journal.md) |

## For us and the electrician
No consultants (2026-12-06). Zel and Claude answer these from the manuals and from samples; the electrician on site.

| # | Question | Where |
|---|---|---|
| <a id="d6"></a>6 | Constant power to the smart lights at every switch | [Smart home](05-works/smart-home.md) |
| <a id="d7"></a>7 | Does the switch by the front door cut the ceiling circuits today? Plan: bridge it. Its box has 2 modules (IMG_2594): "all off" and the ▲▼ pair | [Hall](05-works/rooms/hall.gen.md#hall-switch-2) |
| <a id="d13"></a>13 | Remotes where no module fits a box: A IKEA remote (AAA) · B battery-free switch · C keep looking | [journal](05-works/journal.md) |
| <a id="d22"></a>22 | Later, not at the start: the 2 Daikin AC units and the TV join Home Assistant; then whether the heat pump joins "all off". **The DIRIGERA:** Zel said later, but the owned IKEA lamps and the KAJPLATS bulbs reach Home Assistant only through it: A join it from the start · B those lamps stay in the IKEA app until then | [Smart home](05-works/smart-home.md) |
| <a id="d30"></a>30 | Settings nobody chose yet: do the sensors outside the three bedrooms also turn lights **on**? · minutes until a bathroom fan stops · the Philips Hue outdoor sensor is Zigbee: through the ZBT-2 stick? · the Shelly Presence upright or lying · the cable size for the new light feeds from the socket circuits | [Smart home](05-works/smart-home.md) |
| <a id="d33"></a>33 | **Wi-Fi router** (Zel's brother: Ubiquiti UniFi Express; looked at in the flat on 2026-12-07). The list has 55 Shelly devices on Wi-Fi: does this router serve that many, and does it reach every room? Which model: the Express (about 149 €, sold out at the maker) or the Express 7 (about 232 €)? | [products.md](06-shopping/products.md) |
| <a id="d26"></a>26 | Box type and depth for the wall display, from its manual | [Living room](05-works/rooms/living.gen.md#living-display-1) |
| <a id="d36"></a>36 | **VIMAR dealer:** the prices of 09066, 09062, 09008 and 09041 (all estimates today). Where a box has one button and a free module: does the button sit beside a blank cover, or is there a plate with one opening in the middle? | [products.md](06-shopping/products.md) |

## Check on site
| # | What |
|---|---|
| <a id="d15"></a>15 | The site visit list below |
| <a id="d18"></a>18 | The exact name of the "Prigine Rasvjeta" shop |
| <a id="d25"></a>25 | Ask the carpenter: the closet light is 24 V, at most 5 W, and its cable comes out at tech-cable-end-1 ([Technical room](05-works/rooms/tech.gen.md#tech-cable-end-1)) |

**Site visit list (item 15), power off:**
- **Switch boxes: number of modules and depth.** Known (photos 2026-12-07): living-switch-1 4, living-switch-2 4, masbed-switch-1 3; 2 at hall-switch-1, -2, -3, living-switch-3, tech-switch-1, kid-switch-2. Not counted: living-switch-4, masbed-switch-2, masbed-switch-3, tech-switch-2, kid-switch-1, kid-switch-3, guest-switch-1, guest-switch-2 (drawn with 2: assumed). Depth: none measured yet except four boxes. A VIMAR button needs 35 mm of depth; the Shelly module lies behind or beside it. Tight: hall-switch-3 and masbed-switch-3 (two buttons, two modules): if too shallow, the fan's module goes to the fan. Then: the plate widths in the model and the number of blank covers.
- **Other boxes: shape, modules, depth.** masbed-socket-2 (must take a narrow socket and the bed buttons); the hair-dryer sockets in both bathrooms (a free module for the sensor's USB-C outlet?).
- **Neutral (blue wire):** none in the shutter switch boxes (voltmeter, 2026-12-06): a blue wire is pulled to each. Test the other switch boxes. One shows in living-switch-1.
- **Existing wires:** find them with a detector where a new cable starts at one (living-led-strip-1, kid-wall-light-2 and -3, guest-wall-light-1), and before a new box is drilled above an existing one.
- **Breaker test:** switch off one breaker at a time and write down what goes dead: sockets, lamps, shutters. Then the **circuits** against the plan: the Master bathroom socket and the washing machine on F18, the Guest bathroom socket and the dryer on F19; hall-switch-3 on F3. Open the board: are there two safety switches ("FID sklopka"), and which breakers stand behind each ([circuits](05-works/smart-home.md#circuits))?
- **Count the shutters.** One module per motor: 10 of the 12 Shelly 2PM on the shopping list. The Master bedroom has 2, not 3 (Zel on site, 2026-12-07); count the other rooms. The electrical plan shows 14 shutter outlets.
- **LED strips:** power one roll and hold it in each place in the evening, before anything is cut ([decision 31](#d31)).
- **Mirror outlets:** do they have their own wire at hall-switch-3 and masbed-switch-3? Does each mirror box take a VIMAR 2M frame, the USB-C outlet and a 1PM Mini behind it? Is the electrician fine with a module behind the mirror? Where exactly is the Guest bathroom outlet (read from a photo)?
- **Living room west wall:** the round white cover near the NW corner: its distance from the corner, its height, and what it is. living-led-strip-2 starts above it (Zel, 2026-12-07).
- **Technical room fan:** on which circuit, and where its wire ends (tech-switch-1).
- **Exact spots** of tech-switch-2 and guest-switch-1 (read from photos so far). Bedside socket heights. The Guest room switch column by the door: its distance from the door frame (drawn in the middle of the 20 cm of wall).
- **Terrace lamps:** the type, can they be dimmed (else a relay, not a dimmer), and in which box the module goes.
- **Hall and Corridor spots:** they are switched at living-switch-1 too (Zel on site, 2026-12-07). In which box does the wire to the spots end? Their dimmer goes into that box (planned: hall-switch-1); in the other boxes the old switch wires are joined through.
- **masbed-switch-1:** the depth of the box. Three modules must fit behind the two pairs of shutter buttons and the lantern switch (about 6 cm, an estimate).
- **Bedside rocker:** what does the rocker in masbed-socket-1 switch? Not the Balcony lantern: its switch is in masbed-switch-1.
- **Guest bathroom:** does a vanity 90 wide fit between the basin centre and the bath?
- **Sofa:** the side table's foot needs 3 cm of free height under it.

## Buy and try a sample first
| # | What |
|---|---|
| <a id="d16"></a>16 | **One of each:** SOLHETTA GU10 with a Shelly Dimmer Gen3 (smooth at 2 × 2.5 W? any buzz when dimmed?) · IKEA NYMÅNE (black enough? where does the cable enter? room for the dimmer?) · VIMAR 09066 + 09203 (do both fit the south bedside box?) · Paulmann Xana with Shelly Plus RGBW PM and the 24 V power supply (smooth? does the head tilt? does the power supply whine when dimmed: then "High frequency mode", [wiring](05-works/wiring.md)) · Philips Wyatt: look at the heads in the Art Rasvjeta showroom · **before the bulk order at the VIMAR dealer:** one 09066 with a Shelly i4 and one 09062 with a Shelly 2PM in a real switch box: do they fit, does a press arrive · the two Shelly test fronts (Wall Switch 2 and 4): Zel's own try, no box uses them |
| <a id="d17"></a>17 | **Mirrors.** Guest bathroom, REA 70×70: colour of the light, IP44, wired without a plug, light at the edge. Master bathroom: which wide mirror (about 150×70, the same checks; its cable must reach the outlet above its top edge) |

## Who waits
- **Electrician:** the works start this week (Zel, 2026-12-06). 58 points on the room pages; 10 of them wait (a red square: do not drill yet) until 3, 23, 25 and 26 are settled. living-switch-1 waits for 37. First the walk-through with the [print file](05-works/print.gen.pdf); the screws of each module: [wiring](05-works/wiring.md).
