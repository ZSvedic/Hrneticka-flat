# Hrnetička flat: smart-home brief

**Version:** v41 (2026-12-04)

## 1 What Zel wants

- **Few buttons, the same everywhere.** Each room group has an up/down pair by its door. **Up** = the next, brighter scene; **down** = the next, darker scene, and after the first scene, off. Up at the last step does nothing. Hold up = brighter, hold down = darker.
- **Master switch at the front door:** one button "**all off**" for every light in the flat (mirrors, closet lights, Terrace and Balcony included) and the shutters. Next to it: an up/down pair for the living group.
- **Later, not in this offer** (Zel, 2026-12-03): joining the 2 Daikin AC units, the TV and the IKEA DIRIGERA to Home Assistant (then "all off" turns them off too).
- **One wall display** in the Living room (Shelly Wall Display X2i). Everything also works from a phone or its voice assistant.
- **Presence sensors** (Zel, 2026-12-03): 8 × Shelly Presence Gen4, one per indoor room (Hall and Corridor share one). Each sits just above a new small box with a USB-C outlet (VIMAR Neve Up 09292.C, 5 V 1.5 A), fed from the box straight below; at 200 cm, in the bathrooms at the hair-dryer socket's height. **Rule A:** in the Master bedroom, Kid room and Guest room presence never turns a light on; it only turns lights off when the room is empty and moves the shutters (the bed is masked with blind-spot zones).
- **Shutters:** the switches stay in the same places and become smart, e.g. someone is home (phones + the presence sensors) and the sun rises → lower the east shutters. In the Master bedroom, one up/down pair moves all its shutters; the two at the Living-room terrace door (east, west) move separately.
- **Bathroom fans** become smart: they turn off X minutes after someone leaves the bathroom.

## 2 Room groups and their steps

| Group | Up/down switches | Steps (each press of up) |
|---|---|---|
| Living (Living room with kitchen and dining, Hall, Corridor) | living-switch-1, hall-switch-1, hall-switch-2 | Ambient → Dining → Kitchen → Full |
| Master bedroom | masbed-switch-2; bed pairs masbed-button-1, -2 | Ambient → Full |
| Master bathroom | masbed-switch-3 (outside the door, + fan button) | Mirrors → + ceiling |
| Guest bathroom | hall-switch-3 (outside the door, + fan button) | Mirror → + ceiling |
| Technical room | tech-switch-1 | Wall light → + spots |
| Kid room | kid-switch-1 | Ambient → + ceiling lamps |
| Guest room | guest-switch-2 | Ambient → + ceiling lamp |
| Terrace | living-switch-2, kid-switch-2 | Lamps on |
| Balcony | masbed-switch-1 | Lantern on |

**Living group:**
1. **Ambient:** floor lamp, picture lights, TV shelf, Hall and Corridor LED strips, kitchen bar at 40 %.
2. **Dining:** + dining pendant.
3. **Kitchen:** kitchen bar at 100 % + the ceiling lamp by the kitchen.
4. **Full:** + the other ceiling lamps and the Hall and Corridor spots; every light of the group at 100 %.

**Bed pairs in the Master bedroom:** up 1× = own bedside light, 2× = Master bedroom ambient; down 1× = own bedside light off, 2× = the whole Master bedroom off.

## 3 Switch places

![Switch places](smart-home-brief-plan.png)

New boxes: living-display-1, tech-hub-1 (exact spot to be confirmed) and the 8 USB-C boxes of the presence sensors. All other places exist; the bed switches go in the existing socket boxes. A front view of every box (fronts, modules, height, distance to the nearest corner or door, and which boxes still need measuring) is at the end of this PDF.

<!-- switch-list -->
| # | Code | Room | Front and purpose |
|---|---|---|---|
| 1 | hall-switch-2 | Hall | By the front door (handle side): "ALL OFF" button (Shelly Wall Switch 1) + living group up/down (Wall Switch 2) |
| 2 | hall-switch-1 | Hall | Living group up/down (by the Master bedroom door) |
| 3 | hall-switch-3 | Hall | Guest bathroom up/down + fan button (outside its door): Shelly Wall Switch 4 |
| 4 | living-switch-1 | Living room | Living group up/down (by the Hall door) |
| 5 | living-display-1 | Living room | NEW box: Shelly Wall Display X2i, next to living-switch-1 |
| 6 | living-switch-2 | Living room | East and west shutter of the terrace door, each with its own up/down (Wall Switch 4) + Terrace up/down (Wall Switch 2) |
| 7 | living-switch-3 | Living room | Shutter up/down |
| 8 | living-switch-4 | Living room | Shutter up/down |
| 9 | masbed-switch-2 | Master bedroom | Master bedroom up/down (by the door) |
| 10 | masbed-button-1 | Master bedroom | Bed up/down pair (VIMAR 09066 push-buttons), north side, in the existing box with the Schuko |
| 11 | masbed-button-2 | Master bedroom | Bed up/down pair (VIMAR 09066 push-buttons), south side, in the existing box; the Schuko becomes a narrow socket |
| 12 | masbed-switch-1 | Master bedroom | Window shutters up/down + Balcony up/down (by the balcony door) |
| 13 | masbed-switch-3 | Master bedroom | Master bathroom up/down + fan button (outside its door): Shelly Wall Switch 4 |
| 14 | tech-switch-1 | Technical room | Technical room up/down (by the door) |
| 15 | kid-switch-1 | Kid room | Kid room up/down (by the door) |
| 16 | kid-switch-2 | Kid room | East terrace door: shutter up/down + Terrace up/down (Shelly Wall Switch 4) |
| 17 | kid-switch-3 | Kid room | Terrace-door shutter up/down |
| 18 | guest-switch-2 | Guest room | Guest room up/down (by the door) |
| 19 | guest-switch-1 | Guest room | Window shutter up/down (west of the window) |
| 20 | tech-switch-2 | Technical room | Terrace-door shutter up/down (south wall, by the door) |
| 21 | tech-hub-1 | Technical room | Home Assistant Green with power and network socket (exact spot to be confirmed) |
| 22 | living-presence-1 | Living room | NEW USB-C box (VIMAR 09292.C) with a Shelly Presence Gen4 just above it, on a 45° wedge turned to the sofa; at 200, above the living-switch-1 column |
| 23 | hall-presence-1 | Hall | NEW USB-C box (VIMAR 09292.C) with a Shelly Presence Gen4 just above it, looking down the Corridor (Hall and Corridor share it); at 200, east of hall-socket-1 |
| 24 | masbed-presence-1 | Master bedroom | NEW USB-C box (VIMAR 09292.C) with a Shelly Presence Gen4 just above it; at 200, above masbed-switch-2 |
| 25 | masbath-presence-1 | Master bathroom | NEW USB-C box (VIMAR 09292.C) with a Shelly Presence Gen4 just above it; beside the hair-dryer socket masbath-socket-1, at its height (or in its box) |
| 26 | guesbath-presence-1 | Guest bathroom | NEW USB-C box (VIMAR 09292.C) with a Shelly Presence Gen4 just above it; beside the hair-dryer socket guesbath-socket-1, at its height (or in its box) |
| 27 | tech-presence-1 | Technical room | NEW USB-C box (VIMAR 09292.C) with a Shelly Presence Gen4 just above it; at 200, above tech-switch-1 |
| 28 | kid-presence-1 | Kid room | NEW USB-C box (VIMAR 09292.C) with a Shelly Presence Gen4 just above it; at 200, above kid-switch-1 |
| 29 | guest-presence-1 | Guest room | NEW USB-C box (VIMAR 09292.C) with a Shelly Presence Gen4 just above it; at 200, above guest-switch-2 |
<!-- /switch-list -->

## 4 Lights per room group

**Control:** Dimmer = plain GU10 bulbs on a Shelly Dimmer Gen3 (the Gen4 is sold out) · 24 V = power supply + Shelly Plus RGBW PM · Matter = smart lamp or bulb (the ceiling lamps are not chosen yet) · IKEA = lamps Zel owns (PILSKOTT), on the owned DIRIGERA hub.

### Living group
| Light | What | Control | Steps |
|---|---|---|---|
| living-floor-lamp-2 | floor lamp | IKEA | 1–4 |
| living-picture-light-1, -2, -3; hall-picture-light-1 | picture lights Paulmann Xana | 24 V | 1–4 |
| living-led-strip-1, living-shelf-light-1, -2 | TV shelf: LED strip and 2 small round lights | 24 V (one Shelly, shared with living-picture-light-1) | 1–4 |
| hall-led-strip-1, corridor-led-strip-1 | LED bar in the wardrobe niche; LED under the niche shelves | 24 V | 1–4 |
| living-led-strip-2 | kitchen bar under the wall cabinets | 24 V | 40 % at 1–2, 100 % at 3–4 |
| living-pendant-1 | pendant over the dining table | IKEA | 2–4 |
| living-ceiling-light-3 | ceiling lamp by the kitchen | Matter | 3–4 |
| living-ceiling-light-1, -2 | ceiling lamps | Matter | 4 |
| hall-spot-1 … -5, corridor-spot-1, -2 | ceiling spots (existing) | one Dimmer, in the hall-switch-1 box | 4 |
| 2 night lights | plug-in, with their own light sensor | not smart; Zel's own night light | – |

### Terrace and Balcony
| Light | What | Control |
|---|---|---|
| terrace-wall-light-1, -2 | facade lamps (existing) | one Dimmer, or a relay if not dimmable; in which box: check on site |
| balcony-wall-light-1 | outdoor lantern (existing) | Shelly 1PM Mini Gen4 or a smart bulb; where its power comes from: check on site |

### Master bedroom
| Light | What | Control | Steps |
|---|---|---|---|
| masbed-wall-light-1 | up/down wall light | Dimmer | 1–2 |
| masbed-wall-light-2, -3 | bedside lights | Dimmer each; the bed pair is wired to its inputs | 1–2 |
| masbed-led-strip-1 | LED on top of the wardrobe | 24 V | 1–2 |
| masbed-ceiling-light-1 | ceiling lamp | Matter | 2 |
| wardrobe light | on when the door opens | Shelly 1PM Mini Gen4; only "all off" | – |

### Master bathroom and Guest bathroom
| Light | What | Control | Steps |
|---|---|---|---|
| masbath-mirror-light-1, -2 | 2 mirrors with an LED edge (power for the second one: still open) | Shelly 2PM Gen4, channel 1 (masbed-switch-3) | 1–2 |
| masbath-ceiling-light-1 | ceiling lamp | same Shelly, channel 2 | 2 |
| guesbath-mirror-light-1 | mirror with an LED edge | Shelly 2PM Gen4, channel 1 (hall-switch-3) | 1–2 |
| guesbath-ceiling-light-1 | ceiling lamp | same Shelly, channel 2 | 2 |
| 2 fans | existing | Shelly 1PM Mini Gen4 each, off X minutes after the bathroom is empty (presence sensor); fan buttons: masbed-switch-3 and hall-switch-3 | – |

### Technical room
| Light | What | Control | Steps |
|---|---|---|---|
| tech-wall-light-1 | up/down wall light | Dimmer | 1–2 |
| tech-spot-1 … -6 | ceiling spots (existing) | one Dimmer, in the tech-switch-1 box | 2 |
| tech-cable-end-1 | closet light, on when the door opens | Shelly 1PM Mini Gen4; only "all off" | – |

### Kid room and Guest room
| Light | What | Control | Steps |
|---|---|---|---|
| kid-wall-light-1, guest-wall-light-1 | reading lights at the beds | Dimmer each | 1–2 |
| kid-wall-light-2, -3; guest-wall-light-2 | up/down wall lights | Dimmer each | 1–2 |
| kid-led-strip-1 | LED on top of the wardrobe | 24 V | 1–2 |
| kid-ceiling-light-1, -2; guest-ceiling-light-1 | ceiling lamps | Matter | 2 |

## 5 Switches, modules, hub

- **Fronts (Zel's choice):** Shelly Wall Switch 2 (up/down), 4 (four buttons) and 1 (one button), each with a Shelly frame (1-gang, or 2-gang at living-switch-2, hall-switch-2 and masbed-switch-1); at the bed VIMAR 09066 push-buttons. The boxes are Italian (VIMAR Neve Up, 2–4 modules) or round, about 50–80 mm deep (measured in the Living room). The builder fits plates on all boxes after the second painting (end of December); only the Shelly frames and the two double-socket plates are bought.
- **Our module per box:** [smart-home.md](smart-home.md) section 4. Every switch box gets a neutral wire.
- **hall-switch-2** (by the front door) is now one end of a two-way pair with hall-switch-1; which lights it cuts must be checked on site.
- **Hub:** Home Assistant Green in the Technical room, network cable from the weak-current (HD) box in the Hall.
- **Shutters:** about 13 motors at 8 switch places (2 at the Living-room terrace door, the rest from the plan: count on site); one Shelly 2PM Gen4 per motor, no new motors.

## 6 Devices (Claude proposal)

| Device | Qty | For |
|---|---|---|
| Home Assistant Green | 1 | hub, Technical room |
| Home Assistant Connect ZBT-2 | 1 | Zigbee stick, backup only |
| Shelly Wall Display X2i | 1 | living-display-1 |
| Shelly Wall Switch 2 | 15 | 9 scene pairs + 6 shutter pairs |
| Shelly Wall Switch 4 | 4 | living-switch-2 (2 shutters), kid-switch-2 (shutter + Terrace), hall-switch-3 and masbed-switch-3 (up/down + fan, one button spare) |
| Shelly Wall Switch 1 | 1 | "all off" |
| Shelly frame for the Wall Switch | 14 × 1-gang + 3 × 2-gang | every Shelly front |
| VIMAR 09066 (two push-buttons, 1 module) | 2 | bed pairs |
| Shelly i4 Gen4 | 8 | switches that only send signals |
| Shelly 2PM Gen4 | 2 + about 13 | bathroom lights; one per shutter motor |
| Shelly Dimmer Gen3 | 12 | 9 wall lights, 2 spot circuits, Terrace lamps (Gen4 sold out) |
| Shelly Plus RGBW PM (Wi-Fi) | 9 | 24 V lights: 4 for picture lights and the TV shelf, 5 for the other LED strips |
| Shelly 1PM Mini Gen4 | 5 | 2 fans, Balcony lantern, 2 closet lights |
| Shelly Presence Gen4 + short USB-C cable | 8 | one per indoor room (Hall and Corridor share one); also for the fans |
| VIMAR Neve Up 09292.C USB-C outlet + small round box, 2M frame, blank, plate | 8 (6 if the bathroom socket boxes have a free module) | power for the presence sensors |
| 45° wedge for the Living-room sensor | 1 | living-presence-1 |
| Shelly Flood Gen4 | 1 | water leak sensor, Technical room |
| Outdoor light sensor | 1 | ambient level follows the daylight |

## 7 What we ask from you

1. **Offer now:** devices (ours or yours) and the Home Assistant setup, with a price per part. Not in this offer: the Daikin, TV and DIRIGERA integrations (later).
2. **Check and update the [shopping list](../06-shopping/shopping-list.md):** you know best what we missed.
3. **Layout for the electrician:** you make it, Zel's electrician implements it. Our draft, with exact distances and heights: [Hrneticka-elektricar.pdf](Hrneticka-elektricar.pdf) (Croatian).
