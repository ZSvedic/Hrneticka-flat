# Hrnetička smart home: decisions, open points, room table, devices

Zel's decisions of 2026-11-29 (model v24; v25 changes are marked). Electrician files (Croatian): `Hrneticka-elektricar-v25.md/.pdf` in this folder (point codes such as DA, MS, R1 and 16 come from there). Positions in cm; "plan" = electrical project `Mapa III_Elektrotehnički projekt.pdf` (Drive, Building-docs; see `01-building`), p. 56 (flat plan with a circuit number at every point) and p. 62 (board +RS2).

## 1 Decisions (Zel, 2026-11-29)

**Hub**
- A Home Assistant Green in the corridor controls the whole flat.
- Devices connect over Zigbee, Matter or Wi-Fi, mixed as needed.

**Lights**
- Every light in the flat is smart (Zigbee, Matter or Wi-Fi). Here "smart" means one of two things: a smart lamp, driver or bulb on constant power, or a plain lamp switched or dimmed by a smart module.
- The current ceiling lights in the rooms are replaced with smart lights.
- New wall lights are fed from the nearest socket circuit. No new cables from the distribution board to the wall lights, because that would mean cutting through the concrete ceiling.

**Switches, in order of preference**
1. A Shelly module behind the existing wall switch, if the wall box is deep enough.
2. If the box is only 40 mm deep: a Shelly model that fits 40 mm, or another brand that does.
3. If neither fits: battery remotes that take a single AA battery. Not CR2032, which needs replacing too often.

**Scene control, the same in every room**
- Each room has one up button and one down button.
- Up steps to a brighter scene: off → S1 ambient → S2 more light → S3 everything at maximum.
- Down steps back the same way, ending at off.
- Holding a button dims.
- Scenes can vary with outdoor brightness, measured by a light sensor.

**Master switch**
- One switch in the exit corridor turns off every light in the flat, including the kitchen light bar and the closet light bars.
- If that turns out not to be possible, it only turns off the lights wired to it.

**Shutters**
- The existing electric shutters become smart.

**Desk lights (Zel, same day; built in v24)**
- Sara: back to two wall lights left and right of the desk, as in v15–v17 (16 north, 17 south, 45 cm either side of the desk centre, 175 high, LEDARE 36°). Her other lights stay.
- Guest room: only the wall light left (north) of the desk, as in v15–v21 (13, 62 north of the desk centre, 175 high, LEDARE 36°). The one right (south) of the desk (old 14) does not come back.
- v25 (Zel, same day): guest-room 13 moves to y 1166, halfway between the open door leaf and the desk; the sofa-bed light 12 moves straight across (west wall, y 1166, 175). Bathroom mirrors become square 70×70 mirrors with an LED border and count as **ambient** (S1); the basins become oval vessel basins on black floating vanities (ensuite 2 basins, guest bathroom 1).

**How the places are read here:** "the corridor" = the corridor to the rooms (central, x 435–537); "the exit corridor" = the entrance hall by the front door.

## 2 Known facts

- The flat is finished; the wiring is as built.
- Plan, technical text p. 22: switches and sockets flush-mounted in brick or concrete walls; single conductors (P/F) in plastic conduits (NYM-J cable in bathrooms); lighting circuits 1.5 mm², sockets 2.5 mm²; switches at 1.2 m; rooms have ordinary and two-gang (serijski) switches, the hallway two-way (izmjenični) switches.
- The plan gives no wall-box depth and shows no master switch. **Depth is taken as 40 mm until Zel measures one.**
- Zel owns an IKEA DIRIGERA hub and IKEA Zigbee lights, including the PILSKOTT lamps (dining pendant, floor lamps).
- **Board +RS2** (hall south wall, beside the HD weak-current box). Circuits from p. 62, room assignment from the numbers on p. 56:

| Circuit | Breaker | Feeds (plan) | Used here for |
|---|---|---|---|
| F1 | B10 | lighting living room + kitchen; plan also shows the laundry ceiling, the terrace lamps and the living-room shutter outlets on it | ceiling lights, shutters (living) |
| F2 | B10 | lighting hall + rooms; shutter outlets in bedroom, laundry, Sara, guest room | ceiling lights, shutters (rooms) |
| F3 | B10 | bathroom lighting + fans | bathroom ceiling lights, mirrors M1, M1b, M2 |
| F14 | B16 | kitchen worktop sockets | kitchen bar K |
| F15 | B16 | living-room sockets | wall lights 5, 7a (+ pucks 6, 7), 8, 9 |
| F16 | B16 | room sockets: Sara, guest room | 10, 11, 12, 13, 15, 16, 17, 21, hub |
| F17 | B16 | room sockets: master bedroom | 1, 2, 3, 18, 19, 20, L4 |
| F18 | B16 | washing machine | closet light T (small load) |

Circuit numbers come from the plan. Check each one with a tester before connecting.

- **Shutters on the plan:** 14 shutter outlets ("R") and up/down shutter switches at 8 places. Seven of those places match as-built switches in the site photos (R1–R7 in the electrician list). The eighth is at the laundry terrace door, on the plan only. Count the real shutters on site.
- **Device facts checked on the web (2026-11-29):**
  - Shelly 1 Mini / 1PM Mini Gen4: 29×34×16 mm.
  - Shelly 2PM Gen4: 37×42×16 mm; two channels or one shutter.
  - Shelly Dimmer Gen4: 38.5×43.5×17 mm; works without neutral, but needs a bypass under 20 W without one.
  - Shelly i4 Gen4: four inputs, no relay; size not published in the sources found.
  - Shelly Gen4 runs Matter (default) or Zigbee, one at a time, plus Wi-Fi.
  - Home Assistant Green: Ethernet, 2× USB, no Zigbee or Thread radio.
  - Home Assistant Connect ZBT-2: Zigbee **or** Thread, one at a time.
  - IKEA remotes: RODRET 1× AAA; SOMRIG 1× AAA; STYRBAR and BILRESA 2× AAA.
  - **No remote with one AA battery was found** (see open point 9).

## 3 Open points (not decided)

1. **Wall-box depth:** to be measured. It decides between switch options 1, 2 and 3.
2. **Power to smart lights:** a smart light needs constant power, so a wall switch must not cut it and a dimmer module must not sit in front of it. Each switch position in section 4 says whether its module only reports button presses or also switches a plain lamp.
3. **Master switch wiring:** it probably cuts power to the ceiling-light circuits. If so, smart ceiling lights lose power and drop off the network each time it is used. The alternative is to bridge it and put a button there that sends "all off". To be checked on site. Proposed place: the existing hall switch box under the distribution board (MS, 220 from the front door), the exit end of the two-way hall switch pair.
4. **Neutral wire at the switch boxes:** unknown; the project does not say (checked 2026-11-29). Mapa III, p. 22: single P conductors in plastic conduits (NYM-J cable in the bathrooms); the neutral and the protective conductor run "to every consumer", i.e. to the light points; switches at 1.2 m, ordinary and two-gang in the rooms, two-way in the hall. The plan (p. 56) shows only switch symbols, no conductor counts. Usual practice here: the switch box gets only the phase and the switched wire(s), the neutral stays in the junction or ceiling box. Most Shelly modules (1 Mini, 1PM Mini, 2PM, i4) need a neutral. No-neutral types (Shelly Dimmer Gen4; Shelly 1L/2L type) draw their power through the lamp: they need a minimum load or a bypass and do not suit smart bulbs. Check on site: power off, open one switch box per room: two wires (one for a two-gang: three) and no blue wire = no neutral. Because the wires are single conductors in conduits, a blue 1.5 mm² neutral can usually be pulled from the nearest junction box into the switch box (device row 22).
5. **Shutters:** replace the motors, or put a smart module behind each existing shutter switch.
6. **Radios for the Home Assistant Green:** it has none built in. Either add Zigbee and Thread dongles, or keep the DIRIGERA as a bridge. Found 2026-11-29: IKEA's current smart range (KAJPLATS, BILRESA, MYGGSPRAY, DUBBELKISEL) is Matter over Thread. Proposal in `06-shopping/shopping-list.md`: the DIRIGERA for the IKEA parts, one ZBT-2 as Zigbee radio for the rest.
7. **Corridor position of the Home Assistant Green:** needs a socket and a network cable to the router, and should sit centrally for radio range. Options to choose from:
   - **A:** in the corridor shelf niche above the top shelf (HUB in the electrician list; same feed as niche light 11; CAT6 from the HD box, about 6 m);
   - **B:** in or beside the HD box on the hall south wall (network already there, less central);
   - **C:** another corridor wall with a new socket and data point.
8. **New (conflict with 2026-11-28): how the wall lights become smart.** The v22 plan had plain LEDARE bulbs behind four wired in-wall dimmers (DA–DD) at the room doors, with the bed buttons wired to them. Wall lights fed from sockets are no longer wired to the door boxes. Options:
   - **A:** smart GU10 bulbs in every wall light (2700 K, CRI ≥ 90 still to be found in a smart bulb), with the door modules sending button presses only;
   - **B:** plain LEDARE bulbs, with a small module (for example Shelly Dimmer Gen4) at each wall light or its feeding socket.

   The bed buttons TB1, TB2, TC and TD follow this choice. With B they are wired to the module of their light; with A they need an input module or become battery remotes. The same choice applies to the hall, corridor and laundry ceiling spots (13 GU10): smart bulbs, or plain bulbs behind one dimmer module per switch.
9. **New: no single-AA remote exists in the sources searched.** For switch option 3, choose among:
   - **A:** IKEA RODRET (1× AAA, rechargeable LADDA);
   - **B:** battery-free kinetic switches (EnOcean or Zigbee Green Power, for example Friends of Hue);
   - **C:** keep looking.
10. **New (v25): feed of the second ensuite mirror (M1b).** The existing mirror outlet M1 (x 95, 200) sits behind the west mirror; the east mirror (x 137–207) needs its own feed. The tiles go floor to ceiling. Options:
   - **A:** short chase from M1 to M1b at about 200 high (tiles cut and replaced behind the mirrors, 10 cm visible between them);
   - **B:** one driver behind the west mirror, thin low-voltage cable to the east mirror hidden in a joint or behind a back panel joining both mirrors;
   - **C:** go back to one wide mirror over both basins.

## 4 Switch positions and modules

All boxes exist (as-built switch positions from the site photos). "Buttons" = momentary up/down buttons replacing the rocker. Depth (1), neutral (4) and constant power (2) apply to every row.

| Code | Place | Circuit | Buttons | Module and mode | Controls |
|---|---|---|---|---|---|
| DA | living S wall by the hall door, 111 | F1 | up, down | buttons only (outputs bridged, constant power); the terrace lamps keep a button of their own here | living + kitchen + dining scenes |
| R1–R3 | living N (by the window), E (by the window), S (by the terrace door) | F1 | shutter up/down | shutter module per shutter, or new motors (5) | living shutters |
| MS | hall S wall under the board, 100 | F2 | all off + hall up, down | buttons only; master "all off" (3) | whole flat; hall + corridor scenes |
| HB | hall N wall by the bedroom door, 110 | F2 | up, down | buttons only (other end of the two-way pair) | hall + corridor scenes |
| DB | bedroom S wall by the door, 110 | F2 | up, down | buttons only | bedroom scenes |
| R4 | bedroom E wall, NE corner, 109 | F2 | shutter up/down | shutter module(s) (5) | bedroom window (plan: 3 shutters) |
| TB1, TB2 | bedroom, at each bed side, 80 | from 2, 3 | one button each | input of the module of light 2 / 3 (8) | own bedside light on/off, hold dims |
| KU1 | bedroom W wall south of the ensuite door, 110 | F3 | up, down | **switches plain lamps**: ensuite ceiling (IP44) + mirrors M1 and M1b, two channels | ensuite scenes |
| KU2 | bathroom E wall north of the basin, 130 | F3 | up, down | **switches plain lamps**: ceiling + mirror M2, two channels | bathroom scenes |
| S10 | laundry W wall by the door, 110 | F1 | up, down | buttons only (smart ceiling spots and wall light 10) or dimmer for plain spots (8) | laundry scenes |
| DC | Sara W wall by the door, 110 | F2 | up, down | buttons only | Sara scenes |
| R5, R6 | Sara E wall by the terrace door, 100; S wall west of the double door, 110 | F2 | shutter up/down | shutter modules (5) | Sara's two terrace doors |
| TC | Sara W wall under light 15, 80 | from 15 | one button | input of the module of light 15 (8) | reading light |
| DD | guest room, face west of the door, 110 | F2 | up, down | buttons only | guest-room scenes |
| R7 | guest room S wall east of the window, 105 | F2 | shutter up/down | shutter module (5) | guest-room window |
| TD | guest room W wall under light 12, 80 | from 12 | one button | input of the module of light 12 (8) | reading light |
| (R8) | laundry E wall by the terrace door (plan only) | F2 | shutter up/down | shutter module (5) | laundry door; check on site |

"Buttons only" positions control smart lights, so the light circuit behind them must stay live. The PILSKOTT pendant and the floor lamps likewise need their ceiling point and sockets always on.

## 5 Rooms: lights, feed, protocol, control, scenes

Protocol:
- "Zigbee" = IKEA or other Zigbee lamp via DIRIGERA or a Zigbee dongle (6).
- "Shelly" = Shelly Gen4 module, Matter over Wi-Fi or Zigbee.
- "8" = smart bulb (Zigbee) or plain bulb + Shelly module, open point 8.

Scenes:
- S1 ambient. Its level follows outdoor brightness (sensor): lower when it is dark outside, higher at dusk or on dull days. Curve to tune in Home Assistant.
- S2 = more light.
- S3 = everything in the room at 100 %.
- Off = all lights of the room off.

Percentages are starting values.

**Living room, kitchen, dining** (buttons DA)
| Light | Fed from | Protocol | Controlled from | S1 | S2 | S3 |
|---|---|---|---|---|---|---|
| 3 ceiling lamps (living) | F1, ceiling points | Zigbee (smart lamp) | DA | off | 60 % | 100 % |
| D PILSKOTT pendant (dining) | F1, ceiling point | Zigbee (owned) | DA | 40 % | 80 % | 100 % |
| 5, 8, 9 picture lights | F15 sockets (L-N, L-E, L-S) | smart driver or Shelly | DA | follows sensor | 100 % | 100 % |
| 6, 7 TV pucks + 7a shelf up-light | F15, TV socket | Zigbee LED controller | DA | follows sensor | 100 % | 100 % |
| K kitchen bar | F14, worktop socket | Zigbee LED controller | DA | 30 % | 100 % | 100 % |
| L1, L2 PILSKOTT floor lamps, L3 table lamp | F15 sockets (always on) | Zigbee (owned; L3 smart bulb) | DA | follows sensor | 100 % | 100 % |
| terrace lamps (2) | F1 | 8 | own button at DA | not in scenes | – | – |

**Hall and corridor** (buttons MS, HB; MS also "all off")
| Light | Fed from | Protocol | Controlled from | S1 | S2 | S3 |
|---|---|---|---|---|---|---|
| 5 hall spots + 2 corridor spots (GU10) | F2, ceiling | 8 | MS, HB | off | 70 % | 100 % |
| 18 picture light (hall T) | F17, bedroom socket behind the wall | smart driver or Shelly | MS, HB | follows sensor | 100 % | 100 % |
| 19 hall niche bar (wardrobe top cabinet) | F17, via bedroom (route to check) | Zigbee LED controller | MS, HB | follows sensor | 100 % | 100 % |
| 11 corridor niche profiles | F16, guest-room socket by its door | Zigbee LED controller | MS, HB | follows sensor | 100 % | 100 % |

**Master bedroom** (buttons DB; bed buttons TB1, TB2)
| Light | Fed from | Protocol | Controlled from | S1 | S2 | S3 |
|---|---|---|---|---|---|---|
| ceiling lamp | F2, ceiling point | Zigbee (smart lamp) | DB | off | 60 % | 100 % |
| 1 up/down (west drywall) | F17, double socket behind the wardrobe | 8 | DB | follows sensor | 100 % | 100 % |
| 2, 3 bedside lights | F17, bedside sockets below | 8 | DB; TB1, TB2 each own | follows sensor | 100 % | 100 % |
| 20 wardrobe-top up-light | F17, double socket behind the wardrobe | Zigbee LED controller | DB | follows sensor | 100 % | 100 % |
| L4 PILSKOTT floor lamp | F17, new socket L4 (always on) | Zigbee (owned) | DB | follows sensor | 100 % | 100 % |
| wardrobe interior light (door switch) | F17, double socket behind the wardrobe | smart plug or module, door sensor in the light | own door switch; master "all off" | – | – | – |

**En-suite** (buttons KU1)
| Light | Fed from | Protocol | Controlled from | S1 | S2 | S3 |
|---|---|---|---|---|---|---|
| M1, M1b mirrors 70×70 with LED border (ambient, v25) | F3, existing mirror outlet M1 (M1b: open point 10) | Shelly channel 1 (plain lamp) | KU1 | on | on | on |
| ceiling lamp IP44 | F3 | Shelly channel 2 (plain lamp) | KU1 | off | on | on |

S2 and S3 are the same here unless a dimmable channel is chosen.

**Guest bathroom** (buttons KU2): the same as the en-suite, with one mirror M2 (70×70, v25) and its ceiling lamp.

**Laundry** (buttons S10)
| Light | Fed from | Protocol | Controlled from | S1 | S2 | S3 |
|---|---|---|---|---|---|---|
| 10 up/down (south wall) | F16, Sara's north socket through the drywall | 8 | S10 | on, follows sensor | 100 % | 100 % |
| 6 ceiling spots (GU10) | F1, ceiling | 8 | S10 | off | 100 % | 100 % |
| T closet light (door switch) | F18, washer socket | smart driver or module, door sensor | own door switch; master "all off" | – | – | – |

**Sara** (buttons DC; bed button TC)
| Light | Fed from | Protocol | Controlled from | S1 | S2 | S3 |
|---|---|---|---|---|---|---|
| 2 ceiling lamps | F2, ceiling points | Zigbee (smart lamp) | DC | off | 60 % | 100 % |
| 16, 17 up/down either side of the desk (v24) | F16, double socket under the desk | 8 | DC | follows sensor | 100 % | 100 % |
| 15 reading light (bed) | F16, socket by the door (same wall) | 8 | DC; TC own | follows sensor | 100 % | 100 % |
| 21 wardrobe-top up-light | F16, north-wall socket | Zigbee LED controller | DC | follows sensor | 100 % | 100 % |

**Guest room** (buttons DD; bed button TD)
| Light | Fed from | Protocol | Controlled from | S1 | S2 | S3 |
|---|---|---|---|---|---|---|
| ceiling lamp | F2, ceiling point | Zigbee (smart lamp) | DD | off | 60 % | 100 % |
| 13 up/down, east wall halfway between the open door and the desk (v25) | F16, double socket under the desk | 8 | DD | follows sensor | 100 % | 100 % |
| 12 reading light over the sofa bed, straight across from 13 (v25) | F16, west-wall socket | 8 | DD; TD own | follows sensor | 100 % | 100 % |

**Master "all off" (MS)** turns off every light above, including the kitchen bar K, the wardrobe-top bars 20 and 21, the hall niche bar 19, both closet interior lights, the terrace lamps and the PILSKOTT lamps.

## 6 Devices to buy

Products, prices and shops: `06-shopping/shopping-list.md` (2026-11-29).

Quantities are from the model and the plan. **[n]** = depends on open point n. Choose models after the open points; the names are examples that were checked on the web.

| # | Device | Qty | For | Depends |
|---|---|---|---|---|
| 1 | Home Assistant Green | 1 | hub | – |
| 2 | **Either** Home Assistant Connect ZBT-2 (Zigbee) + USB extension cable about 1 m, **or** nothing (DIRIGERA as the Matter bridge) | 1 / 0 | Zigbee radio | [6] |
| 3 | Second ZBT-2 set to Thread (only if Thread devices are bought, for example IKEA BILRESA) | 0–1 | Thread radio | [6] |
| 4 | CAT6 cable + RJ45 socket + socket box at the hub | 1 set | hub network | [7] |
| 5 | Shelly i4 Gen4 (4 inputs, no relay) behind up/down buttons, if it fits | 7 (DA, MS, HB, DB, DC, DD, S10) | scene buttons | [1] [4] |
| 6 | Shelly 2PM Gen4 (37×42×16, two channels) | 2 (KU1, KU2) | bathroom ceiling + mirrors | [1] [4] |
| 7 | Momentary push-button inserts in the existing switch range (2 buttons; MS 3; DA 3 with the terrace lamps) | 9 positions | DA, MS, HB, DB, KU1, KU2, S10, DC, DD | [1] |
| 8 | Fallback if no module fits: battery remotes (single AA not found; RODRET 1× AAA, or kinetic) | up to 9 | same positions | [1] [9] |
| 9 | Shelly 2PM Gen4 in shutter mode, one per shutter motor | about 14 (plan: 14 outlets) | shutters | [5] [1] [4] |
| 10 | **or** new smart shutter motors | about 14 | shutters | [5] |
| 11 | Smart ceiling lamps or smart E27 bulbs, 2700–3000 K | 7 (living 3, bedroom 1, Sara 2, guest room 1) | room ceiling lights | – |
| 12 | Smart GU10 bulbs 2700 K, CRI ≥ 90, **or** plain LEDARE + module | 13 (hall 5, corridor 2, laundry 6) | ceiling spots | [8] |
| 13 | Smart GU10 bulbs 2700 K, CRI ≥ 90 | 18 (up/down lights 1, 10, 13, 16, 17 × 2; shielded lights 2, 3, 12, 15 × 2) | wall lights | [8] A |
| 14 | **or** plain LEDARE GU10 (345 lm, 36°) + Shelly Dimmer Gen4 per light | 18 bulbs + 9 dimmers | wall lights | [8] B |
| 15 | Push buttons with box at the beds | 4 (TB1, TB2, TC, TD) | bedside lights | [8] |
| 16 | Zigbee LED strip controllers (dimmable, 24 V) with power supplies | 6 (7a + pucks 6, 7; K; 11; 19; 20; 21) | strips and profiles | – |
| 17 | Smart drivers or Shelly Dimmer Gen4 for picture lights | 4 (5, 8, 9, 18) | picture lights | waits for the pictures |
| 18 | Smart bulb for the L3 table lamp | 1 | living table lamp | – |
| 19 | Smart plug or module for the closet interior lights | 2 (bedroom wardrobe, laundry T) | "all off" reaches them | – |
| 20 | Smart bulbs or module for the terrace lamps | 2 bulbs or 1 module | terrace | [8] |
| 21 | Zigbee illuminance sensor by a window (mains or AA/AAA powered; model to choose) | 1 | scenes follow outdoor light | – |
| 22 | Blue 1.5 mm² wire (P/F) to pull a neutral into the switch boxes | about 30 m | modules | [4] |
| – | Already owned: DIRIGERA, PILSKOTT pendant (D) and floor lamps (L1, L2, L4), Xiaomi night lights | – | – | – |

## 7 What changed (before → after)

| Item | Before (v23, 2026-11-28) | After (v24, 2026-11-29) | Why |
|---|---|---|---|
| Sara desk lights | one up/down light over the desk centre (16), 175, 60° wide beam | two up/down lights left and right of the desk: 16 at 219 and 17 at 129 from the south wall, 175, LEDARE 36° (as in v17); pinboard stays between them | Zel |
| Guest-room desk light | one light over the desk centre (13), 200 high, 60° | 13 left (north) of the desk, 145 from the south wall, 175, 36° (as in v21); no light south of the desk | Zel |
| Lux, scene 1 (ambient 100 %) | Sara 63, Sara desk 449, guest room 60, guest-room desk 205 | Sara 107, Sara desk 450, guest room 67, **guest-room desk 64** (the light now lights the north end of the 160 desk) | v24 renders |
| Feed of new wall lights | assumed cable from the nearest ceiling point (lighting circuit), drops from the ceiling | nearest existing socket (F14–F18), route along the wall from the socket; no new cable from the board, no ceiling chasing | Zel |
| Dimming | four wired in-wall dimmers (zones A–D) at the room doors; plain LEDARE bulbs | every light smart; Home Assistant scenes per room (up/down buttons); door boxes get modules that report buttons or switch plain lamps; wall-light control open (8) | Zel |
| Bed buttons | wired to the zone dimmer at the door | wired to the module of their light, or input module / remote (8) | follows the feed change |
| Switched sockets L1–L3 | rewired to the ambient circuit | plain, always-on sockets (PILSKOTT lamps are smart); no work | constant power for smart lamps |
| Master switch | none | MS in the hall (exit), "all off" for the whole flat; wiring open (3) | Zel |
| Hub | none | Home Assistant Green in the corridor; place open (7, proposal A = shelf niche) | Zel |
| Shutters | not in the project files | 7 shutter switch boxes (R1–R7) + laundry from the plan; smart via modules or new motors (5) | Zel |
| Electrician files | `Hrneticka-elektricar-v23.*`: 34 points, circuits "ambient A–D" | `Hrneticka-elektricar-v24.*`: 44 points; circuit = feeding socket; module boxes DA–DD, MS, HB, S10, KU1, KU2, R1–R7; HUB; Sara 16 + 17; guest room 13 | this decision |

**v25 (2026-11-29)**

| Item | Before (v24) | After (v25) | Why |
|---|---|---|---|
| Name | "room 5" | "guest room" everywhere (model, views, files) | Zel |
| Guest room 13 (east) | y 1203, 175 | y 1166 (halfway between the open door leaf, 1147, and the desk, 1185), 175 | Zel |
| Guest room 12 (west) | y 1175, centre about 149 | y 1166, 175: straight across from 13 | Zel |
| Bathroom mirrors | ensuite 140×95, guest bathroom 55×95; border light in the ceiling group | ensuite two 70×70 (135–205), guest bathroom one 70×70; border light in the **ambient** group, 1,000 lm per mirror, 2700 K | Zel |
| Basins | catalogue washbasins on pedestals | oval vessel basins, black outside, white inside, on black floating vanities (top 78): ensuite 160×46 with 2 basins 50×35, guest bathroom 90×46 with 1 basin 60×40 | Zel |
| Electrician files | v24, 44 points | v25, 45 points: 12, 13 at y 1166; new M1b (waits, open point 10) | follows |
