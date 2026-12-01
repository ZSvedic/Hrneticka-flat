# Hrnetička flat: smart-home brief for an offer

**Version:** v33 (2026-12-01)

A flat in Zagreb (Stenjevec), finished and lived in. The owner (Zel) asks smart-home consultants for **an offer now** and **a detailed plan later**. This brief says what Zel wants in each room: which lights, which switches and where, and what each button does. The products named here are our proposal: **you may propose others**, if the result for the user is the same.

Positions: the plan in section 3 (drawn from the 3D model of the flat). Exact distances and heights for every new box: the electrician's file [Hrneticka-elektricar.pdf](Hrneticka-elektricar.pdf) (Croatian). Everything is also online: https://zsvedic.github.io/Hrneticka-flat/

## 1 The idea in one minute

- **Few buttons, the same everywhere.** By the door of each room group there is one pair of buttons: **up** = the next, brighter scene of that group; **down** = the next, darker scene, and after the first scene, off. Anyone can use it without knowing which button does what. Holding a button dims.
- **Master switch at the front door:** one button "**all off**". When you leave, it turns off every light (mirrors, closet lights, kitchen bar, Terrace and Balcony included) and every other device Home Assistant controls: the AC, the TV and whatever is added later. Next to it: an up/down pair for the living group.
- **One wall display:** a Shelly Wall Display X2i in the Living room, next to the switch by the Hall door. It is the only display; everything else also works from a phone or a phone voice assistant.
- **Shutters** keep their switches in the same places. The switches become smart, so Home Assistant can also move the shutters, e.g. someone is home and the sun rises → lower the east shutters. Presence comes from the phones (Home Assistant app) and a presence sensor in each room.
- **Bathroom fans** become smart and also run on humidity.
- **Ambient light follows the daylight:** an outdoor light sensor sets the level of the ambient scene (lower when it is dark outside).

## 2 Room groups and their steps

| Group | Rooms | Up/down switches | Up 1× | Up 2× | Up 3× | Up 4× |
|---|---|---|---|---|---|---|
| Living | Living room (with kitchen and dining), Hall, Corridor | living-switch-1, hall-switch-1, hall-switch-2; display living-display-1 | Ambient | Dining | Kitchen | Full |
| Bedroom | Bedroom | bedroom-switch-2; bed pairs bedroom-button-1, -2 | Ambient (no ceiling lamp) | Full | | |
| Bedroom bathroom | Bedroom bathroom | bedroom-switch-3 (outside the door), bedroom-bath-switch-1 (inside, + fan button) | Mirrors | + ceiling | | |
| Bathroom | Bathroom | bath-switch-1 (by the basin) | Mirror | + ceiling | | |
| Laundry | Laundry (also the technical room: heat pump) | laundry-switch-1 | Wall light | + spots | | |
| Kid room | Kid room | kid-switch-1 | All ambient | + ceiling lamps | | |
| Guest room | Guest room | guest-switch-2 | All ambient | + ceiling lamp | | |
| Terrace | Terrace (south-east) | living-switch-1, living-switch-2 | Lamps on | | | |
| Balcony | Balcony (north) | bedroom-switch-1 | Lantern on | | | |

**Living group, step by step:**
1. **Ambient:** floor lamps, table lamp, picture lights, TV shelf (strip and pucks), Hall and Corridor LED strips, kitchen bar at 40 %.
2. **Dining:** + dining pendant (living-pendant-1); kitchen bar stays at 40 %.
3. **Kitchen:** kitchen bar at 100 % + living-ceiling-light-3 (the ceiling lamp by the kitchen).
4. **Full:** + the other two living-room ceiling lamps and the Hall and Corridor spots; every light of the group at 100 %.

**Bed switches in the Bedroom** (one up/down pair at each side of the bed): up 1× = own bedside light, 2× = Bedroom ambient; down 1× = own bedside light off, 2× = the whole Bedroom off. In the Kid room and Guest room the bed has one button for its reading light.

## 3 Switch places

![Switch places](smart-home-brief-plan.png)

All places are existing switch boxes, except **living-display-1** (a new box) and the bed switches (new boxes, already in the electrician's plan).

<!-- switch-list -->
| # | Code | Room | Front and purpose |
|---|---|---|---|
| 1 | hall-switch-2 | Hall | Front door: "ALL OFF" button (Shelly Wall Switch 1) + living group up/down (Wall Switch 2) |
| 2 | hall-switch-1 | Hall | Living group up/down (by the Bedroom door) |
| 3 | living-switch-1 | Living room | Living group up/down + Terrace up/down (by the Hall door) |
| 4 | living-display-1 | Living room | NEW box: Shelly Wall Display X2i, next to living-switch-1 |
| 5 | living-switch-2 | Living room | Terrace-door shutter up/down + Terrace up/down |
| 6 | living-switch-3 | Living room | Shutter up/down |
| 7 | living-switch-4 | Living room | Shutter up/down |
| 8 | bedroom-switch-2 | Bedroom | Bedroom up/down (by the door) |
| 9 | bedroom-button-1 | Bedroom | Bed up/down pair (north side) |
| 10 | bedroom-button-2 | Bedroom | Bed up/down pair (south side) |
| 11 | bedroom-switch-1 | Bedroom | Window shutters up/down + Balcony up/down (by the balcony door) |
| 12 | bedroom-switch-3 | Bedroom | Bedroom-bathroom up/down (outside its door) |
| 13 | bedroom-bath-switch-1 | Bedroom bathroom | Bedroom-bathroom up/down + fan button (inside, by the door) |
| 14 | bath-switch-1 | Bathroom | Bathroom up/down (by the basin) |
| 15 | laundry-switch-1 | Laundry | Laundry up/down (by the door) |
| 16 | kid-switch-1 | Kid room | Kid room up/down (by the door) |
| 17 | kid-button-1 | Kid room | Reading-light button at the bed |
| 18 | kid-switch-2 | Kid room | Terrace-door shutter up/down |
| 19 | kid-switch-3 | Kid room | Terrace-door shutter up/down |
| 20 | guest-switch-2 | Guest room | Guest room up/down (by the door) |
| 21 | guest-button-1 | Guest room | Reading-light button at the sofa bed |
| 22 | guest-switch-1 | Guest room | Window shutter up/down |
| – | (no code) | Laundry | Terrace-door shutter up/down (on the electrical plan only; check on site) |
<!-- /switch-list -->

## 4 Lights per room group

"Plain + dimmer" = a plain dimmable GU10 bulb (IKEA SOLHETTA, 2700 K) with a Shelly Dimmer Gen4 per light. "24 V" = a 24 V power supply + Shelly Plus RGBW PM (dims 24 V lights) in a flush box next to the socket that feeds it. New wall lights are fed from the nearest socket: no new cables from the board, no cutting into the concrete ceiling.

### Living group (Living room, Hall, Corridor)
| Light | What | Control | Steps |
|---|---|---|---|
| living-floor-lamp-1, -2 | IKEA PILSKOTT floor lamps (owned) | Zigbee/IKEA, always-on socket | 1–4 |
| living-table-lamp-1 | table lamp | smart E27 bulb, always-on socket | 1–4 |
| living-picture-light-1, -2, -3 | Paulmann Xana 24 V picture lights (1, 2, 2 bars) | 24 V | 1–4 |
| living-led-strip-1, living-shelf-light-1, -2 | TV shelf up-light strip and 2 pucks under it | 24 V (one Shelly Plus RGBW PM, shared with living-picture-light-1) | 1–4 |
| hall-picture-light-1 | Paulmann Xana 24 V | 24 V | 1–4 |
| hall-led-strip-1 | LED bar under the top cabinet of the Hall wardrobe niche | Zigbee LED controller, 24 V | 1–4 |
| corridor-led-strip-1 | LED profiles under the shelves of the Corridor niche | Zigbee LED controller, 24 V | 1–4 |
| living-led-strip-2 | kitchen bar under the wall cabinets | Zigbee LED controller, 24 V | 40 % at 1–2, 100 % at 3–4 |
| living-pendant-1 | IKEA PILSKOTT pendant over the dining table (owned) | Zigbee/IKEA | 2–4 |
| living-ceiling-light-3 | ceiling lamp by the kitchen (fitting not chosen) | smart lamp or smart bulb | 3–4 |
| living-ceiling-light-1, -2 | ceiling lamps (fittings not chosen) | smart lamp or smart bulb | 4 |
| hall-spot-1 … -5, corridor-spot-1, -2 | recessed GU10 spots (as built) | plain + one Shelly Dimmer Gen4 for the circuit (in the hall-switch-1 box) | 4 |
| 2 night lights | IKEA MÖRKRÄDD plug-in, own light sensor | not smart, not in any scene | – |

### Terrace and Balcony
| Light | What | Control |
|---|---|---|
| terrace-wall-light-1, -2 | facade lamps (installed) | one Shelly Dimmer Gen4 (or a relay if not dimmable) |
| balcony-wall-light-1 | outdoor wall lantern (installed) | Shelly 1PM Mini Gen4 or a smart bulb; its feed: check on site |

### Bedroom
| Light | What | Control | Steps |
|---|---|---|---|
| bedroom-wall-light-1 | up/down wall light, 2× GU10 | plain + dimmer | 1–2 |
| bedroom-wall-light-2, -3 | bedside lights Philips Wyatt, 2× GU10 (one up, one down) | plain + dimmer; the bed pair is wired to the dimmer's inputs | 1–2 |
| bedroom-led-strip-1 | up-light on top of the wardrobe | Zigbee LED controller, 24 V | 1–2 |
| bedroom-ceiling-light-1 | ceiling lamp (fitting not chosen) | smart lamp or smart bulb | 2 |
| wardrobe light | inside the wardrobe, on when the door opens | smart plug or module; only "all off" | – |

### Bedroom bathroom and Bathroom
| Light | What | Control | Steps |
|---|---|---|---|
| bedroom-bath-mirror-light-1, -2 | two mirrors 70×70 with an LED edge | Shelly 2PM Gen4 channel 1 (in bedroom-switch-3) | 1–2 |
| bedroom-bath-ceiling-light-1 | ceiling lamp, IP44 | Shelly 2PM Gen4 channel 2 | 2 |
| bath-mirror-light-1 | mirror 70×70 with an LED edge | Shelly 2PM Gen4 channel 1 (in bath-switch-1) | 1–2 |
| bath-ceiling-light-1 | ceiling lamp, IP44 | Shelly 2PM Gen4 channel 2 | 2 |
| 2 fans | existing bathroom fans | Shelly 1PM Mini Gen4 each + humidity sensor; fan button in bedroom-bath-switch-1 (Bathroom: check where its fan switch is) | not in the steps |

### Laundry
| Light | What | Control | Steps |
|---|---|---|---|
| laundry-wall-light-1 | up/down wall light, 2× GU10 | plain + dimmer | 1–2 |
| laundry-spot-1 … -6 | recessed GU10 spots (as built) | plain + one Shelly Dimmer Gen4 (in the laundry-switch-1 box) | 2 |
| laundry-cable-end-1 | closet light, on when the door opens | smart driver or module; only "all off" | – |

### Kid room and Guest room
| Light | What | Control | Steps |
|---|---|---|---|
| kid-wall-light-1 | reading light at the bed + its button kid-button-1 | plain + dimmer | 1–2 |
| kid-wall-light-2, -3 | up/down desk lights, 2× GU10 | plain + dimmer | 1–2 |
| kid-led-strip-1 | up-light on top of the wardrobe | Zigbee LED controller, 24 V | 1–2 |
| kid-ceiling-light-1, -2 | ceiling lamps (fittings not chosen) | smart lamp or smart bulb | 2 |
| guest-wall-light-1 | reading light at the sofa bed + its button guest-button-1 | plain + dimmer | 1–2 |
| guest-wall-light-2 | up/down wall light by the desk, 2× GU10 | plain + dimmer | 1–2 |
| guest-ceiling-light-1 | ceiling lamp (fitting not chosen) | smart lamp or smart bulb | 2 |

## 5 Switches, modules, hub

- **Fronts (Zel's choice):** Shelly's own wired wall switches: **Shelly Wall Switch 2** (up/down) and **Shelly Wall Switch 1** (one button). The existing boxes are **Italian rectangular** boxes (VIMAR Neve Up, 3–4 modules), about **50–80 mm deep** (measured in the Living room). Please check that the Shelly switches fit these boxes, or propose a switch that does.
- **Behind each front:** a Shelly Gen4 module. Where it only reads buttons (Shelly i4 Gen4, "detached" mode), its circuit stays live, so the smart lamps never lose power. Where it also switches a load: Dimmer Gen4 (spots), 2PM Gen4 (bathroom lights; shutters in cover mode, one per motor), 1PM Mini Gen4 (fans, Balcony lantern). The full table, box by box: [smart-home.md](smart-home.md) section 4.
- **Neutral:** it is not known which switch boxes have a neutral today (a blue wire was seen in two Living-room boxes). Zel decided that **every switch box gets one**; the electrician brings it from the socket below or from the lighting circuit the module switches (same circuit for phase and neutral).
- **Master switch box** (hall-switch-2, under the distribution board): today it is the end of a two-way switch and may cut the lighting circuit. Plan: bridge it, so the lights keep power, and fit the two new switches there (the box may need to take two).
- **Hub:** a **Home Assistant Green**, place still open (Corridor shelf niche, or by the network box in the Hall). Owned already: an **IKEA DIRIGERA** hub and IKEA lamps (PILSKOTT pendant and floor lamps). Radios: our proposal is the DIRIGERA for the IKEA parts (Matter over Thread) and one Home Assistant Connect ZBT-2 as the Zigbee radio for the rest. Shelly devices on Wi-Fi.
- **Shutters:** about 14 shutter motors on 8 switch places (count on site). No new motors: a Shelly 2PM Gen4 in cover mode per motor.

## 6 Devices (our proposal, quantities from the model)

| Device | Qty | For |
|---|---|---|
| Home Assistant Green (+ CAT6 to the router) | 1 | hub |
| Home Assistant Connect ZBT-2 (Zigbee) | 1 | Zigbee radio (IKEA DIRIGERA owned, for IKEA) |
| Shelly Wall Display X2i + new flush box | 1 | living-display-1 |
| Shelly Wall Switch 2 | 23 | 15 scene pairs + 8 shutter pairs |
| Shelly Wall Switch 1 | 5 | "all off", 2 fan buttons, 2 reading-light buttons |
| Shelly i4 Gen4 | 8 | scene buttons that only report presses |
| Shelly 2PM Gen4 | 2 + about 14 | bathroom lights; one per shutter motor |
| Shelly Dimmer Gen4 | 12 | 9 wall lights, 2 spot circuits, Terrace lamps |
| Shelly Plus RGBW PM + 24 V power supply | 4 + 3 | picture lights and TV shelf (the TV shelf's Shelly uses the strip's power supply) |
| Shelly 1PM Mini Gen4 | 5 | 2 fans, Balcony lantern, 2 closet lights |
| Zigbee LED strip controllers, 24 V, with power supplies | 5 | kitchen bar, Hall, Corridor, Bedroom and Kid-room strips |
| Smart ceiling lamps or smart E27 bulbs | 7 + 1 | room ceiling lights; table lamp |
| Presence sensors | about 8 | one per room; Hall and Corridor share one |
| Humidity sensors | 2 | bathrooms |
| Outdoor light sensor | 1 | ambient level follows daylight |
| Plain dimmable GU10 bulbs | about 31 | wall lights and spots |

Lamps, bulbs, strips and picture lights are bought by Zel (list: [shopping-list.md](../06-shopping/shopping-list.md)); the offer should cover the smart-home devices, the electrical work for them and the Home Assistant setup.

## 7 What we ask from you

1. **Offer:** devices (yours or ours), electrical work, Home Assistant setup (scenes, up/down steps, "all off", presence and sun automations for the shutters, the display), and a price per part.
2. **Check and propose:** Shelly Wall Switch in the Italian boxes; the master-switch wiring; presence sensors; how the AC and TV join "all off"; Zigbee/Thread radios; the hub place.
3. **Later, the plan:** module per box, wiring, device list, Home Assistant configuration.

Open items on Zel's side that may change details: [OPEN-DECISIONS.md](../OPEN-DECISIONS.md).
