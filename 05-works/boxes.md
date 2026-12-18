# Boxes

One row per wall box that changes or feeds something: switches, sensors, the display, flush boxes, and the sockets that feed a light. It is the single home for what goes into each box. Positions are in the model. A socket or thermostat with no row stays as it is.

**Columns**
- **Box:** the box in the wall: `existing` or `new`, then its shape and size where known.
- **Front, Behind, Frame and box:** the parts to buy, separated by `;`, named as in `06-shopping/products.md`. They are added up into the shopping list. `2 × …` = two of them. `→ light: part` = the part of that light lies in this box; it is counted in `lights.md`, not here (the wall-light dimmers behind their feeding socket, Zel, 2026-12-16).
- **Front of a switch box:** VIMAR Neve Up push-buttons ([pictures](https://zsvedic.github.io/Hrneticka-flat/06-shopping/vimar-neve-up-shelly.html)), one module each, listed left to right as seen in the room. A part in brackets is there today and stays: it is not bought. Zel buys the carbon matt plates; the builder fits them ([products](../06-shopping/products.md)).
- **What it does:** what each button or sensor does. `–` for a plain socket.
- **Feed:** where phase and neutral come from. For a socket: its circuit.
- **Work:** `new box`, `existing box` or `none`. Put `wait:` in front while it must not be drilled yet. A new one in concrete is marked AFTER THE INSPECTION ([HRN047](../issues/HRN047-works-in-two-phases-before-and-after.md)); put `now:` in front if the electrician does it before.
- **Waits:** numbers of the open decisions in `OPEN-DECISIONS.md`.

A line of text under a room's title is shown at the top of that room's page. Rules for every switch box: `smart-home.md`.

## Living room
One up/down pair steps the Living group: the Living room, Hall and Corridor together, in four steps. The same pair is at hall-switch-1.

| Code | Box | Front | What it does | Behind | Frame and box | Feed | Work | Waits |
|---|---|---|---|---|---|---|---|---|
| living-switch-1 | existing, 4-module oval box, 5–6 cm deep: it stays (Zel, 2026-12-07). The dimmers lie behind the two blank covers; those that do not fit go into the ceiling box of their lamp | VIMAR 09066 two push-buttons; VIMAR 09066 two push-buttons; 2 × VIMAR 09041 blank cover | ▲ brighter · ▼ darker, then off: the Living group (the pair nearest the door) · second ▲ ▼: free, set after moving in (Zel, 2026-12-07). Behind: the dimmers of the sofa lamp, the kitchen lamp and the dining pendant | 3 × Shelly Dimmer Gen3 | – | circuit F1. No neutral in this box: pull a blue wire down the pipe, from the box its brown wire comes from. Each dimmer takes the lamp wire of its old rocker; the inputs of two of them read the two pairs. The rocker of the Hall and Corridor spots: its wires are joined through | existing box | 6, 15 |
| living-display-1 | new, a standard round Ø60 flush box, at least 40 mm deep (manual: the display is 87 × 178 × 36 mm with its power base, 11 mm without, so the base takes about 25 mm). Hold the power base against the box before drilling | Shelly Wall Display X2i | the whole flat on a touch screen | – | Flush wall box for the display | from living-socket-1: phase to L, neutral to N of the power base. Its output O and input SW stay free | new box | – |
| living-switch-2 | existing, 4 modules (Zel, 2026-12-07), about 7 cm deep; must take three modules behind the buttons | 2 × VIMAR 09062 shutter push-buttons; VIMAR 09066 two push-buttons; VIMAR 09041 blank cover | east shutter ▲ ▼ · west shutter ▲ ▼ of the terrace door · ▲ ▼: Terrace lights | 2 × Shelly 2PM Gen4; Shelly i4 Gen4 | – | circuit F1. No neutral in this box: pull a blue wire down the pipe, from the box its brown wire comes from | existing box | 15 |
| living-switch-3 | existing, 2 modules (Zel, 2026-12-07), about 6 cm deep | VIMAR 09062 shutter push-buttons; (VIMAR blank cover) | ▲ ▼: shutter of the window beside it | Shelly 2PM Gen4 | – | circuit F1. No neutral in this box: pull a blue wire down the pipe, from the box its brown wire comes from | existing box | 15 |
| living-switch-4 | existing, 2 modules, 9 cm deep (Zel, 2026-12-18) | VIMAR 09062 shutter push-buttons | ▲ ▼: shutter of the window beside it | Shelly 2PM Gen4 | – | circuit F1. No neutral in this box: pull a blue wire down the pipe, from the box its brown wire comes from | existing box | 15 |
| living-presence-1 | new, round Ø60 with a VIMAR 2-module frame | VIMAR 09292.C USB-C outlet; Shelly Presence Gen4; USB-C cable 10 cm, angled; Corner adapter for the Shelly Presence | Living group: room empty → lights off. The sensor is stuck on the blank half of the plate, on a 45° wedge turned to the sofa | – | VIMAR box set for the USB-C outlet | phase and neutral from the box living-switch-1 below | new box | – |
| living-socket-1 | new, 4 modules: replaces the single socket | VIMAR double socket set, 4 modules | double socket, for the night light | – | – | F15 | new box | – |
| living-socket-5 | existing | – | – | – | – | F15 on the plan (check) | none | – |
| living-socket-6 | existing, round, about 8 cm deep | – | – | – | – | F15 | none | – |
| living-socket-7 | existing | – | – | – | – | F14 | none | – |
| living-cable-end-1 | existing round box, a 230 V cable (brown, blue, green-yellow) in a terminal block. It sits behind the future oak backsplash | – | feeds the kitchen LED strip: take the cable up into the corner wall cabinet, to the outlet of living-led-strip-2. No joint stays hidden behind the backsplash | – | – | circuit not known: breaker test | existing box | 15 |
| living-picture-light-2: 24 V box | new, about 16×10×7 cm, next to the socket | – | holds the 24 V power supply and the dimmer of living-picture-light-2 | Mean Well LPV-20-24; Shelly Plus RGBW PM | Flush box with a blank white cover | from living-socket-6 | wait: new box | 3 |
| living-picture-light-3: 24 V box | new, about 16×10×7 cm, next to the socket | – | holds the 24 V power supply and the dimmer. Channel 1: living-picture-light-3. Channel 2: the closet light of the Technical room behind the wall (tech-cable-end-1), at most 5 W | Mean Well LPV-20-24; Shelly Plus RGBW PM | Flush box with a blank white cover | from living-socket-1 | wait: new box | 3 |

## Hall
The Hall belongs to the Living group: the same four steps as the Living room. hall-switch-3 is the switch of the Guest bathroom.

| Code | Box | Front | What it does | Behind | Frame and box | Feed | Work | Waits |
|---|---|---|---|---|---|---|---|---|
| hall-switch-1 | existing, 2 modules (Zel, 2026-12-07); depth not measured | VIMAR 09066 two push-buttons; VIMAR 09041 blank cover | ▲ ▼: the Living group. The dimmer behind it dims the 7 ceiling spots of the Hall and Corridor | Shelly Dimmer Gen3 | – | circuit F2. No neutral in this box: pull a blue wire down the pipe, from the box its brown wire comes from | existing box | 6, 15 |
| hall-switch-2 | existing, 2 modules (Zel, 2026-12-07); depth not measured | VIMAR 09008 push-button; VIMAR 09066 two push-buttons | single button: all off (every light off, shutters closed) · ▲ ▼: the Hall and Corridor spots (Zel, 2026-12-07) | Shelly i4 Gen4 | – | circuit F2. No neutral in this box: pull a blue wire down the pipe, from the box its brown wire comes from. Today it cuts the ceiling circuits (Zel, 2026-12-16): its old wires are joined through, so the lamps always have power | existing box | 15 |
| hall-switch-3 | existing, square, 2 modules (Zel, 2026-12-07); depth not measured. Tight: two buttons and two modules | VIMAR 09066 two push-buttons; VIMAR 09008 push-button | ▲ ▼: Guest bathroom lights · single button: fan | Shelly 2PM Gen4; Shelly 1PM Mini Gen4 | – | circuit F3 (check). No neutral in this box: pull a blue wire down the pipe, from the box its brown wire comes from. The 2PM switches the ceiling lamp (channel 1; channel 2 free) and reads ▲ ▼; the 1PM Mini switches the fan, here or at the fan. The mirror wire is joined to the phase, so the mirror outlet always has power | existing box | 15 |
| hall-presence-1 | new, round Ø60 with a VIMAR 2-module frame | VIMAR 09292.C USB-C outlet; Shelly Presence Gen4; USB-C cable 10 cm, angled; Corner adapter for the Shelly Presence | Hall and Corridor empty → lights off. The sensor is stuck on the blank half of the plate, on a 45° wedge turned into the Hall | – | VIMAR box set for the USB-C outlet | from hall-socket-1 | new box | – |
| hall-socket-1 | new, 4 modules | VIMAR double socket set, 4 modules | new double socket, for the night light | – | – | from masbed-socket-3 behind the wall, circuit F17 | new box | – |
| hall-picture-light-1: 24 V box | new, about 16×10×7 cm, next to the socket | – | holds the 24 V power supply and the dimmer of hall-picture-light-1 | Mean Well LPV-20-24; Shelly Plus RGBW PM | Flush box with a blank white cover | from hall-socket-1 | wait: new box | 3 |

## Master bedroom
Bed buttons: ▲ once = own bedside light, twice = step 1 · ▼ once = own bedside light off, twice = the whole room off.

| Code | Box | Front | What it does | Behind | Frame and box | Feed | Work | Waits |
|---|---|---|---|---|---|---|---|---|
| masbed-switch-1 | existing, 3 modules; depth not measured: must take three modules behind the buttons (about 6 cm, an estimate) | 2 × VIMAR 09062 shutter push-buttons; (the VIMAR switch of the Balcony lantern stays) | shutter ▲ ▼ · shutter ▲ ▼ · switch: Balcony lantern on, off | 2 × Shelly 2PM Gen4 | – | circuit F2. No neutral in this box: pull a blue wire down the pipe, from the box its brown wire comes from; it goes to all three modules. One 2PM behind each pair of shutter buttons. The third module is the Balcony lantern's, behind the lantern switch | existing box | 15 |
| masbed-switch-2 | existing, 2 modules, only 4 cm deep (Zel, 2026-12-18; a Hall box sits behind it): no room for the module behind the buttons, see [HRN049](../issues/HRN049-masbed-switch-2-is-only-4-cm-deep.md) | VIMAR 09066 two push-buttons | ▲ brighter · ▼ darker, then off: the Master bedroom lights | Shelly i4 Gen4 | – | phase and neutral from masbed-socket-3 below; the old lamp wires are joined, so the ceiling lamp always has power. It is a two-way switch with the rocker in masbed-socket-1 (Zel, 2026-12-17): join the wires through in both boxes | existing box | 6, 15 |
| masbed-switch-3 | existing, 2 modules, 5.5 cm deep (Zel, 2026-12-18): room for one module behind the buttons, so the fan's 1PM Mini sits at the fan | VIMAR 09066 two push-buttons; VIMAR 09008 push-button | ▲ ▼: Master bathroom lights · single button: fan | Shelly 2PM Gen4; Shelly 1PM Mini Gen4 | – | circuit F3. The 2PM switches the ceiling lamp (channel 1; channel 2 free) and reads ▲ ▼; the 1PM Mini switches the fan and sits at the fan (this box is too shallow for two modules). The mirror wire is joined to the phase, so the mirror outlet always has power | existing box | 15 |
| masbed-button-1 | existing: the 3-module box of masbed-socket-1 | VIMAR 09066 two push-buttons | ▲ ▼ at the north side of the bed. Replaces the rocker in this box | – | – | wired to the dimmer of masbed-wall-light-2 | existing box | 16 |
| masbed-button-2 | existing: the round box of masbed-socket-2, 2 modules, 6 cm deep (Zel, 2026-12-17) | VIMAR 09066 two push-buttons; VIMAR 09203 narrow socket | ▲ ▼ at the south side of the bed. The narrow socket replaces the round one, so both fit | – | – | wired to the dimmer of masbed-wall-light-3 | existing box | 15, 16 |
| masbed-presence-1 | new, round Ø60 with a VIMAR 2-module frame | VIMAR 09292.C USB-C outlet; Shelly Presence Gen4; USB-C cable 10 cm, angled | room empty → lights off; moves the shutters; never turns a light on; the bed is masked. The sensor is stuck on the blank half of the plate | – | VIMAR box set for the USB-C outlet | phase and neutral from the box masbed-switch-2 below; the cable passes beside the thermostat | new box | – |
| masbed-socket-1 | existing, 3 modules; its rocker becomes the bed buttons masbed-button-1. Deep enough for the socket and a dimmer | – | socket, and the dimmer of masbed-wall-light-2 behind it | → masbed-wall-light-2: Shelly Dimmer Gen3 | – | F17. The old rocker is the two-way partner of masbed-switch-2 (ceiling lamp, a lighting circuit): join its wires through, so the lamp always has power, and keep them apart from the socket's wires | existing box | – |
| masbed-socket-2 | existing, round, 2 modules, 6 cm deep (Zel, 2026-12-17); its round socket becomes a narrow one beside the bed buttons masbed-button-2. Deep enough for the socket and a dimmer | – | socket, and the dimmer of masbed-wall-light-3 behind it | → masbed-wall-light-3: Shelly Dimmer Gen3 | – | F17 | existing box | – |
| masbed-socket-3 | existing | – | – | – | – | F17 | none | – |
| masbed-socket-4 | existing, double. Deep enough for the socket and a dimmer | – | socket, and the dimmer of masbed-wall-light-1 behind it | → masbed-wall-light-1: Shelly Dimmer Gen3 | – | F17 | existing box | – |

## Master bathroom
No switch inside. Its switch is masbed-switch-3, outside the door in the Master bedroom. The fan stops some minutes after the room is empty.

| Code | Box | Front | What it does | Behind | Frame and box | Feed | Work | Waits |
|---|---|---|---|---|---|---|---|---|
| masbath-presence-1 | existing: the mirror outlet box, above the mirror (Zel, 2026-12-07). Check that it takes the VIMAR frame and the module | VIMAR 09292.C USB-C outlet; Shelly Presence Gen4; USB-C cable 10 cm, angled | room empty → lights off, then the fan. The sensor is stuck on the blank half of the plate; the mirror hangs under the box. The module behind the outlet switches the mirror | Shelly 1PM Mini Gen4 | VIMAR box set for the USB-C outlet | the mirror wire, always on from masbed-switch-3 (circuit F3) | existing box | 15 |
| masbath-socket-1 | existing, hair-dryer socket with a flap | – | – | – | – | F18 on the plan (check) | none | 15 |

## Guest bathroom
No switch inside. Its switch is hall-switch-3, outside the door in the Hall. The fan stops some minutes after the room is empty.

| Code | Box | Front | What it does | Behind | Frame and box | Feed | Work | Waits |
|---|---|---|---|---|---|---|---|---|
| guesbath-presence-1 | existing: the mirror outlet box, above the mirror (Zel, 2026-12-07). Check that it takes the VIMAR frame and the module | VIMAR 09292.C USB-C outlet; Shelly Presence Gen4; USB-C cable 10 cm, angled | room empty → lights off, then the fan. The sensor is stuck on the blank half of the plate; the mirror hangs under the box. The module behind the outlet switches the mirror | Shelly 1PM Mini Gen4 | VIMAR box set for the USB-C outlet | the mirror wire, always on from hall-switch-3 (circuit F3) | existing box | 15 |
| guesbath-socket-1 | existing, hair-dryer socket with a flap | – | – | – | – | F19 on the plan (check) | none | 15 |

## Technical room
| Code | Box | Front | What it does | Behind | Frame and box | Feed | Work | Waits |
|---|---|---|---|---|---|---|---|---|
| tech-switch-1 | existing, square, 2 modules (Zel, 2026-12-07); depth not measured. Tight: two buttons and two modules | VIMAR 09066 two push-buttons; VIMAR 09008 push-button | ▲ brighter · ▼ darker, then off: the Technical room lights. The dimmer behind it dims the 6 ceiling spots · single button: fan (Zel, 2026-12-07) | Shelly Dimmer Gen3; Shelly 1PM Mini Gen4 | – | circuit F1. No neutral in this box: pull a blue wire down the pipe, from the box its brown wire comes from. The 1PM Mini switches the fan, here or at the fan | existing box | 6, 15 |
| tech-switch-2 | existing, 2 modules, 5.5 cm deep (Zel, 2026-12-18) | VIMAR 09062 shutter push-buttons | ▲ ▼: shutter of the terrace door | Shelly 2PM Gen4 | – | circuit F2. No neutral in this box: pull a blue wire down the pipe, from the box its brown wire comes from | existing box | 15 |
| tech-presence-1 | new, round Ø60 with a VIMAR 2-module frame | VIMAR 09292.C USB-C outlet; Shelly Presence Gen4; USB-C cable 10 cm, angled | room empty → lights off; the fan of the heat pump is masked. The sensor is stuck on the blank half of the plate | – | VIMAR box set for the USB-C outlet | phase and neutral from the box tech-switch-1 below | new box | – |
| tech-hub-1 | none: no network socket, no box (Wi-Fi for now (Zel, 2026-12-17)) | Home Assistant Green | the smart-home hub on the shelf, beside the UniFi router. The internet comes in on the heat pump's network cable from the Hall cabinet; the router's one port out goes to a small switch; the hub and the heat pump plug into it. Power: tech-socket-1 | – | 5-port network switch | tech-socket-1 | none | – |
| tech-socket-1 | existing, square, 2 modules: made bigger to 4 modules in the drywall (Zel, 2026-12-07); the west one: washing machine on the plan | VIMAR double socket set, 4 modules | double socket | – | – | F18 | new box | – |
| tech-socket-2 | existing, square, 2 modules: made bigger to 4 modules in the drywall (Zel, 2026-12-07); the east one: dryer on the plan | VIMAR double socket set, 4 modules | double socket | – | – | F19 on the plan (check) | new box | – |

## Kid room
| Code | Box | Front | What it does | Behind | Frame and box | Feed | Work | Waits |
|---|---|---|---|---|---|---|---|---|
| kid-switch-1 | existing, 2 modules, 5.5 cm deep (Zel, 2026-12-18) | VIMAR 09066 two push-buttons | ▲ brighter · ▼ darker, then off: the Kid room lights | Shelly i4 Gen4 | – | phase and neutral from kid-socket-1 below; the old lamp wires are joined, so the ceiling lamps always have power | existing box | 6, 15 |
| kid-switch-2 | existing, two narrow switches today (2 modules); depth not measured | VIMAR 09062 shutter push-buttons; VIMAR 09066 two push-buttons | ▲ ▼: shutter of the east terrace door · ▲ ▼: Terrace lights | Shelly 2PM Gen4; Shelly i4 Gen4 | – | shutter: circuit F2; Terrace light: circuit F1 (check). No neutral in this box: pull a blue wire down the pipe, from the box its brown wire comes from. Two circuits may meet in this box: keep their neutrals apart | existing box | 15 |
| kid-switch-3 | existing, 2 modules, 8.5 cm deep (Zel, 2026-12-18) | VIMAR 09062 shutter push-buttons | ▲ ▼: shutter of the south terrace door | Shelly 2PM Gen4 | – | circuit F2. No neutral in this box: pull a blue wire down the pipe, from the box its brown wire comes from | existing box | 15 |
| kid-presence-1 | new, round Ø60 with a VIMAR 2-module frame | VIMAR 09292.C USB-C outlet; Shelly Presence Gen4; USB-C cable 10 cm, angled | room empty → lights off; moves the shutters; never turns a light on; the bed is masked. The sensor is stuck on the blank half of the plate | – | VIMAR box set for the USB-C outlet | phase and neutral from the box kid-switch-1 below; the cable passes beside the thermostat, not through its box | new box | – |
| kid-socket-1 | existing. Deep enough for the socket and a dimmer | – | socket, and the dimmer of kid-wall-light-1 behind it | → kid-wall-light-1: Shelly Dimmer Gen3 | – | F16 | existing box | – |
| kid-socket-2 | existing. Deep enough for the socket and a dimmer | – | socket, and the dimmer of tech-wall-light-1 behind it | → tech-wall-light-1: Shelly Dimmer Gen3 | – | F16 | existing box | – |
| kid-socket-3 | existing, double. Deep enough for the socket and two dimmers (tight: check on site) | – | socket, and the dimmers of kid-wall-light-2 and kid-wall-light-3 behind it | → kid-wall-light-2: Shelly Dimmer Gen3; → kid-wall-light-3: Shelly Dimmer Gen3 | – | F16 | existing box | – |

## Guest room
| Code | Box | Front | What it does | Behind | Frame and box | Feed | Work | Waits |
|---|---|---|---|---|---|---|---|---|
| guest-switch-1 | existing, 2 modules, 8.5 cm deep (Zel, 2026-12-18) | VIMAR 09062 shutter push-buttons | ▲ ▼: shutter of the window | Shelly 2PM Gen4 | – | circuit F2. No neutral in this box: pull a blue wire down the pipe, from the box its brown wire comes from | existing box | 15 |
| guest-switch-2 | existing, 2 modules, 5.5 cm deep (Zel, 2026-12-18) | VIMAR 09066 two push-buttons | ▲ brighter · ▼ darker, then off: the Guest room lights | Shelly i4 Gen4 | – | phase and neutral from guest-socket-2 below; the old lamp wires are joined, so the ceiling lamp always has power | existing box | 6, 15 |
| guest-presence-1 | new, round Ø60 with a VIMAR 2-module frame | VIMAR 09292.C USB-C outlet; Shelly Presence Gen4; USB-C cable 10 cm, angled | room empty → lights off; moves the shutters; never turns a light on; the bed is masked. The sensor is stuck on the blank half of the plate | – | VIMAR box set for the USB-C outlet | phase and neutral from the box guest-switch-2 below; the cable passes beside the thermostat | new box | – |
| guest-socket-1 | existing, double. Deep enough for the socket and a dimmer | – | socket, and the dimmer of guest-wall-light-2 behind it | → guest-wall-light-2: Shelly Dimmer Gen3 | – | F16 | existing box | – |
| guest-socket-2 | existing | – | – | – | – | F16 | none | – |
| guest-socket-3 | existing. Deep enough for the socket and a dimmer | – | socket, and the dimmer of guest-wall-light-1 behind it | → guest-wall-light-1: Shelly Dimmer Gen3 | – | F16 | existing box | – |
