# Smart home

[Flat](../README.md) › [Works](README.md) › Smart home

How the lights, switches and shutters of the flat are controlled: Zel's decisions. Each room in detail: [Living room](rooms/living.gen.md) · [Hall](rooms/hall.gen.md) · [Corridor](rooms/corridor.gen.md) · [Master bedroom](rooms/masbed.gen.md) · [Master bathroom](rooms/masbath.gen.md) · [Guest bathroom](rooms/guesbath.gen.md) · [Technical room](rooms/tech.gen.md) · [Kid room](rooms/kid.gen.md) · [Guest room](rooms/guest.gen.md) · [Terrace](rooms/terrace.gen.md) · [Balcony](rooms/balcony.gen.md).

## The idea
- **One ▲▼ pair by every door, the same everywhere.** ▲ = the next, brighter step. ▼ = one step back, and after step 1: off. Hold = brighter or darker. Nobody has to know which button does what.
- **Living group** (Living room, Hall, Corridor together), 4 steps: ambient → dining → kitchen → full. Where a step says `sensor`, the brightness follows the daylight, measured by one outdoor sensor (Terrace or Balcony).
- **Other rooms**, 2 steps: ambient → full (bathrooms: mirror → + ceiling). **Terrace** and **Balcony**: on, off.
- **"All off" by the front door** (hall-switch-2): every light off, also the closet lights, the kitchen bar, the mirrors, the Terrace and the Balcony; shutters closed. The two plug-in night lights stay on: they are not smart.
- **Master bedroom bed buttons:** ▲ once = own bedside light, twice = room ambient. ▼ once = own light off, twice = the room off. The Kid room and Guest room have none.
- **Shutters:** an up/down pair of push-buttons where each shutter switch is today. Home Assistant can also move them (sunrise, nobody home).
- **Presence sensor in every room** (8): room empty → lights off. **Rule A:** in the Master bedroom, Kid room and Guest room a sensor never turns a light on.
- **Bathroom fans:** off some minutes after the person leaves. The fan and light buttons are outside the door; no switches inside the bathrooms.
- **One wall display** (Living room) and the phones show the whole flat. One water leak sensor (Technical room).
- **Later, not now:** the 2 Daikin AC units and the TV join Home Assistant. When the DIRIGERA joins: [HRN022](../issues/HRN022-dirigera-from-the-start-or-later.md).

What is on at each step, and what every button does: the room pages.

## How it is built
- **Hub:** a mini PC with Home Assistant in the Technical room (Zel, 2026-12-29; which one: [HRN056](../issues/HRN056-smart-home-hub-order-again-which-one.md)). **Matter and Wi-Fi first;** a Zigbee stick is only a backup. The owned IKEA lamps stay on the DIRIGERA, which passes them on over Matter.
- **Every light is smart:** a smart lamp or bulb on constant power, or a plain lamp behind a smart dimmer. GU10 lamps, and the ceiling lamps of the Living room, Kid room and Guest room: plain dimmable bulbs with a Shelly Dimmer Gen3.
- <a id="lamp-rule"></a>**Which lamp goes on which dimmer** (rule for buying a lamp; Zel, 2026-12-12):
  - **24 V dimmer** (Shelly Plus RGBW PM): the lamp takes 24 V straight in and has **no transformer of its own** ("napajanje"). The transformer is the Mean Well in the 24 V box. Like Paulmann Xana and the LED strips.
  - **A lamp with its own transformer from 230 V:** a Shelly Dimmer Gen3, and the lamp must say "dimmable".
  - **Never** a lamp whose transformer is marked in mA (for example "350 mA", constant current): no Shelly dims it.
- **A switch** = VIMAR Neve Up push-buttons ("tipkala"; [which VIMAR parts suit Shelly](https://zsvedic.github.io/Hrneticka-flat/06-shopping/vimar-neve-up-shelly.html)) under one plate, one module each, with a Shelly module behind them, in the existing box (each box's depth: [`boxes.md`](boxes.md)). Where a box takes only one module, the second goes to the next box below or, for a fan, to the fan. The same range as the sockets in the walls (Zel, 2026-12-07): two push-buttons 09066 for a ▲▼ pair, shutter push-buttons 09062, one push-button 09008, a blank cover on a free module. Where the lamp is plain (bathrooms, ceiling spots, Terrace, the ceiling lamps of the Living room, Kid room and Guest room), the module in the box switches or dims it. The module reports each press (Shelly setting "detached") and Home Assistant sets the lights. Where the ceiling lamp is smart itself (Master bedroom), the old lamp wires are joined, so it always has power. **One old switch stays:** the Balcony lantern's, in masbed-switch-1.
- **A neutral wire (blue) in every switch box.** Rule: a module takes phase and neutral from the same circuit. A module that only reads buttons (Shelly i4) may take both from the socket below. A module that switches a lamp, a fan or a shutter takes the neutral of that lighting circuit, never the socket's. Two circuits in one box (kid-switch-2): never join their neutrals.
- **No switch box has a neutral** ([as-built](../02-as-built/README.md#electrics-as-built)). The electrician pulls a blue wire down the existing pipe, from the box the brown wire comes from. Then phase and neutral are the same circuit, whatever its number.
- **A new wall light** takes its power from the nearest socket, or from that socket's wire in the wall. No new cable from the fuse board, no cutting into the concrete ceiling. **Its dimmer sits behind that socket** (Zel, 2026-12-16), or in a new round 60 mm box beside it (the electrician's way, 2026-12-19): only the dimmed wire goes up to the lamp; the box must be deep enough.
- **Presence sensor:** Shelly Presence Gen4, stuck with double-sided tape on the blank half of a small 2-module flush box; the other half is a USB-C outlet, fed from the box below (Zel, 2026-12-16, [HRN040](../issues/HRN040-presence-sensor-above-its-box-or.md): holds if the outlet powers the sensor in the test). Upright, facing the room; never turned on its side (Zel, 2026-12-12). Where it must look sideways (living-presence-1, hall-presence-1): on the corner adapter. In the bathrooms it sits on the mirror outlet, above the mirror: the mirror wire is always on, and a module there switches the mirror (Zel, 2026-12-07).
- **Shutters:** one Shelly 2PM per motor, behind its shutter push-buttons, set to "cover" mode (one channel up, one down).
- **Energy meter:** a Shelly Pro 3EM in the fuse board shows how much power the flat uses (Zel's brother, 2026-12-08). What its three clamps measure: [HRN038](../issues/HRN038-energy-meter-shelly-pro-3em-what-it.md).
- **The five Shelly modules** (colour, what each does, where each goes): [Shelly page](https://zsvedic.github.io/Hrneticka-flat/05-works/shelly-modules.html).
- **Per box and per light:** [`boxes.md`](boxes.md), [`lights.md`](lights.md). **Which wire into which screw:** [`wiring.md`](wiring.md). **What to buy:** [shopping list](../06-shopping/shopping-list.gen.md). **Not decided yet:** [`OPEN-DECISIONS.md`](../OPEN-DECISIONS.md) (smart home: HRN006, HRN013, HRN022, HRN030, HRN038, HRN040, HRN042).

## No Wi-Fi
**Rule: in every room at least one light works from a wall button without Wi-Fi** (Zel, 2026-12-26, [HRN054](../issues/done/HRN054-no-wi-fi-a-light-in-every-room-must.md)). So one button pair is wired to the same Shelly module as a lamp. A Shelly i4 cannot do it: it has no output.

- **How:** a small script on each module with a button and a lamp asks every 30 s if Home Assistant answers. No answer twice (about 1 minute): the button switches its own lamp. Home Assistant is back: normal again. Not written yet; test: [HRN016](../issues/HRN016-buy-and-try-one-sample-of-each.md).
- **What works, room by room:** [No Wi-Fi page](https://zsvedic.github.io/Hrneticka-flat/05-works/no-wifi.html).
- **The same happens** when the router or Home Assistant fails. If only the internet fails, the lights keep working.

## Circuits
Fuse board +RS2, Hall south wall. From the [electrical plan](../01-building/Electrical-installation-plan.png): the number printed beside each point is its circuit (the circuit list itself is private, see [`01-building`](../01-building/README.md)). Check each circuit before connecting: switch off one breaker at a time and note what goes dead.

- **One phase, two safety switches** (RCD, "FID sklopka"), 30 mA each: one for F1–F8 (lights, shutters, heating, air conditioning), one for F11–F19 (cooker and all sockets). Seen in the open board (2026-12-17): the breakers and the free rail are in [as-built](../02-as-built/README.md#electrics-as-built). Which circuit is the heat pump: the breaker test.
- **Each circuit has its own neutral wire.** The neutrals meet only in the board, in two groups, one behind each safety switch.
- **So:** a light or shutter module with a neutral from a socket (or the other way round) trips a safety switch at once. Between two light circuits nothing trips, and it is still not allowed: [why](journal.md).

| Circuit | Short name | Breaker | On the electrical plan |
| --- | --- | --- | --- |
| F1 | Living room lights and shutters | B10 | lighting Living room; plan also shows the Technical room ceiling, the Terrace lamps and the living-room shutter outlets on it |
| F2 | lights and shutters of the Hall and the rooms | B10 | lighting Hall and rooms; shutter outlets in Master bedroom, Technical room, Kid room, Guest room |
| F3 | bathroom lights and fans | B10 | bathroom lighting + fans |
| F14 | kitchen worktop sockets | B16 | kitchen worktop sockets |
| F15 | Living room sockets | B16 | living-room sockets |
| F16 | sockets of the Kid room and Guest room | B16 | room sockets: Kid room, Guest room |
| F17 | Master bedroom sockets | B16 | room sockets: Master bedroom |
| F18 | washing machine and Master bathroom socket | B16 | washing machine; socket in the Master bathroom |
| F19 | dryer and Guest bathroom socket | B16 | dryer; socket in the Guest bathroom |

## Who does what
- **Zel's electrician:** all wiring and boxes, from the room pages, the [print file](print.gen.pdf) and [`wiring.md`](wiring.md). He has not worked with Shelly: the drawings there show every screw.
- **Zel and Claude:** the devices, the Home Assistant setup, the check of the shopping list. No consultants: the firms Zel asked had no time (2026-12-06).
- **Zel:** lamps and bulbs; he orders everything.

Why things were decided this way: [`journal.md`](journal.md).
