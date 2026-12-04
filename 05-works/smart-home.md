# Hrnetička smart home: decisions, open points, rooms, devices

**Version:** v44 (2026-12-04)

Zel's decisions of 2026-11-29 and 2026-12-01 (control scheme). The consultants read this page and the [room pages](README.md). Codes are `room-what-number` ([`AGENTS.md`](../AGENTS.md)). Positions are in the model (`04-model/Hrneticka.sh3d`); the room pages draw them. "Plan" = electrical project `Mapa III_Elektrotehnički projekt.pdf` (private; see `01-building`), p. 56 (flat plan, circuit number at every point) and p. 62 (board +RS2).

## 1 Decisions (Zel, 2026-11-29; control scheme 2026-12-01)

**Hub (Zel, 2026-12-02):** a Home Assistant Green in the **Technical room** (tech-hub-1; the drywalls around it let the signal through) controls the whole flat. Everything can also be controlled from a phone or a phone voice assistant.

**Radios (Zel, 2026-12-02):** control over **Matter and Wi-Fi** is preferred. A Zigbee USB stick on the Home Assistant Green is only a backup.

**Who does what (Zel, 2026-12-02):** the consultants offer the smart-home devices and the Home Assistant setup, make the layout for the electrician, and check and update the shopping list; Zel's electrician implements the layout (all wiring and boxes); Zel buys all lamps and bulbs.

**Lights**
- Every light is smart: either a smart lamp, driver or bulb on constant power, or a plain lamp switched or dimmed by a smart module.
- The current ceiling lights in the rooms are replaced with smart lights.
- New wall lights are fed from the nearest socket circuit. No new cables from the board (that would mean cutting the concrete ceiling).

**Switches (Zel, 2026-12-01): few buttons, the same idea everywhere.** Each room group has an up/down switch by the door. **Up** = the next, brighter scene of that group; **down** = the next, darker scene, and after the first scene, off. Anyone can use it without knowing which button does what. Up at the last step does nothing. Hold up = brighter, hold down = darker (Zel, 2026-12-02). The ambient scene follows outdoor brightness (light sensor).
- Hardware: **Shelly's own wired wall switches**: Shelly Wall Switch 2 (two buttons: up, down), [Shelly Wall Switch 4](https://www.shelly.com/products/shelly-wall-switch-with-4-buttons-white) (four buttons) and Shelly Wall Switch 1 (one button), with a Shelly module behind ([`boxes.md`](boxes.md)). Each front is 70×70 mm and needs a **Shelly frame**, sold separately: 1-gang, or 2-gang where a box takes two fronts (Zel, 2026-12-03; per box in section 4). The boxes are Italian (VIMAR Neve Up, 2–4 modules) or round: whether a front fits each box is drawn on the room pages and checked on site (`OPEN-DECISIONS.md` item 15).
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

## 4 Room by room
What each switch does, what sits behind it, which lights are on at each step, and what is bought: no longer written here.
- **Per room, with drawings:** [Living room](rooms/living.gen.md) · [Hall](rooms/hall.gen.md) · [Corridor](rooms/corridor.gen.md) · [Master bedroom](rooms/masbed.gen.md) · [Master bathroom](rooms/masbath.gen.md) · [Guest bathroom](rooms/guesbath.gen.md) · [Technical room](rooms/tech.gen.md) · [Kid room](rooms/kid.gen.md) · [Guest room](rooms/guest.gen.md) · [Terrace](rooms/terrace.gen.md) · [Balcony](rooms/balcony.gen.md)
- **The tables behind the pages:** [`boxes.md`](boxes.md) (switches, sockets, sensors, the display: front, module behind, frame) and [`lights.md`](lights.md) (every light: product, level per step, dimmer, feed).
- **Devices to buy, counted from those tables:** [`06-shopping/shopping-list.gen.md`](../06-shopping/shopping-list.gen.md).
- **How to read a step:** ▲ goes one step brighter, ▼ one step back, below step 1 is off. "sensor" = the level follows the daylight (tuned in Home Assistant). Percentages are starting values.
- **A switch only reports a press** to Home Assistant, which sets the lights. So the circuit behind a switch stays live (open points 6 and 8).

History of these decisions: [`journal.md`](journal.md).
