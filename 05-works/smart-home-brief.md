# Hrnetička flat: smart-home brief for an offer

**Version:** v34 (2026-12-02)

A finished flat in Zagreb (Stenjevec). The owner (Zel) asks for **an offer now** and **a detailed plan later**. The products named here are our proposal: you may propose others, if the result for the user is the same.

**In your offer:** the smart-home devices (section 6) and the Home Assistant setup: scenes and up/down steps, "all off", shutter automations, sensors, the wall display.

**Not in your offer:**
- All wiring and boxes, including fitting the modules in the boxes: Zel's electrician.
- All lamps and bulbs, LED strips with their 24 V power supplies, and picture lights: Zel buys them ([shopping list](../06-shopping/shopping-list.md)).

Positions: the plan in section 3. Exact distances and heights of new boxes: [Hrneticka-elektricar.pdf](Hrneticka-elektricar.pdf) (Croatian).

## 1 The idea in one minute

- **Few buttons, the same everywhere.** Each room group has an up/down pair by its door. **Up** = the next, brighter scene; **down** = the next, darker scene, and after the first scene, off. Up at the last step does nothing. Hold up = brighter, hold down = darker.
- **Master switch at the front door:** one button "**all off**" for every light in the flat (mirrors, closet lights, Terrace and Balcony included), the 2 Daikin AC units and the TV (probably Samsung or LG). Next to it: an up/down pair for the living group. Decided later: the TV model, and whether the separate Daikin heat pump joins "all off".
- **One wall display** in the Living room (Shelly Wall Display X2i). Everything also works from a phone or a phone voice assistant.
- **Shutters:** the switches stay in the same places and become smart, so Home Assistant can also move the shutters, e.g. someone is home and the sun rises → lower the east shutters. Presence comes from the phones (Home Assistant app) and a presence sensor per room. In the Bedroom, one up/down pair moves all its shutters together.
- **Bathroom fans** become smart and also run on humidity.
- **Ambient light follows the daylight:** an outdoor light sensor sets its level (lower when it is dark outside).
- **Radio:** Matter and Wi-Fi first. A Zigbee stick on the hub is only a backup.

## 2 Room groups and their steps

| Group | Up/down switches | Steps (each press of up) |
|---|---|---|
| Living (Living room with kitchen and dining, Hall, Corridor) | living-switch-1, hall-switch-1, hall-switch-2 | Ambient → Dining → Kitchen → Full |
| Bedroom | bedroom-switch-2; bed pairs bedroom-button-1, -2 | Ambient → Full |
| Bedroom bathroom | bedroom-switch-3 (outside the door), bedroom-bath-switch-1 (inside, + fan button) | Mirrors → + ceiling |
| Bathroom | bath-switch-1 (by the basin) | Mirror → + ceiling |
| Laundry | laundry-switch-1 | Wall light → + spots |
| Kid room | kid-switch-1 | Ambient → + ceiling lamps |
| Guest room | guest-switch-2 | Ambient → + ceiling lamp |
| Terrace | living-switch-1, living-switch-2 | Lamps on |
| Balcony | bedroom-switch-1 | Lantern on |

**Living group:**
1. **Ambient:** floor lamps, table lamp, picture lights, TV shelf, Hall and Corridor LED strips, kitchen bar at 40 %.
2. **Dining:** + dining pendant.
3. **Kitchen:** kitchen bar at 100 % + the ceiling lamp by the kitchen.
4. **Full:** + the other ceiling lamps and the Hall and Corridor spots; every light of the group at 100 %.

**Bed pairs in the Bedroom:** up 1× = own bedside light, 2× = Bedroom ambient; down 1× = own bedside light off, 2× = the whole Bedroom off. In the Kid room and Guest room the bed has one button for its reading light.

## 3 Switch places

![Switch places](smart-home-brief-plan.png)

New boxes: living-display-1 and the four bed switches; hall-switch-2 may need a bigger box. The hub point is new too (exact spot to be confirmed). All other places exist.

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
| 23 | laundry terrace door | Laundry | Terrace-door shutter up/down: on the electrical plan only, place to check on site (drawn at the door) |
| 24 | laundry-hub-1 | Laundry | Home Assistant Green with power and network socket (exact spot to be confirmed) |
| – | (Bathroom fan) | Bathroom | Fan button: where its switch is now, to check on site |
<!-- /switch-list -->

## 4 Lights per room group

How each light is controlled:
- **Dimmer** = plain dimmable GU10 bulbs behind a Shelly Dimmer Gen4.
- **24 V** = 24 V light, power supply and a Wi-Fi Shelly Plus RGBW PM.
- **Matter** = smart lamp or smart bulb over Matter. The ceiling lamps themselves are not chosen yet.
- **IKEA** = lamps Zel owns (PILSKOTT, Zigbee), kept on the owned IKEA DIRIGERA hub, which passes them to Home Assistant over Matter.

### Living group
| Light | What | Control | Steps |
|---|---|---|---|
| living-floor-lamp-1, -2 | floor lamps | IKEA | 1–4 |
| living-table-lamp-1 | table lamp | Matter bulb | 1–4 |
| living-picture-light-1, -2, -3; hall-picture-light-1 | picture lights Paulmann Xana | 24 V | 1–4 |
| living-led-strip-1, living-shelf-light-1, -2 | TV shelf: LED strip and 2 small round lights | 24 V (one Shelly, shared with living-picture-light-1) | 1–4 |
| hall-led-strip-1, corridor-led-strip-1 | LED bar in the wardrobe niche; LED under the niche shelves | 24 V | 1–4 |
| living-led-strip-2 | kitchen bar under the wall cabinets | 24 V | 40 % at 1–2, 100 % at 3–4 |
| living-pendant-1 | pendant over the dining table | IKEA | 2–4 |
| living-ceiling-light-3 | ceiling lamp by the kitchen | Matter | 3–4 |
| living-ceiling-light-1, -2 | ceiling lamps | Matter | 4 |
| hall-spot-1 … -5, corridor-spot-1, -2 | ceiling spots (existing) | one Dimmer, in the hall-switch-1 box | 4 |
| 2 night lights | plug-in, with their own light sensor | not smart: Zel's own solution for night light, nothing to do | – |

### Terrace and Balcony
| Light | What | Control |
|---|---|---|
| terrace-wall-light-1, -2 | facade lamps (existing) | one Dimmer, or a relay if not dimmable; in which box: check on site |
| balcony-wall-light-1 | outdoor lantern (existing) | Shelly 1PM Mini Gen4 or a smart bulb; where its power comes from: check on site |

### Bedroom
| Light | What | Control | Steps |
|---|---|---|---|
| bedroom-wall-light-1 | up/down wall light | Dimmer | 1–2 |
| bedroom-wall-light-2, -3 | bedside lights | Dimmer each; the bed pair is wired to its inputs | 1–2 |
| bedroom-led-strip-1 | LED on top of the wardrobe | 24 V | 1–2 |
| bedroom-ceiling-light-1 | ceiling lamp | Matter | 2 |
| wardrobe light | on when the door opens | Shelly 1PM Mini Gen4; only "all off" | – |

### Bedroom bathroom and Bathroom
| Light | What | Control | Steps |
|---|---|---|---|
| bedroom-bath-mirror-light-1, -2 | 2 mirrors with an LED edge (power for the second one: open, item 14) | Shelly 2PM Gen4, channel 1 (bedroom-switch-3) | 1–2 |
| bedroom-bath-ceiling-light-1 | ceiling lamp | same Shelly, channel 2 | 2 |
| bath-mirror-light-1 | mirror with an LED edge | Shelly 2PM Gen4, channel 1 (bath-switch-1) | 1–2 |
| bath-ceiling-light-1 | ceiling lamp | same Shelly, channel 2 | 2 |
| 2 fans | existing | Shelly 1PM Mini Gen4 + humidity sensor each; fan button in bedroom-bath-switch-1; the Bathroom fan's switch: check on site | – |

### Laundry
| Light | What | Control | Steps |
|---|---|---|---|
| laundry-wall-light-1 | up/down wall light | Dimmer | 1–2 |
| laundry-spot-1 … -6 | ceiling spots (existing) | one Dimmer, in the laundry-switch-1 box | 2 |
| laundry-cable-end-1 | closet light, on when the door opens | Shelly 1PM Mini Gen4; only "all off" | – |

### Kid room and Guest room
| Light | What | Control | Steps |
|---|---|---|---|
| kid-wall-light-1, guest-wall-light-1 | reading lights at the beds | Dimmer each; own button at the bed | 1–2 |
| kid-wall-light-2, -3; guest-wall-light-2 | up/down wall lights | Dimmer each | 1–2 |
| kid-led-strip-1 | LED on top of the wardrobe | 24 V | 1–2 |
| kid-ceiling-light-1, -2; guest-ceiling-light-1 | ceiling lamps | Matter | 2 |

## 5 Switches, modules, hub

- **Fronts (Zel's choice):** Shelly Wall Switch 2 (up/down) and Wall Switch 1 (one button). The boxes are Italian rectangular ones (VIMAR Neve Up, 3–4 modules), about 50–80 mm deep (measured in the Living room). Please check the fit, or propose another switch.
- **Modules:** a switch that controls smart lamps only sends a signal ("detached mode"), so the lamps always have power. Module per box: [smart-home.md](smart-home.md) section 4.
- **Neutral wire:** every switch box gets one (by the electrician).
- **Master switch box** (hall-switch-2, under the distribution board): today one end of a two-way Hall switch pair with hall-switch-1. Which lights each switches, and whether hall-switch-2 cuts the power of other lights, must be checked on site. If it does, the electrician joins the wires, so the lights always have power.
- **Hub:** Home Assistant Green in the Laundry (drywall around it), with a network cable from the weak-current (HD) box in the Hall. The exact spot is to be confirmed.
- **Shutters:** about 14 motors at 8 switch places, the Laundry one only on the electrical plan (count on site). One Shelly 2PM Gen4 in shutter ("cover") mode per motor, no new motors.

## 6 Devices in the offer (our proposal)

| Device | Qty | For |
|---|---|---|
| Home Assistant Green | 1 | hub, Laundry |
| Home Assistant Connect ZBT-2 | 1 | Zigbee stick, backup only |
| Shelly Wall Display X2i | 1 | living-display-1 |
| Shelly Wall Switch 2 | 23 | 15 scene pairs + 8 shutter pairs |
| Shelly Wall Switch 1 | 5 | "all off", 2 fan buttons, 2 reading-light buttons |
| Shelly i4 Gen4 | 8 | switches that only send signals |
| Shelly 2PM Gen4 | 2 + about 14 | bathroom lights; one per shutter motor |
| Shelly Dimmer Gen4 | 12 | 9 wall lights, 2 spot circuits, Terrace lamps |
| Shelly Plus RGBW PM (Wi-Fi) | 9 | 24 V lights: 4 for picture lights and the TV shelf, 5 for the other LED strips |
| Shelly 1PM Mini Gen4 | 5 | 2 fans, Balcony lantern, 2 closet lights |
| Presence sensors | about 8 | one per indoor room; Hall and Corridor share one |
| Humidity sensors | 2 | Bedroom bathroom, Bathroom |
| Water leak sensor | 1 | Laundry |
| Outdoor light sensor | 1 | ambient level follows the daylight |

## 7 What we ask from you

1. **Offer:** devices (ours or yours) and Home Assistant setup, with a price per part.
2. **Check and propose:** the fit of the switch fronts; presence, humidity, light and leak sensors (Matter or Wi-Fi if possible).
3. **Later, the plan:** module per box, wiring for the electrician, device list, Home Assistant configuration.

Open items on Zel's side that may change details: [OPEN-DECISIONS.md](../OPEN-DECISIONS.md).

## Words

- **Neutral wire:** the second wire (blue) a module needs for its own power.
- **Detached mode:** the switch only sends a signal; it does not cut the power.
- **Cover mode:** the shutter setting of a Shelly module.
- **Matter:** a common language for smart devices of different makers, here over Wi-Fi or through the IKEA hub.
- **Zigbee:** a separate radio for smart devices that needs its own stick or hub.
