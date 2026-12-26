# Wiring of the Shelly modules

[Flat](../README.md) › [Works](README.md) › Wiring

For the electrician: which wire goes into which screw of each module.

- **The five modules by colour, and which goes behind which front:** [Shelly page](https://zsvedic.github.io/Hrneticka-flat/05-works/shelly-modules.html).
- **Which module sits in which box:** "Behind it" on each [room page](README.md), from the column "Behind" of [`boxes.md`](boxes.md).
- **The drawings** are made from the tables below by `scripts/wiring.py`. They are also the last pages of the [print file](print.gen.pdf).
- **Source:** Shelly's wiring diagrams (a link under each table), read on 2026-12-06. A leaflet comes in each box: if it differs, the leaflet wins.
- **The buttons** are VIMAR Neve Up push-buttons ("tipkala"), one module each (column "Front" of [`boxes.md`](boxes.md)). A button only joins the phase to one input screw of the module while it is pressed.

## Rules
- Switch the breaker off and check with a tester before a box is opened.
- Phase ("faza") and neutral ("nula") of one module come from the same circuit. Never take a neutral from another circuit.
- The green-yellow wire (earth, "uzemljenje") never goes into a module and is never used as a neutral. Join it through as it was.
- Before an old switch comes out: take a photo of which wire sits in which screw.
- A button's wires are normal installation wire, not blue and not green-yellow. They carry 230 V, like the wires of a lamp switch, and stay inside the box.
- Write the box code (for example living-switch-3) on each module before it goes in. Zel needs it to set the module up.
- Nothing is set by hand in the box. Zel sets each module up over Wi-Fi when the power is on.

## Shutter: Shelly 2PM Gen4
One module per shutter ("roleta") motor, behind its shutter push-buttons (VIMAR 09062). A box with two shutters gets two modules: phase and neutral go to both.

| Terminal | Wire | Goes to |
|---|---|---|
| L | brown | phase ("faza"): the brown wire that fed the old switch |
| N | blue, new | neutral ("nula"): the new blue wire, pulled down the pipe from the box the brown wire comes from |
| O1 | as found | the motor, up: the wire the old switch used for "up" |
| O2 | as found | the motor, down: the wire the old switch used for "down" |
| S1 | button wire | button ▲ |
| S2 | button wire | button ▼ |
| L, second screw | button wire | the common wire of both buttons |

![Wiring of the shutter module](img/wiring-shutter-shelly-2pm-gen4.gen.svg)

- Up and down the wrong way round? Zel swaps them in the app. No rewiring.
- The old shutter switch comes out: it stays where it is pressed. The new buttons spring back, and only one of the two can be pressed at a time.
- Setting (Zel): profile "Cover", two buttons ("dual"), then one calibration run.
- [Shelly 2PM Gen4: wiring diagrams](https://www.shelly.com/blogs/documentation/shelly-2pm-gen4)

## Button reader: Shelly i4 Gen4
In masbed-socket-3, hall-switch-2 and kid-switch-2. The module only reports the press over Wi-Fi; it switches nothing, so without Wi-Fi its buttons do nothing.

| Terminal | Wire | Goes to |
|---|---|---|
| L | brown | phase ("faza") |
| N | blue | neutral ("nula") of the same circuit as the phase |
| SW1 | button wire | button ▲ |
| SW2 | button wire | button ▼ |
| SW3 | button wire | a third button in the same box: "all off" at hall-switch-2 |
| SW4 | – | free |
| L, second screw | button wire | the common wire of the buttons |

![Wiring of the button reader](img/wiring-button-reader-shelly-i4-gen4.gen.svg)

- The wires that went from the old switch to the lamps: join them to the phase with a connector, so the lamps always have power. They do not go into the module.
- Where phase and neutral come from: column "Feed" of [`boxes.md`](boxes.md).
- [Shelly i4 Gen4: wiring diagrams](https://www.shelly.com/blogs/documentation/shelly-i4-gen4)

## Dimmer for plain bulbs: Shelly Dimmer Gen3
For the ceiling spots, the ceiling lamps of the Living room, Kid room and Guest room, the Terrace lamps, and the wall lights with GU10 bulbs.

| Terminal | Wire | Goes to |
|---|---|---|
| L | brown | phase ("faza") |
| N | blue | neutral ("nula"). With it, no extra part (bypass) is needed |
| O | as found | the lamps: the wire that went from the old switch to the lamps |
| S1 | button wire | button ▲, brighter |
| S2 | button wire | button ▼, darker |
| L, second screw | button wire | the common wire of both buttons |

![Wiring of the dimmer](img/wiring-dimmer-for-plain-bulbs-shelly-dimmer-gen3.gen.svg)

- A dimmer ("dimer") of a wall light has no buttons of its own: S1 and S2 stay free. It sits behind the socket that feeds the lamp (column "Feed" of [`lights.md`](lights.md)): phase and neutral from that socket, O → the new wire up to the lamp. kid-socket-3 holds two (Zel, 2026-12-16, [HRN024](../issues/done/HRN024-where-each-wall-light-dimmer-sits.md)).
- The bed buttons in the Master bedroom go to S1 and S2 of their lamp's dimmer.
- **living-switch-1:** three dimmers. O of each = the wire of its old rocker: the sofa lamp, the kitchen lamp, the dining pendant. S1 and S2 of the first = the Living group pair; of the second = the free pair; of the third: free.
- **living-switch-2:** O = the wire of the two Terrace lamps, S1 and S2 = the Terrace pair. **kid-switch-1, guest-switch-2:** O = the wire of the ceiling lamps, S1 and S2 = the pair in that box.
- Setting (Zel), every dimmer with buttons: "detached", plus the [no-Wi-Fi script](smart-home.md#no-wi-fi).
- [Shelly Dimmer Gen3: wiring diagrams](https://www.shelly.com/blogs/documentation/shelly-dimmer-gen3)

## Bathroom lights: Shelly 2PM Gen4
In the switch box outside each bathroom door. The same module as for a shutter; it switches the ceiling lamp. The mirror has its own module, at the mirror. The fan's module sits at the fan.

| Terminal | Wire | Goes to |
|---|---|---|
| L | brown | phase ("faza") |
| N | blue | neutral ("nula") of the same circuit as the phase |
| O1 | as found | the ceiling lamp |
| O2 | – | free |
| S1 | button wire | button ▲ of the pair |
| S2 | button wire | button ▼ of the pair |
| L, second screw | button wire | the common wire of the buttons |

![Wiring of the bathroom lights module](img/wiring-bathroom-lights-shelly-2pm-gen4.gen.svg)

- The wire that went from the old switch to the mirror: join it to the phase with a connector, so the mirror outlet always has power.
- Setting (Zel): profile "Switch", buttons "detached": Home Assistant makes the two steps. Plus the [no-Wi-Fi script](smart-home.md#no-wi-fi): without Wi-Fi the buttons switch the ceiling lamp.
- [Shelly 2PM Gen4: wiring diagrams](https://www.shelly.com/blogs/documentation/shelly-2pm-gen4)

## Bathroom fan: Shelly 1PM Mini Gen4
At the fan: the switch boxes outside the bathrooms (hall-switch-3, masbed-switch-3) are too shallow for a second module ([`boxes.md`](boxes.md)).

| Terminal | Wire | Goes to |
|---|---|---|
| L | brown | phase ("faza"). One screw of the fan button joins it with a connector |
| N | blue | neutral ("nula") of the same circuit as the phase |
| O | as found | the fan |
| SW | button wire | the other screw of the fan button (VIMAR 09008) |

![Wiring of the fan module](img/wiring-bathroom-fan-shelly-1pm-mini-gen4.gen.svg)

- **Technical room fan** (at the fan: tech-switch-1 holds only the dimmer of the spots): the same wiring.
- **Balcony lantern** (in masbed-switch-1): the same wiring. O = the lantern's wire, SW = the wire from the VIMAR lantern switch, which stays. Setting (Zel): the input as a stay-put switch, so each flip changes the light.
- [Shelly 1PM Mini Gen4: wiring diagrams](https://www.shelly.com/blogs/documentation/shelly-1pm-mini-gen4)

## Mirror: Shelly 1PM Mini Gen4
In the mirror outlet box of each bathroom, above the mirror, behind the USB-C outlet of the presence sensor.

| Terminal | Wire | Goes to |
|---|---|---|
| L | brown | phase ("faza"): the mirror wire, always on now |
| N | blue | neutral ("nula") of the same wire |
| O | as found | the mirror's cable, down behind the mirror |
| SW | – | free: the buttons are outside the door |

![Wiring of the mirror module](img/wiring-mirror-shelly-1pm-mini-gen4.gen.svg)

- The USB-C outlet (VIMAR 09292.C) takes phase and neutral from the same wires.
- Setting (Zel): profile "Switch". Home Assistant turns the mirror on with step 1.
- Check with the electrician: [HRN015](../issues/HRN015-site-visit-list.md).
- [Shelly 1PM Mini Gen4: wiring diagrams](https://www.shelly.com/blogs/documentation/shelly-1pm-mini-gen4)

## LED strips and picture lights: Shelly Plus RGBW PM
24 V. The power supply ("napajanje", Mean Well LPV) comes first: its brown and blue wires go to phase and neutral of the feeding socket, its red and black wires to this module.

| Terminal | Wire | Goes to |
|---|---|---|
| + | red | 24 V plus from the power supply. The plus wire of every strip and lamp joins here |
| ⊥ | black | 24 V minus from the power supply |
| O1 | thin 24 V cable | minus of the first strip or lamp |
| O2 | thin 24 V cable | minus of the second (at living-led-strip-1: the two pucks; at living-picture-light-3: the closet light of the Technical room) |
| O3 | thin 24 V cable | minus of the third (at living-led-strip-1: living-picture-light-1) |
| O4 | – | free |
| I1 to I4 | – | free: there is no wall button, Home Assistant sets the light |

![Wiring of the 24 V dimmer](img/wiring-led-strips-and-picture-lights-shelly-plus-rgbw-pm.gen.svg)

- At most 4 A per output and 10 A together.
- Setting (Zel): profile "Lights ×4", so each output dims on its own.
- Setting (Zel): "High frequency mode" on, if the power supply whines when the light is dimmed. The module then switches 22,000 times a second (normally 833), which nobody hears.
- [Shelly Plus RGBW PM: wiring diagrams](https://www.shelly.com/blogs/documentation/shelly-plus-rgbw-pm)

## No drawing needed
- **Presence sensor:** its USB-C outlet (VIMAR 09292.C) takes phase and neutral from the box named in [`boxes.md`](boxes.md). The sensor plugs into the outlet. In the bathrooms: see "Mirror" above.
- **Wall display:** after its manual ([HRN026](../issues/done/HRN026-box-type-and-depth-for-the-wall.md)).
- **Bed buttons (VIMAR 09066):** two plain push-buttons ("tipkala"), to S1 and S2 of the lamp's dimmer.
