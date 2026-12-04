# Boxes

One row per wall box that changes: switches, sensors, displays, flush boxes, and the sockets that feed something. It is the single home for what goes into each box. Positions are in the model. A socket or thermostat with no row stays as it is.

**Columns**
- **Box:** the box in the wall: `existing` or `new`, its shape and size where measured.
- **Front, Behind, Plate or frame:** the parts, separated by `;`. They are added up into the shopping list.
- **What it does:** what each button or sensor does.
- **Feed:** where phase and neutral come from. For a socket: its circuit.
- **Work:** `new box`, `existing box` or `none`. Put `wait:` in front while it must not be drilled yet.
- **Waits:** numbers of the open decisions in `OPEN-DECISIONS.md`.

## Kid room
| Code | Box | Front | What it does | Behind | Plate or frame | Feed | Work | Waits |
|---|---|---|---|---|---|---|---|---|
| kid-switch-1 | existing, not measured | Shelly Wall Switch 2, white | ▲ brighter · ▼ darker, then off: the Kid room lights | Shelly i4 Gen4 | Shelly frame 1-gang, white | phase and neutral from kid-socket-1 below; the old lamp wires are joined, so the ceiling lamps always have power | existing box | 6, 15, 21 |
| kid-switch-2 | existing, not measured | Shelly Wall Switch 4, white | left ▲ ▼: shutter of the east terrace door · right ▲ ▼: Terrace lights | Shelly 2PM Gen4; Shelly i4 Gen4 | Shelly frame 1-gang, white | shutter: circuit F2; Terrace light: circuit F1 (check). Two circuits may meet in this box: keep their neutrals apart | existing box | 15, 21 |
| kid-switch-3 | existing, not measured | Shelly Wall Switch 2, white | ▲ ▼: shutter of the south terrace door | Shelly 2PM Gen4 | Shelly frame 1-gang, white | circuit F2 | existing box | 15, 21 |
| kid-presence-1 | new, round Ø60 | VIMAR 09292.C USB-C outlet; VIMAR 09041 blank module; Shelly Presence Gen4 | room empty → lights off; moves the shutters; never turns a light on. The sensor sits just above the box, on a short USB-C cable | – | VIMAR 2M frame 09603.1; VIMAR 2M plate 09662.01 | phase and neutral from the box kid-switch-1 below; the cable passes beside the thermostat, not through its box | new box | – |
| kid-socket-1 | existing | – | feeds kid-wall-light-1 and the box kid-switch-1 | – | – | F16 | none | – |
| kid-socket-2 | existing | – | feeds kid-led-strip-1 | – | – | F16 | none | – |
| kid-socket-3 | existing | – | feeds kid-wall-light-2 and -3 | – | – | F16 | none | – |
