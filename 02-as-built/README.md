# 02-as-built: the flat today

[Flat](../README.md) › As built · [photos](photos/)

The real, finished flat: what Zel's site photos and measurements show. **This is the top source:** when files disagree, this wins (then [`01-building`](../01-building/README.md), then old files). Change a fact only with a new photo or Zel's word, and name the source (photo number or date).

## Shell (confirmed by Zel)
- **Ceiling** 280. **Windows** 170 high, 90 sill.
- **Hall → living:** door 82×210 (2026-11-25), hinged on the south jamb, opens into the living room.
- **Door hinges:** Guest bathroom door hinged west, opens clockwise inwards, floor stop before the WC; front door floor stop off the mirror. Other hinges are Claude's choice (latch side at the switch) until Zel says otherwise.
- **Guest bathroom:** door in the north wall from the hall, 70 wide (both plans wrong); WC west, basin east, bath across the south.
- **Guest bathroom and Master bathroom:** beige stone-look tiles floor to ceiling.
- **Master bedroom north opening:** 300×245 three-panel window, 15 sill; only the west panel opens to the balcony, hinge west (IMG_1956, 2026-11-26).
- **Kid room:** east door 80×240 on a 20 threshold; south double door 160×250 on a 10 sill, only the west leaf opens (inwards, hinge west) (IMG_1962, 2026-11-26).
- **Technical room terrace door** 80×240 on a 20 threshold. **Living → terrace door** 300×240, two panels (plan: three).
- **Terrace and balcony floor** +16 above inside. **Balcony parapet** 100. **Terrace railing** 60 upstand + glass = 117; the glass is on the terrace side of the upstand, fixed with round steel holders ("standoffs"), and passes in front of its top (IMG_2027, IMG_2028; Zel, 2026-12-12).
- **Balcony furniture:** normal-height table and chairs, no bar furniture.

## Walls
What a wall is made of decides the work: a cable goes through the hollow of a drywall ("knauf") wall, a concrete ("beton") wall must be cut.
- **The rule (architect's plan, [`Architect-plan.png`](../01-building/Architect-plan.png)):** a thick hatched wall is concrete, a thin plain wall is drywall. In this flat that means: a wall with another room of the flat behind it is drywall; an outside wall (also to the Terrace, the Balcony and the neighbours) is concrete.
- **The room pages** ([`05-works/rooms/`](../05-works/rooms/)) work this out from the model for every stretch of every wall.
- **A wall checked on site** goes in the table below and wins over the rule. "Wall" is the heading on the room page, for example `North wall`.

| Room | Wall | Material | Other side | How we know |
|---|---|---|---|---|
| Master bathroom | North wall | concrete | Balcony | Zel, 2026-12-04 (an older list said drywall) |

## Electrics as built
- **Ceiling points** from the photos, not the plan count: Hall 5 spots (hall-spot-1…5), Corridor 2 (corridor-spot-1, 2), Technical room 6 (tech-spot-1…6), Kid room 2 (kid-ceiling-light-1, 2), Living room 2 (living-ceiling-light-2, 3) + dining; the third point read from the photos is a junction box with a round plastic cover, not a lamp (Zel, 2026-12-07). Positions confirmed by Zel. The recessed spots take GU10 bulbs (Zel, 2026-12-18).
- **Dining point** (Zel measured 2026-11-30): 295 from the west wall (kitchen side), 232 from the north wall, 238 from the south wall. In the model as `living-pendant-1 – as built: dining ceiling outlet`. It is about 60 off the model's living-pendant-1 (which hangs over the table centre), over the table's north edge. Mapa III p. 56 shows the same point, with its table centred on it. Fix: open (`OPEN-DECISIONS.md`).
- **Video intercom** (living-intercom-1): Living room south wall, 152 high, 163 from the west corner by the hall door (2026-11-26).
- **Fuse and network boxes:** Hall south wall, west of the guest bathroom door (IMG_1958, IMG_2019; 2026-11-19). Board +RS2 and circuits: [smart home, Circuits](../05-works/smart-home.md#circuits).
- **Switches:** no cover plates yet. Range **VIMAR Neve Up** (white rockers on black carriers, IMG_2541; hall-switch-3 looks the same, IMG_1958): Italian modular boxes (2, 3 or 4 modules; the square ones, e.g. hall-switch-3 with 2 rockers, IMG_2475, look like 2 modules). living-switch-1 is a 4-module oval box with 4 rockers (IMG_2540, IMG_2541).
- **Box depths** (Zel, 2026-11-30; tape in the box, read off oblique photos, ±1 cm; Zel to correct): living-switch-3 about 6 (IMG_2534), living-switch-2 about 7 (IMG_2535), living-socket-6 about 8 (IMG_2536), living-switch-1 about 5–6 (IMG_2540). Zel (2026-11-30): the living-switch-1 box is too small for the Shelly modules. With VIMAR push-buttons it stays as it is (Zel, 2026-12-07): [`boxes.md`](../05-works/boxes.md).
- **Wires seen in the boxes:** living-switch-1 shows blue and green-yellow next to brown (IMG_2540): a neutral is likely there (confirm with a tester). The shutter switches: living-switch-3 shows brown, blue and green-yellow (IMG_2534); living-switch-2 brown, black, grey and green-yellow (IMG_2535).
- **No neutral in the shutter switch boxes** (Zel, voltmeter, 2026-12-06). A shutter switch has phase in, up and down. So the blue wire in living-switch-3 is a direction wire, not a neutral. Which boxes were measured is not noted; Zel expects the same in all eight.
- **How the wires run** (the electrician, said to Zel, 2026-12-06; there is no drawing of what was built): nothing runs in the floor, because of the floor heating. In each room one line crosses the ceiling from ceiling box to ceiling box. From a ceiling box a line goes straight down the wall to the nearest switch box or socket. Not measured: find the wire with a detector before drilling above a box.
- **Sockets:** VIMAR universal sockets (Schuko + Italian pins), e.g. living-socket-1, single (IMG_2537).
- **Hall north wall (Master bedroom south wall)** is drywall on metal studs: cut edge at a door jamb (IMG_2538). No socket in the Corridor or at the T (IMG_2539); the Hall has one by the front door (hall-socket-2, IMG_2474).
- **living-switch-1** (Zel on site, 2026-12-07, IMG_2605): its 4 rockers switch the kitchen lamp (living-ceiling-light-3), the dining lamp, the sofa lamp (living-ceiling-light-2), and the ceiling spots of the Hall and Corridor. Where else the spots are switched: not noted yet.
- **masbed-switch-1** (Zel on site, 2026-12-07): a 3-module box with three switches: two shutter switches (the balcony door has 2 shutters, not 3) and the switch of the Balcony lantern.
- **Shutter switches** (Zel, 2026-12-07): they stay where they are pressed; they do not spring back.
- **10 shutters** (Zel, from memory, 2026-12-07): Living room 4 (north window, east window, 2 at the terrace door), Master bedroom 2, Technical room 1, Kid room 2, Guest room 1. The electrical plan shows 14 shutter outlets.
- **Modules counted** (Zel on site, 2026-12-07, IMG_2593–IMG_2614): oval boxes living-switch-1 (4), living-switch-2 (4: a rocker and two shutter switches), masbed-switch-1 (3); square boxes with 2 modules hall-switch-1, hall-switch-2, hall-switch-3, living-switch-3, tech-switch-1, tech-socket-1. The other switch boxes are not counted yet.
- **Second rockers:** tech-switch-1 has two, the lights and (right) the fan; an existing wire runs straight up from the box (IMG_2614). living-switch-3 has a shutter switch and a VIMAR blank cover (IMG_2610).
- **Technical room ceiling** about 260 (Zel, 2026-12-07); the model has 280 everywhere.
- **Heat pump** (Zel, 2026-12-08, from the [shop page](https://www.ri-klima.hr/dizalice-topline/daikin-dizalice-topline/daikin-altherma-3-ptv-8-kw-dizalica-topline)): Daikin Altherma 3 with a built-in hot-water tank, 8 kW. It heats the rooms and the water; it does not cool. One phase, 230 V. Outdoor unit ERGA08EVH7. Indoor unit, in the Technical room: 59.5 wide, 62.5 deep, 185 high, 101 kg. The shop page calls the indoor unit EHVH04S18E6V, a 4 kW code for an 8 kW set: read the nameplate. The model draws it 60 × 65 × 180.
- **Bed sides (IMG_2467, IMG_2468):** masbed-socket-1 (north) is a 3-module box with one rocker and one Schuko socket; masbed-socket-2 (south) is a round box with one Schuko socket only: 2 modules, 6 deep (Zel, 2026-12-17, [photo](photos/Master-bedroom/2026-12-17-masbed-socket-2.jpg)).
- **The bedside rocker in masbed-socket-1** switches the Master bedroom ceiling lamp. It is a two-way switch ("izmjenični prekidač") with masbed-switch-2 by the door (Zel and the electrician, 2026-12-17).
- **Fuse board +RS2, opened** (Zel, 2026-12-17, [photo](photos/Other/2026-12-17-fuse-board.jpg)): Schrack, 3 rails of 14 modules. One phase: main breaker C50/1. Rail 1: a Schneider 20 A part (not read), the surge protector K0 (Schrack ECOTEC T2+T3), a 40 A contactor (Schrack BZ326442ME; what it switches: ask the electrician). Rail 2: safety switch ("FID sklopka") 63 A, 30 mA, then F1–F4 B10, F5 C16, F6 C20, F7 C25, F8 C10. Rail 3: safety switch Q2 63 A, 30 mA, then F11 B25, F12–F19 B16, and one more breaker with no label. **Free rail:** rail 1 about 3 modules between K0 and the contactor and about 4 right of it; rail 2 about 2; rail 3 about 1.
- **Network box** (Zel, 2026-12-17, [photo](photos/Other/2026-12-17-network-box.jpg)): a patch panel with 6 network sockets in use and about 6 free places; two perforated plates for a router or the operator's box; a double socket at the bottom.
- **Thermostats:** brand **Idealterm**, a touch screen with a weekly program (living-thermostat-1, Zel, 2026-12-17, [photo](photos/Living-room/2026-12-17-living-thermostat-1.jpg)). Model and wires: on the back, not photographed yet.
- **Floor-heating manifold** ("razdjelnik"): Technical room, south wall, low, behind a white door (Zel, 2026-12-17, [photo](photos/Technical-room/2026-12-17-manifold-south-wall.jpg)). 11 loops, each with a flow meter and an electric valve head ("aktuator"); on the right a black PE-LINE wiring centre with numbered outputs ([photo](photos/Technical-room/2026-12-17-manifold.jpg)).
- **A shutter switch, out of its box** (Zel, 2026-12-17, photos: [back](photos/Other/2026-12-17-shutter-switch-back.jpg), [carrier](photos/Other/2026-12-17-shutter-switch-carrier.jpg), [terminals](photos/Other/2026-12-17-shutter-switch-terminals.jpg)): **no product code on it**, only "10AX 250V~, Made in Tunisia". One module on a 2-module carrier beside a blank cover, wires blue, brown, green-yellow: most likely living-switch-3. It does not matter: all 10 are replaced by VIMAR 09062 ([boxes](../05-works/boxes.md)).

## Zel's lamps and preferences
Other decisions (Blender as the light tool, PILSKOTT lamps, picture lights, closet-light feeds) are in [`07-blender`](../07-blender/README.md), [`05-works/lights.md`](../05-works/lights.md) and [`03-design`](../03-design/README.md).
- **GU10 lamp:** IKEA LEDARE LED1931R5, 4.1 W, 345 lm, 2700 K, 36°, 600 cd, dimmable; no narrow-beam variant. Modelled as a narrow core plus wide spill (half the light outside the 36° cone), matching Zel's "wide beam" (photo, 2026-11-19). This is the bulb Zel owns; the one to buy is the SOLHETTA (same light, 2.5 W): [`products.md`](../06-shopping/products.md).
- **Wall-light style in Zel's current flat:** up/down cylinders (black; white in Sara's room there), wider shielded up/down lights at the bed, LED pucks under the TV shelf, an LED bar under the kitchen wall cabinets.

## Wall points from the site photos (2026-11-25)
From photos IMG_2455–2488, scaled from door and window openings: ±15 along the wall, heights ±10 unless marked. Distance from the named corner. Each item carries its code; in the model they are the "– as built:" items (group "AS BUILT", red dots). Items without a code (pipes, ducts, AC) are not electrical points.

| Room, wall | Item (code), height |
|---|---|
| Living room, south wall | video intercom (living-intercom-1) 152, thermostat (living-thermostat-1) 142, switch (living-switch-1) 111, socket (living-socket-1) 42: 163–177 from the west corner by the hall door · switch (living-switch-2; 2 shutters, 2 switches: Zel 2026-12-02) 111, 29 west of the terrace door · socket (living-socket-2) 44, 101 from the east wall · AC unit 228–261 |
| Living room, north wall | socket (living-socket-3) 47, 39 from the NW corner · switch (living-switch-3) 110, 28 east of the window · 2 sockets (living-socket-4, living-socket-5) 43 behind the TV unit (87 and 118 from the NE corner) · kitchen exhaust duct under the ceiling, 50 from the NW corner |
| Living room, east wall | switch (living-switch-4) 109 and socket (living-socket-6) 35, 301 from the north wall (30 south of the window) |
| Living room (kitchen), west wall | sockets: living-socket-7 119 (73 from the north wall), living-socket-8 58 (159), living-socket-9 57 (320, fridge) · sink water connections 48 (184) · a round white cover high up near the NW corner, not measured (IMG_2608, IMG_2609) |
| Hall | north wall: switch (hall-switch-1) 110, 10 east of the master bedroom door · west wall, north of the front door (handle side; Zel 2026-12-02, IMG_2474): switch (hall-switch-2) 107 (bottom of the box 103, its edge 9 from the door frame: IMG_2593, 2026-12-07), socket (hall-socket-2) ~37, both about 12 from the door opening · south wall: switch with 2 rockers (hall-switch-3) 100, 18 west of the Guest bathroom door (its edge 14 from the opening, bottom 96: IMG_2595, 2026-12-07): the Guest bathroom light and fan (Zel 2026-12-02) |
| Master bedroom | east wall: switch (masbed-switch-1) 109 (14 from the north wall), sockets masbed-socket-1 62 (50) and masbed-socket-2 60 (263) · south wall, between door and shaft: thermostat (masbed-thermostat-1) 140, switch (masbed-switch-2) 110, socket (masbed-socket-3) 30 · west wall: switch (masbed-switch-3: light and fan, Zel 2026-12-02) 110, 13 south of the Master bathroom door; double socket (masbed-socket-4) 39, 57 south of the door |
| Master bathroom | north wall: mirror-light outlet (masbath-mirror-light-1) 200, 54 from the west wall (above the west basin) · east wall, between corner and door: hair-dryer socket with a white flap (masbath-socket-1; Zel 2026-12-02, IMG_2472) and thermostat (masbath-thermostat-1) (~120–130, ±20) |
| Guest bathroom | north wall, west of the door: thermostat (guesbath-thermostat-1) 140 · east wall: hair-dryer socket with a white flap (guesbath-socket-1; Zel 2026-12-02, IMG_2477) ~130, 36 north of the basin centre · round white cover over the basin: mirror outlet (guesbath-mirror-light-1; IMG_2477, IMG_2604: about 10 further south than first drawn, read from the photo, not measured) |
| Technical room | west wall, north of the door: switch (tech-switch-1) 110, round cover 150 (covered outlet or planned floor-heating control) · north wall: tap 88, drain 36, sockets 100 at 126 (tech-socket-1) and 187 (tech-socket-2) from the west wall · south wall: floor-heating manifold box 90×55, west end, 5–60 high; shutter switch (tech-switch-2) ~105, about 15 from the terrace-door corner (±15; IMG_2031, Zel 2026-12-02) |
| Guest room | south wall: switch (guest-switch-1) 105, 27 west of the window (Zel 2026-12-02, IMG_2460, IMG_1963) · east wall: double socket (guest-socket-1) 40 under the desk (62 from the south wall) · face west of the door: thermostat (guest-thermostat-1) 140, switch (guest-switch-2) 110, socket (guest-socket-2) 30 · west wall: socket (guest-socket-3) 30 near the north end |
| Kid room | west wall, just south of the door: thermostat (kid-thermostat-1) 139, switch (kid-switch-1) 110, socket (kid-socket-1) 39 · north wall: socket (kid-socket-2) 30, 110 from the west wall · east wall: switch (kid-switch-2, two narrow ones: shutter up/down and terrace light on/off; Zel 2026-12-02) ~100 (15 south of the terrace door), double socket (kid-socket-3) 40 under the desk · south wall: switch (kid-switch-3) 110 west of the double door |

## This folder
- **Photos:** `photos/<room>/`, one folder per room. Many show a tape measure. New photos go in as they are (the GPS may stay; Zel, 2026-11-30). Check that a photo shows no faces and no readable papers; hands are fine (Zel, 2026-12-17).
- **To read a photo:** make a small copy in the session scratchpad (`magick in.jpeg -auto-orient -resize 1200x1200 out.jpg`).
- [`journal.md`](journal.md): why things are as they are (decisions, facts checked once).
