# Hrnetička smart home: decisions, open points, rooms, devices

**Version:** v43 (2026-12-04)

Zel's decisions of 2026-11-29 and 2026-12-01 (control scheme). For the smart-home consultants: `smart-home-brief.md`. Codes (`room-what-number`): `light-points.md`; old labels (DA, MS, R1, 16 …): `old-codes.md`. Positions are in the model (`04-model/Hrneticka.sh3d`) and the electrician files (`Hrneticka-elektricar.md/.pdf`). "Plan" = electrical project `Mapa III_Elektrotehnički projekt.pdf` (Drive, Building-docs; see `01-building`), p. 56 (flat plan, circuit number at every point) and p. 62 (board +RS2).

## 1 Decisions (Zel, 2026-11-29; control scheme 2026-12-01)

**Hub (Zel, 2026-12-02):** a Home Assistant Green in the **Technical room** (tech-hub-1; the drywalls around it let the signal through) controls the whole flat. Everything can also be controlled from a phone or a phone voice assistant.

**Radios (Zel, 2026-12-02):** control over **Matter and Wi-Fi** is preferred. A Zigbee USB stick on the Home Assistant Green is only a backup.

**Who does what (Zel, 2026-12-02):** the consultants offer the smart-home devices and the Home Assistant setup, make the layout for the electrician, and check and update the shopping list; Zel's electrician implements the layout (all wiring and boxes); Zel buys all lamps and bulbs.

**Lights**
- Every light is smart: either a smart lamp, driver or bulb on constant power, or a plain lamp switched or dimmed by a smart module.
- The current ceiling lights in the rooms are replaced with smart lights.
- New wall lights are fed from the nearest socket circuit. No new cables from the board (that would mean cutting the concrete ceiling).

**Switches (Zel, 2026-12-01): few buttons, the same idea everywhere.** Each room group has an up/down switch by the door. **Up** = the next, brighter scene of that group; **down** = the next, darker scene, and after the first scene, off. Anyone can use it without knowing which button does what. Up at the last step does nothing. Hold up = brighter, hold down = darker (Zel, 2026-12-02). The ambient scene follows outdoor brightness (light sensor).
- Hardware: **Shelly's own wired wall switches**: Shelly Wall Switch 2 (two buttons: up, down), [Shelly Wall Switch 4](https://www.shelly.com/products/shelly-wall-switch-with-4-buttons-white) (four buttons) and Shelly Wall Switch 1 (one button), with a Shelly module behind (section 4). Each front is 70×70 mm and needs a **Shelly frame**, sold separately: 1-gang, or 2-gang where a box takes two fronts (Zel, 2026-12-03; per box in section 4). The boxes are Italian (VIMAR Neve Up, 2–4 modules) or round: whether a front fits each box is drawn in `scripts/boxes.py`'s pages (electrician PDF and brief) and checked on site (`OPEN-DECISIONS.md` item 15).
- If a box is too shallow for a module: a Shelly model that fits; if none fits, battery remotes (open point 13).

**Room groups and scenes (Zel, 2026-12-01)**

| Group | Rooms | Scene switches (up/down) | Up 1× | Up 2× | Up 3× | Up 4× |
|---|---|---|---|---|---|---|
| Living | Living room, Hall, Corridor | living-switch-1, hall-switch-1, hall-switch-2 | ambient | dining | kitchen | full |
| Master bedroom | Master bedroom | masbed-switch-2; bed pairs masbed-button-1, -2 | ambient (no ceiling lamp) | full | – | – |
| Master bathroom | Master bathroom | masbed-switch-3 (Master bedroom side of the door, + fan button) | mirrors | + ceiling | – | – |
| Guest bathroom | Guest bathroom | hall-switch-3 (Hall side of the door, + fan button) | mirror | + ceiling | – | – |
| Technical room | Technical room | tech-switch-1 | wall light | + spots | – | – |
| Kid room | Kid room | kid-switch-1 | all ambient | + ceiling lamps | – | – |
| Guest room | Guest room | guest-switch-2 | all ambient | + ceiling lamp | – | – |
| Terrace | Terrace | living-switch-2 (by the terrace door, next to the shutter buttons), kid-switch-2 (by the Kid room's east terrace door) | lamps on | – | – | – |
| Balcony | Balcony | masbed-switch-1 (by the balcony door, next to the shutter buttons) | lantern on | – | – | – |

**Living group steps** (Zel, 2026-12-01):
1. **Ambient:** floor lamp, picture lights, TV shelf (strip and pucks), hall-led-strip-1, corridor-led-strip-1, kitchen bar (living-led-strip-2) 40 %.
2. **Dining:** + living-pendant-1; kitchen bar stays 40 %.
3. **Kitchen:** kitchen bar 100 % + living-ceiling-light-3 (west, by the kitchen).
4. **Full:** + living-ceiling-light-1, -2 and the Hall and Corridor spots; every light of the group at 100 %.

**Bed switches in the Master bedroom** (masbed-button-1, -2; Zel, 2026-12-01): an up/down pair at each side. Up 1× = own bedside light, 2× = Master bedroom ambient. Down 1× = own bedside light off, 2× = the whole Master bedroom off. Both go in the existing socket boxes, no new boxes; the same switch on both sides: **VIMAR Neve Up [09066](https://www.vimar.com/en/int/catalog/product/index/code/09066)** (two push-buttons, 1 module), because the Shelly Wall Switch (70×70 mm) cannot share a box with a socket (Zel, 2026-12-02). North: next to the Schuko, which stays. South (smaller box): the Schuko becomes a narrow socket [09203](https://www.vimar.com/en/int/catalog/product/index/code/09203) (P17/11 with earth, takes a Euro plug). The dimmer goes at the lamp. The Kid room and Guest room are small and get **no bed button** (Zel, 2026-12-02; kid-button-1 and guest-button-1 removed): their reading lights follow the room steps.

**Master switch (hall-switch-2, by the front door; Zel, 2026-12-01):** two switches in that place. A one-button **"all off"** (Shelly Wall Switch 1): when you leave, it turns off every light (closet lights, kitchen bar, mirrors, Terrace and Balcony included) and closes the shutters. Next to it an **up/down** pair for the living group.

**Integrations later (Zel, 2026-12-03):** the 2 Daikin AC units, the TV (probably Samsung or LG; model decided later) and the IKEA DIRIGERA are joined to Home Assistant later, not in the first offer. Then "all off" also turns them off; whether the separate Daikin heat pump joins is decided then.

**Smart display (Zel, 2026-12-01):** one **Shelly Wall Display X2i**, the only display in the flat, in a new wall box east of living-switch-1 (living-display-1), fed from living-socket-1 below.

**Shutters (Zel, 2026-12-01; open point 9 decided):** the shutter switches stay where they are and become Shelly switches (Wall Switch 2 + a Shelly 2PM Gen4 in cover mode per motor; in the Master bedroom one up/down pair moves all its shutters together; at living-switch-2 the east and west shutters move separately, Zel 2026-12-02), so a shutter works from the wall and from Home Assistant. Home Assistant may move them on its own, e.g. someone is home and the sun rises → lower the east shutters. Presence: the phones (Home Assistant app) plus a presence sensor per room.

**Water leak sensor (Zel, 2026-12-02; model 2026-12-03):** one **Shelly Flood Gen4** in the Technical room (4 × AA batteries; Wi-Fi, Zigbee or Matter).

**Presence sensors (Zel, 2026-12-03):** 8 × **Shelly Presence Gen4** (radar), one per room; Hall and Corridor share one. Each sits just above a small flush box with a **VIMAR Neve Up 09292.C** USB-C outlet (5 V 1.5 A, 1 module, white; the sensor needs 5 V 1 A) on a short C-to-C cable. The box is fed from the box straight below it (same circuit); any USB-C sensor can replace the Shelly later. Box centre at 200 above the floor (best height for the sensor); in the bathrooms at the hair-dryer socket's height, to cut as few tiles as possible (that height is set in the sensor app). Places and feeds: section 4.
- **Rule A:** in the Master bedroom, Kid room and Guest room presence **never turns a light on**. It only does "room empty → off" and the shutters; lights come on from the buttons. The bed is masked with the sensor's blind-spot zones.
- Living room: the sensor stands on a 45° wedge (printed stand), turned towards the sofa. Bathrooms: straight on the wall; the mirrors make ghost reflections behind the wall, which the sensor's room-boundary setting removes.
- Presence also runs the bathroom fans (below) and, with the phones, the shutters.

**Bathroom fans (Zel, 2026-12-01; rule 2026-12-02):** smart. A Shelly module on each fan; the fan turns off X minutes after someone leaves the bathroom (presence sensor; X to choose, no humidity sensor). Fan buttons: outside the doors, at hall-switch-3 and masbed-switch-3 (both have light and fan rockers today, Zel 2026-12-02). No switches inside the bathrooms: the white flaps there are hair-dryer sockets (guesbath-socket-1, masbath-socket-1), which stay.

## 2 Known facts

- The flat is finished; the wiring is as built.
- Plan, technical text p. 22: switches and sockets flush-mounted; single conductors (P/F) in plastic conduits (NYM-J cable in bathrooms); lighting 1.5 mm², sockets 2.5 mm²; switches at 1.2 m; ordinary and two-gang switches in the rooms, two-way switches in the Hall.
- The plan gives no box depth and no master switch. **Box depth measured (Zel, 2026-11-30, four Living-room boxes): about 50–80 mm** (`02-as-built/as-built.md`), so switch option 1 (Shelly behind the switch) fits. The living-switch-1 box is too small for its modules; the electrician enlarges it.
- **Switch range: VIMAR Neve Up** (IMG_2541). Shelly modules work behind any brand: the switch only closes a contact into the module's input. Zel's choice for the fronts (2026-12-01): Shelly's own Wall Switch 1 / 2 instead of VIMAR push-buttons (section 1); their fit in these Italian boxes is to be checked. The double sockets stay VIMAR Neve Up.
- Zel owns an IKEA DIRIGERA hub and IKEA Zigbee lights, including the PILSKOTT lamps (living-pendant-1, living-floor-lamp-2; two more PILSKOTT floor lamps are spare: masbed-floor-lamp-1, removed 2026-12-01, and living-floor-lamp-1, removed 2026-12-02).
- **Board +RS2** (Hall south wall, beside the HD weak-current box). Circuits from p. 62, rooms from p. 56:

| Circuit | Short name | Breaker | Feeds (plan) | Used here for |
|---|---|---|---|---|
| F1 | Living room lights and shutters | B10 | lighting Living room; plan also shows the Technical room ceiling, the Terrace lamps and the living-room shutter outlets on it | ceiling lights, shutters (Living room) |
| F2 | lights and shutters of the Hall and the rooms | B10 | lighting Hall and rooms; shutter outlets in Master bedroom, Technical room, Kid room, Guest room | ceiling lights, shutters (rooms) |
| F3 | bathroom lights and fans | B10 | bathroom lighting + fans | bathroom ceiling lights; masbath-mirror-light-1, -2; guesbath-mirror-light-1 |
| F14 | kitchen worktop sockets | B16 | kitchen worktop sockets | living-led-strip-2 |
| F15 | Living room sockets | B16 | living-room sockets | living-picture-light-1, -2, -3; living-led-strip-1 (+ living-shelf-light-1, -2); lamp sockets; living-socket-1 becomes a double socket (night light) |
| F16 | sockets of the Kid room and Guest room | B16 | room sockets: Kid room, Guest room | tech-wall-light-1, corridor-led-strip-1, guest-wall-light-1, -2, kid-wall-light-1, -2, -3, kid-led-strip-1 |
| F17 | Master bedroom sockets | B16 | room sockets: Master bedroom | masbed-wall-light-1, -2, -3, hall-picture-light-1, hall-led-strip-1, masbed-led-strip-1, hall-socket-1 (new double socket from masbed-socket-3, night light) |
| F18 | washing machine | B16 | washing machine | tech-cable-end-1, tech-hub-1 (small loads) |

Check each circuit with a tester before connecting.

- **Shutters on the plan:** 14 shutter outlets ("R") and up/down shutter switches at 8 places. All eight exist (living-switch-2, -3, -4, masbed-switch-1, kid-switch-2, -3, guest-switch-1, tech-switch-2). living-switch-2: 2 shutters and 2 switches, not the plan's 3 (Zel, 2026-12-02), so about 13 motors; count the others on site.
- **Device facts checked on the web (2026-11-29):**
  - Shelly 1 Mini / 1PM Mini Gen4: 29×34×16 mm.
  - Shelly 2PM Gen4: 37×42×16 mm; two channels or one shutter.
  - Shelly Dimmer Gen4: sold out (Shelly EU shop, 2026-12-03). **Shelly Dimmer Gen3** instead (Zel, 2026-12-03): about 40×40×20 mm (retailer figure; check); works without neutral, but then needs a bypass under 20 W; with the neutral every box gets (open point 8), no bypass.
  - Shelly Presence Gen4: 64×41×26 mm; USB-C 5 V 1 A; best at 2 m with about 15° tilt; covers 140° on a wall; finds a still person up to 3 m; zones, blind spots and room boundary in the app; the plate screws flat to the wall (only a 180° flip), so a 45° turn needs a wedge.
  - Shelly Wall Switch 1 / 2 / 4: 70×70×12 mm; frame sold separately; Shelly publishes no screw spacing and no adapter for Italian 503 boxes.
  - Shelly i4 Gen4: four inputs, no relay; size not published.
  - Shelly Gen4 runs Matter (default) or Zigbee, one at a time, plus Wi-Fi.
  - Home Assistant Green: Ethernet, 2× USB, no Zigbee or Thread radio.
  - Home Assistant Connect ZBT-2: Zigbee **or** Thread, one at a time.
  - IKEA remotes: RODRET 1× AAA; SOMRIG 1× AAA; STYRBAR and BILRESA 2× AAA. **No remote with one AA battery was found** (open point 13).

## 3 Open points (not decided)

Numbered as in `OPEN-DECISIONS.md` (5–14; 5, 8, 9, 10, 11 and 12 are decided).

5. **Wall-box depth: DECIDED option 1** (Zel measured 2026-11-30: about 50–80 mm in the Living room). A Shelly module goes behind each switch; living-switch-1 gets a bigger box. The electrician checks one box per room when he opens them; options 2 and 3 only for a box that turns out shallower.
6. **Constant power to smart lights:** a wall switch must not cut a smart light, and a dimmer module must not sit in front of it. Section 4 says for each switch whether its module only reports button presses or also switches a plain lamp.
7. **Master switch wiring:** it probably cuts the ceiling-light circuits; smart ceiling lights would then drop off the network each time. Plan: bridge it, so the circuits stay live, and put the two Shelly switches there ("all off" + living up/down, section 1), which send commands to Home Assistant. Check on site; the box by the front door (hall-switch-2) must take two switches. Mapa III p. 56 shows one end of a two-way pair there and the other end at hall-switch-1.
8. **Neutral wire at the switch boxes: DECIDED (Zel, 2026-12-01).** **Every switch box gets a neutral**, because every wall switch becomes a Shelly push-button with a module. Where a box has none, the electrician brings one (blue 1.5 mm², device 22) from the socket below it. **Rule:** a module's phase and neutral must come from the same circuit, or the RCD can trip and the wiring breaks the rules. So: where the module only reads buttons (Shelly i4), take both phase and neutral from that socket; where the module switches a lamp or a shutter on the lighting circuit (Dimmer Gen3 for the spots, 2PM in the bathrooms, shutter modules), take the neutral from that lighting circuit (light point or junction box), not from the socket. Per box (distances from the model): (a) socket source, buttons only: living-switch-1, masbed-switch-2, kid-switch-1, guest-switch-2 and hall-switch-2 (hall-socket-2, F17 on the plan) have a socket straight below. (b) lighting or shutter circuit: masbed-switch-3, hall-switch-3, hall-switch-1, tech-switch-1 and the eight shutter boxes. kid-switch-2 may hold two circuits (shutter F2, terrace lamp F1 on the plan): never join their neutrals. Background: the neutral was unknown; the project doesn't say (p. 22: neutral and earth run "to every consumer", i.e. to the light points; p. 56 shows no conductor counts). Usual practice here: only phase and switched wire(s) in the switch box. Most Shelly modules (1 Mini, 1PM Mini, 2PM, i4) need a neutral; no-neutral types (Dimmer Gen3, 1L/2L) draw power through the lamp, need a minimum load or bypass, and don't suit smart bulbs. Check on site: power off, open one box per room; two wires (three for two-gang) and no blue wire = no neutral. A blue 1.5 mm² neutral can usually be pulled from the nearest junction box through the conduit (device 22).
9. **Shutters: DECIDED (Zel, 2026-12-01):** a Shelly 2PM Gen4 in cover mode behind each existing shutter switch, with a Shelly Wall Switch 2 in front; no new motors. Still to count the motors on site (item 15).
10. **Radios: DECIDED (Zel, 2026-12-02):** Matter and Wi-Fi first; one Zigbee USB stick (Home Assistant Connect ZBT-2) on the Home Assistant Green only as a backup. The owned IKEA Zigbee lamps stay on the DIRIGERA, which passes them to Home Assistant over Matter. IKEA's current smart range (KAJPLATS) is Matter over Thread, also through the DIRIGERA.
11. **Place of the Home Assistant Green: DECIDED (Zel, 2026-12-02):** the Technical room (tech-hub-1; corridor-hub-1 removed). Exact spot: Claude's proposal, above the shelf over the machines, fed from tech-socket-1; Zel to confirm, because that is the washing machine's circuit (F18): if it trips, the hub is off too. It needs a network cable (CAT6) from the HD box in the Hall.
12. **How the wall lights become smart: DECIDED B (Zel, 2026-11-30; Gen3 2026-12-03).** Plain dimmable GU10 bulbs (LEDARE; at IKEA Croatia now SOLHETTA 345 lm dimmable) with a Shelly Dimmer Gen3 (Gen4 sold out) at each wall light or its feeding socket. The bed buttons (masbed-button-1, -2) are wired to their light's dimmer. The 13 GU10 ceiling spots follow: plain bulbs behind one Dimmer Gen3 per circuit (hall-switch-1 box for Hall + Corridor, tech-switch-1 box for Technical room). Every box gets a neutral (8), so no bypass is needed; still check on a sample that 2 × 2.5 W dims without flicker (`OPEN-DECISIONS.md` item 16).
13. **No single-AA remote found.** For switch option 3:
   - **A:** IKEA RODRET (1× AAA, rechargeable LADDA);
   - **B:** battery-free kinetic switches (EnOcean or Zigbee Green Power, e.g. Friends of Hue);
   - **C:** keep looking.
14. **Feed of the second Master bathroom mirror (masbath-mirror-light-2).** The existing mirror outlet (masbath-mirror-light-1) sits behind the west mirror; the east mirror needs its own feed. Tiles go floor to ceiling. Options:
    - **A:** short chase between the two (tiles cut and replaced behind the mirrors; a strip shows between them);
    - **B:** one driver behind the west mirror, thin low-voltage cable to the east mirror hidden in a joint or behind a back panel joining both mirrors;
    - **C:** back to one wide mirror over both basins.

## 4 Switch positions and modules

All switch boxes exist (as-built switches from the site photos) except living-display-1 (new box). Front: Shelly Wall Switch 2 (up/down pair), Wall Switch 4 or Wall Switch 1 (one button); at the bed VIMAR 09066 (section 1). The module behind reads the buttons; in "detached" mode it only reports presses to Home Assistant, which steps the scenes. Open points 6 and 8 apply to every row.

**Frames and plates (Zel, 2026-12-03):** the builder fits plates on all boxes after the second painting (end of December). Bought here only where theirs won't fit: the **Shelly frames** (column Frame; 14 × 1-gang, 3 × 2-gang) and the double-socket plates of living-socket-1 and hall-socket-1. Sockets and the bed boxes keep the builder's VIMAR plates (the module count stays). Shelly frames are square, VIMAR plates rectangular, both white. Front view of every box (width in modules, fronts, height, distance to the nearest corner or door): pages from `scripts/boxes.py` in the electrician PDF and the brief.

| Code | Place | Circuit | Front | Module behind | Controls | Frame |
|---|---|---|---|---|---|---|
| living-switch-1 | Living room, by the Hall door | F1 | Wall Switch 2: living up/down | Shelly i4 Gen4 (4 inputs, no relay); the lamp wires are joined in the box, so the lamps always have power; box enlarged (Zel: too small) | living group | 1-gang |
| living-display-1 | Living room, new box east of living-switch-1 | F15 (living-socket-1) | Shelly Wall Display X2i | – (its own power base) | the whole flat on a touch screen | its own (display) |
| living-switch-2 | Living room, by the terrace door | F1 | Wall Switch 4 (east and west shutter, a pair each) + Wall Switch 2 (Terrace up/down) | 2 × Shelly 2PM Gen4 in cover mode (one per motor) + Shelly i4 Gen4 for the Terrace pair; three modules and two 70 mm fronts: check the box | both terrace-door shutters, separately; Terrace group | 2-gang |
| living-switch-3, -4 | Living room, by the windows | F1 | Wall Switch 2: shutter up/down | Shelly 2PM Gen4 in cover mode per shutter | living-room shutters | 1-gang each |
| hall-switch-2 | Hall, by the front door, handle side (north) | F2 | Wall Switch 1 "all off" + Wall Switch 2 living up/down | Shelly i4 Gen4 (3 inputs); the box must take two switches (7) | whole flat off; living group | 2-gang |
| hall-switch-1 | Hall, by the Master bedroom door | F2 | Wall Switch 2: living up/down | Shelly Dimmer Gen3 for the Hall + Corridor spots (12 B); its 2 inputs take the buttons | living group | 1-gang |
| masbed-switch-2 | Master bedroom, by the door | F2 | Wall Switch 2: up/down | Shelly i4 Gen4 | Master bedroom group | 1-gang |
| masbed-switch-1 | Master bedroom, window corner, by the balcony door | F2 | 2 × Wall Switch 2: shutter up/down, Balcony up/down | Shelly 2PM Gen4 in cover mode (plan: 3 shutters) + Shelly i4 Gen4; balcony-wall-light-1: a Shelly 1PM Mini Gen4 here if its feed passes this box (check on site), else at the lantern | Master bedroom window shutters; Balcony group | 2-gang |
| masbed-button-1, -2 | Master bedroom, one at each bed side, in the existing boxes of masbed-socket-1, -2 | from masbed-wall-light-2 / -3 | up/down pair each (VIMAR 09066) | the 2 inputs of that light's Shelly Dimmer Gen3 (12) | up 1× own light, 2× Master bedroom ambient; down 1× own light off, 2× Master bedroom off | builder's VIMAR plate (module count unchanged) |
| masbed-switch-3 | Master bedroom, south of the Master bathroom door | F3 | Wall Switch 4: up/down + fan (fourth button spare); light and fan rockers today (Zel 2026-12-02) | Shelly 2PM Gen4, **switches plain lamps**, two channels: masbath-ceiling-light-1; masbath-mirror-light-1, -2 (check that the mirror outlet has its own wire here); its 2 inputs take up/down + Shelly 1PM Mini Gen4 for the fan (here or at the fan) | Master bathroom group; fan | 1-gang |
| hall-switch-3 | Hall, outside the Guest bathroom door, under the board | F3 (check) | Wall Switch 4: up/down + fan (fourth button spare); light and fan rockers today (Zel 2026-12-02) | Shelly 2PM Gen4, **switches plain lamps**, two channels: guesbath-ceiling-light-1; guesbath-mirror-light-1 (check that the mirror outlet has its own wire here) + Shelly 1PM Mini Gen4 for the fan (here or at the fan) | Guest bathroom group; fan, off X minutes after the guest bathroom is empty | 1-gang |
| tech-switch-1 | Technical room, by the door | F1 | Wall Switch 2: up/down | Shelly Dimmer Gen3 for the plain spots (12 B); its inputs take the buttons | Technical room group | 1-gang |
| kid-switch-1 | Kid room, by the door | F2 | Wall Switch 2: up/down | Shelly i4 Gen4 | Kid-room group | 1-gang |
| kid-switch-2 | Kid room, by the east terrace door | F2 (shutter); terrace lamp F1 on the plan (check) | Wall Switch 4: shutter up/down + Terrace up/down; two narrow switches today: shutter, terrace light (Zel 2026-12-02) | Shelly 2PM Gen4 in cover mode + Shelly i4 Gen4 for the Terrace pair | Kid-room east terrace door; Terrace group | 1-gang |
| kid-switch-3 | Kid room, by the south terrace door | F2 | Wall Switch 2: shutter up/down | Shelly 2PM Gen4 in cover mode | Kid-room south terrace door | 1-gang |
| guest-switch-2 | Guest room, by the door | F2 | Wall Switch 2: up/down | Shelly i4 Gen4 | Guest-room group | 1-gang |
| guest-switch-1 | Guest room, west of the window | F2 | Wall Switch 2: shutter up/down | Shelly 2PM Gen4 in cover mode | Guest-room window | 1-gang |
| tech-switch-2 | Technical room, south wall by the terrace door (IMG_2031) | F2 | Wall Switch 2: shutter up/down | Shelly 2PM Gen4 in cover mode | Technical room door | 1-gang |

Switches that only report presses control smart lights, so the circuit behind them must stay live. The PILSKOTT lamps likewise need their ceiling point and sockets always on.

**Presence sensors (Zel, 2026-12-03; section 1).** Each `<code>` is a new small flush box with a VIMAR 09292.C USB-C outlet (1 module; builder's plate, or VIMAR 2M plate 09662.01 if they have none); the Shelly Presence Gen4 sits just above it. In the bathrooms the sensor uses the socket's own box if it has a free module (check on site).

| Code | Place | Fed from | Does |
|---|---|---|---|
| living-presence-1 | Living room, entrance drywall above the living-switch-1 column, 200; on a 45° wedge turned to the sofa | the box below (living-switch-1; phase and neutral as its i4) | living group; room empty → off |
| hall-presence-1 | Hall, north wall at the T, about 30 cm east of hall-socket-1 (east of the artwork), 200, looking down the Corridor | hall-socket-1 (F17) | Hall and Corridor (living group); room empty → off |
| masbed-presence-1 | Master bedroom, 200, above masbed-switch-2 (the cable runs beside the thermostat) | masbed-switch-2 box (socket below) | Rule A; bed masked; shutters |
| kid-presence-1 | Kid room, 200, above kid-switch-1 (cable beside the thermostat) | kid-switch-1 box (socket below) | Rule A; bed masked; shutters |
| guest-presence-1 | Guest room, 200, above guest-switch-2 (cable beside the thermostat) | guest-switch-2 box (socket below) | Rule A; bed masked; shutters |
| tech-presence-1 | Technical room, 200, above tech-switch-1; the heat pump unit's fan masked | tech-switch-1 box (F1) | Technical room group; room empty → off |
| masbath-presence-1 | Master bathroom, east wall, north of masbath-socket-1, at its height (126); straight, room boundary set against the mirrors | masbath-socket-1 | mirrors and ceiling; fan off X minutes after the room is empty |
| guesbath-presence-1 | Guest bathroom, east wall, north of guesbath-socket-1, at its height (126), about 10 cm clear of the mirror | guesbath-socket-1 | mirror and ceiling; fan off X minutes after the room is empty |

## 5 Room groups: lights, feed, protocol, scenes

- Protocol: "IKEA" = owned IKEA Zigbee lamp through the DIRIGERA (Matter to Home Assistant); "Matter" = smart lamp or bulb over Matter; "Wi-Fi LED" = 24 V power supply + Wi-Fi or Matter LED controller (proposal: Shelly Plus RGBW PM); "Shelly" = Shelly Gen4 module (Matter or Wi-Fi); "12" = plain GU10 bulb + Shelly Dimmer Gen3 (open point 12, decided B); "24 V" = 24 V power supply + Shelly Plus RGBW PM (Wi-Fi), which dims 24 V lights (4 outputs).
- Steps as in section 1: up goes one column right, down one column left, and left of the first column is off. "sensor" = the level follows outdoor brightness (lower when dark outside, higher at dusk or on dull days; tune in Home Assistant). Percentages are starting values.

**Living group: Living room, Hall, Corridor** (living-switch-1, hall-switch-1, hall-switch-2; the display living-display-1)
| Light | Fed from | Protocol | 1 Ambient | 2 Dining | 3 Kitchen | 4 Full |
|---|---|---|---|---|---|---|
| living-floor-lamp-2 | F15 socket (always on) | IKEA | sensor | sensor | sensor | 100 % |
| living-picture-light-1, -2, -3 (Paulmann Xana) | F15 sockets: -1 from the TV shelf box, -2 from a box at living-socket-6, -3 from a box at living-socket-1 | 24 V | sensor | sensor | sensor | 100 % |
| living-shelf-light-1, -2 + living-led-strip-1 (TV shelf) | F15, TV socket | 24 V (one Shelly for the strip, the pucks and living-picture-light-1) | sensor | sensor | sensor | 100 % |
| hall-led-strip-1 | F17, via the Master bedroom (route to check) | Wi-Fi LED | sensor | sensor | sensor | 100 % |
| corridor-led-strip-1 | F16, Guest-room socket by its door | Wi-Fi LED | sensor | sensor | sensor | 100 % |
| hall-picture-light-1 (Paulmann Xana) | F17, box at hall-socket-1 (fed from the Master bedroom socket behind the wall) | 24 V | sensor | sensor | sensor | 100 % |
| living-led-strip-2 (kitchen bar) | F14, worktop socket | Wi-Fi LED | 40 % | 40 % | 100 % | 100 % |
| living-pendant-1 (dining) | F1, ceiling point | IKEA | off | 80 % | 80 % | 100 % |
| living-ceiling-light-3 (west, by the kitchen) | F1, ceiling point | Matter | off | off | 100 % | 100 % |
| living-ceiling-light-1, -2 | F1, ceiling points | Matter | off | off | off | 100 % |
| hall-spot-1 … -5, corridor-spot-1, -2 (GU10) | F2, ceiling | 12 | off | off | off | 100 % |
| night lights (IKEA MÖRKRÄDD, own light sensor) | F15 living-socket-1, F17 hall-socket-1 (both made double) | none | always on at dark, not in any scene | | | |

**Terrace group** (Terrace pairs of living-switch-2 and kid-switch-2)
| Light | Fed from | Protocol | 1 On |
|---|---|---|---|
| terrace-wall-light-1, -2 | F1 | 12 (one Shelly Dimmer Gen3, or a plain relay if the lamps are not dimmable; in which box: check on site; a terrace lamp switch is in kid-switch-2, Zel 2026-12-02) | 100 % (up again: nothing; hold dims) |

**Balcony group** (masbed-switch-1 second pair)
| Light | Fed from | Protocol | 1 On |
|---|---|---|---|
| balcony-wall-light-1 (lantern, real; Zel 2026-12-01) | check on site (likely F2 through masbed-switch-1) | Shelly 1PM Mini Gen4 or a smart bulb | 100 % |

**Master bedroom** (masbed-switch-2; bed pairs masbed-button-1, -2)
| Light | Fed from | Protocol | 1 Ambient | 2 Full |
|---|---|---|---|---|
| masbed-wall-light-1 | F17, double socket behind the wardrobe | 12 | sensor | 100 % |
| masbed-wall-light-2, -3 (Philips Wyatt, + own bed pair) | F17, bedside sockets below | 12 | sensor | 100 % |
| masbed-led-strip-1 | F17, double socket behind the wardrobe | Wi-Fi LED | sensor | 100 % |
| masbed-ceiling-light-1 | F2, ceiling point | Matter | off | 100 % |
| wardrobe interior light (no code; door switch) | F17, double socket behind the wardrobe | Shelly 1PM Mini Gen4 | own door switch; master "all off" | |

Bed pair: up 1× = own bedside light (sensor level), 2× = step 1 Ambient; down 1× = own bedside light off, 2× = Master bedroom off.

**Master bathroom** (masbed-switch-3)
| Light | Fed from | Protocol | 1 | 2 |
|---|---|---|---|---|
| masbath-mirror-light-1, -2 | F3, existing mirror outlet (-2: open point 14) | Shelly 2PM channel 1 (plain lamp) | on | on |
| masbath-ceiling-light-1 (IP44) | F3 | Shelly 2PM channel 2 (plain lamp) | off | on |
| fan | F3 | Shelly 1PM Mini Gen4 | own button, off X minutes after the room is empty; not in the steps | |

**Guest bathroom** (hall-switch-3): the same, with guesbath-mirror-light-1, guesbath-ceiling-light-1 and its fan.

**Technical room** (tech-switch-1)
| Light | Fed from | Protocol | 1 | 2 |
|---|---|---|---|---|
| tech-wall-light-1 | F16, Kid-room north socket through the drywall | 12 | sensor | 100 % |
| tech-spot-1 … -6 (GU10) | F1, ceiling | 12 | off | 100 % |
| tech-cable-end-1 closet light (door switch) | F18, washer socket | Shelly 1PM Mini Gen4 | own door switch; master "all off" | |

**Kid room** (kid-switch-1)
| Light | Fed from | Protocol | 1 Ambient | 2 Full |
|---|---|---|---|---|
| kid-wall-light-1 (bed) | F16, socket by the door | 12 | sensor | 100 % |
| kid-wall-light-2, -3 (desk) | F16, double socket under the desk | 12 | sensor | 100 % |
| kid-led-strip-1 | F16, north-wall socket | Wi-Fi LED | sensor | 100 % |
| kid-ceiling-light-1, -2 | F2, ceiling points | Matter | off | 100 % |

**Guest room** (guest-switch-2)
| Light | Fed from | Protocol | 1 Ambient | 2 Full |
|---|---|---|---|---|
| guest-wall-light-1 (sofa bed) | F16, west-wall socket | 12 | sensor | 100 % |
| guest-wall-light-2 (desk side) | F16, double socket under the desk | 12 | sensor | 100 % |
| guest-ceiling-light-1 | F2, ceiling point | Matter | off | 100 % |

**Master "all off" (hall-switch-2)** turns off every light above (closet lights, mirrors, Terrace and Balcony included) and closes the shutters. The AC units, the TV and the DIRIGERA join later (section 1, integrations later). The night lights stay (not smart).

## 6 Devices to buy

Products, prices and shops: `06-shopping/shopping-list.md`. Quantities from the model and the plan. **[n]** = depends on open point n. Names are examples checked on the web; choose after the open points.

| # | Device | Qty | For | Depends |
|---|---|---|---|---|
| 1 | Home Assistant Green | 1 | hub | – |
| 2 | Home Assistant Connect ZBT-2 (Zigbee) + USB extension about 1 m | 1 | backup radio | 10 decided |
| 3 | ~~second ZBT-2 (Thread)~~ | 0 | – | 10 decided: Thread through the DIRIGERA |
| 4 | CAT6 cable + RJ45 socket + box at the hub (tech-hub-1) | 1 set | hub network | 11 decided (exact spot to confirm) |
| 5 | Shelly i4 Gen4 (4 inputs, no relay) behind scene switches that only report presses | 8 (living-switch-1, living-switch-2 Terrace pair, hall-switch-2, masbed-switch-2, masbed-switch-1 Balcony pair, kid-switch-1, kid-switch-2 Terrace pair, guest-switch-2) | scene buttons | [8] |
| 6 | Shelly 2PM Gen4 (two channels; its 2 inputs take the up/down buttons) | 2 (masbed-switch-3, hall-switch-3) | bathroom ceiling + mirrors | [8] |
| 7 | Shelly Wall Switch 2 (wired, 2 buttons) in front of the modules; fit per box: `scripts/boxes.py` pages | 15: 9 scene pairs (living-switch-1, living-switch-2 Terrace, hall-switch-1, -2, masbed-switch-1 Balcony, masbed-switch-2, tech-switch-1, kid-switch-1, guest-switch-2) + 6 shutter pairs (living-switch-3, -4, masbed-switch-1, kid-switch-3, guest-switch-1, tech-switch-2) | all switches | Zel, 2026-12-01 |
| 7a | Shelly Wall Switch 1 (wired, 1 button) | 1 (hall-switch-2 "all off") | single buttons | Zel, 2026-12-01 |
| 7c | Shelly Wall Switch 4 (wired, 4 buttons) | 4 (living-switch-2 two shutters, kid-switch-2 shutter + Terrace, masbed-switch-3 and hall-switch-3 up/down + fan) | several functions in one square box | Zel, 2026-12-02 (kid-switch-2); the others Claude |
| 7d | Shelly frame for the Wall Switch fronts (sold separately) | 14 × 1-gang + 3 × 2-gang (living-switch-2, hall-switch-2, masbed-switch-1) | all Shelly fronts | Zel, 2026-12-03 |
| 8 | Fallback if no module fits: battery remotes (BILRESA, or kinetic) | only for a box that is too shallow | – | [13] |
| 9 | Shelly 2PM Gen4 in cover mode, one per shutter motor | about 13 (plan: 14 outlets, but 2 not 3 at the Living-room terrace door; count on site) | shutters | 9 decided (Zel, 2026-12-01) |
| 10 | ~~new smart shutter motors~~ | 0 | – | 9 decided: modules, no new motors |
| 11 | Smart ceiling lamps or smart E27 bulbs, 2700–3000 K | 7 (Living room 3, Master bedroom 1, Kid room 2, Guest room 1) | room ceiling lights | – |
| 12 | Plain dimmable GU10 bulbs (LEDARE / SOLHETTA) + 2 Shelly Dimmer Gen3 (Hall + Corridor; Technical room) | 13 bulbs, 2 dimmers | ceiling spots | 12 B |
| 13 | Plain dimmable GU10 bulbs (LEDARE / SOLHETTA, 2700 K) | 18 (up/down: masbed-wall-light-1, tech-wall-light-1, guest-wall-light-2, kid-wall-light-2, -3 × 2; bedside Philips Wyatt: masbed-wall-light-2, -3 × 2; reading, NYMÅNE up/down: guest-wall-light-1, kid-wall-light-1 × 2; Zel, 2026-12-04) | wall lights | 12 B |
| 14 | Shelly Dimmer Gen3, one per wall light | 9 | wall lights | 12 B |
| 7b | VIMAR Neve Up 09066 (two push-buttons, 1 module) + 1 socket 09203 (south) | 2 + 1 | bed pairs | Zel, 2026-12-02 |
| 15 | ~~boxes at the beds~~ | 0 | the bed pairs go in the existing socket boxes; no Kid and Guest bed buttons | Zel, 2026-12-02 |
| 16 | Wi-Fi or Matter LED controllers for 24 V strips (proposal: Shelly Plus RGBW PM), with power supplies | 5 (living-led-strip-2; corridor-led-strip-1; hall-led-strip-1; masbed-led-strip-1; kid-led-strip-1); living-led-strip-1 is on row 17 | strips and profiles | – |
| 17 | Shelly Plus RGBW PM (24 V dimmer, 4 outputs) + 24 V power supply | 4 Shelly: TV shelf (living-led-strip-1, living-shelf-light-1, -2, living-picture-light-1), living-picture-light-2, -3, hall-picture-light-1; 3 power supplies 20 W in flush boxes (the TV shelf uses the strip's 60 W) | picture lights, TV shelf | – (Zel, 2026-12-01) |
| 18 | ~~smart bulb for living-table-lamp-1~~ | 0 | lamp removed | Zel, 2026-12-02 |
| 19 | Shelly 1PM Mini Gen4 for the closet lights | 2 (Master bedroom wardrobe, tech-cable-end-1) | "all off" reaches them | – |
| 20 | Shelly Dimmer Gen3 (or a plain relay if the lamps are not dimmable) for terrace-wall-light-1, -2 | 1 | Terrace | 12 B |
| 21 | Outdoor light sensor by a window, Matter or Wi-Fi if possible (mains or AA/AAA; model to choose) | 1 | scenes follow outdoor light | – |
| 22 | Blue 1.5 mm² wire (P/F) to pull a neutral into the switch boxes | about 30 m | modules | [8] |
| 23 | IKEA MÖRKRÄDD LED night light with light sensor (plug-in, not smart, not in "all off") | 2 | in living-socket-1 and hall-socket-1 | – |
| 24 | Double socket for the night lights: VIMAR Neve Up, 2 universal sockets in a bigger box (electrician) | 2 | living-socket-1 (replaces the single one), hall-socket-1 (new) | – |
| 25 | Paulmann Xana 95575 picture light, 24 V | 6 (living-picture-light-1, hall-picture-light-1: 1 each; living-picture-light-2, -3: 2 each) | picture lights | – (Zel, 2026-12-01) |
| 26 | Shelly Wall Display X2i + its flush wall box (living-display-1, east of living-switch-1, 230 V from living-socket-1) | 1 | the only display | – (Zel, 2026-12-01) |
| 27 | Shelly Presence Gen4 (USB-C 5 V 1 A) + short USB-C to USB-C cable | 8 (living-, hall-, masbed-, masbath-, guesbath-, tech-, kid-, guest-presence-1) | presence for shutters, scenes and the bathroom fans, with the phones; Rule A in the bedrooms | Zel, 2026-12-01; model 2026-12-03 |
| 27a | USB-C outlet VIMAR Neve Up 09292.C (5 V 1.5 A, 1 module) + small flush box (round Ø60) with 2M frame 09603.1, blank 09041 and plate 09662.01 | 8 (6 if both bathroom socket boxes have a free module) | power for the presence sensors | Zel, 2026-12-03 |
| 27b | 45° wedge for living-presence-1 (Shellyparts.de corner adapter, white; or Shelly's printed angle stand) | 1 | Living room sensor turned to the sofa | Zel, 2026-12-03 |
| 28 | Shelly 1PM Mini Gen4 | 3 (2 bathroom fans, balcony-wall-light-1) | fans, Balcony lantern | – (Zel, 2026-12-01) |
| 29 | ~~humidity sensors~~ | 0 | the fans use the presence sensors (row 27) | Zel, 2026-12-02 |
| 30 | Shelly Flood Gen4 (water leak sensor; 4 × AA; Wi-Fi, Zigbee or Matter) | 1 (Technical room) | leak alarm | Zel, 2026-12-02; model 2026-12-03 |
| – | Later, not in the first offer (Zel, 2026-12-03): Daikin AC × 2, TV and DIRIGERA integration | – | – | – |
| – | Already owned: DIRIGERA, PILSKOTT pendant and floor lamp (living-pendant-1, living-floor-lamp-2; two more floor lamps are spare) | – | – | – |

History of these decisions (v23 → v24 → v25 changes, lux figures): `journal.md`.
