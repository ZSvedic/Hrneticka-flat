# Smart home

[Flat](../README.md) › [Works](README.md) › Smart home

How the lights, switches and shutters of the flat are controlled. Zel's decisions (2026-11-29 to 2026-12-03). Each room in detail: [Living room](rooms/living.gen.md) · [Hall](rooms/hall.gen.md) · [Corridor](rooms/corridor.gen.md) · [Master bedroom](rooms/masbed.gen.md) · [Master bathroom](rooms/masbath.gen.md) · [Guest bathroom](rooms/guesbath.gen.md) · [Technical room](rooms/tech.gen.md) · [Kid room](rooms/kid.gen.md) · [Guest room](rooms/guest.gen.md) · [Terrace](rooms/terrace.gen.md) · [Balcony](rooms/balcony.gen.md).

## The idea
- **One ▲▼ pair by every door, the same everywhere.** ▲ = the next, brighter step. ▼ = one step back, and after step 1: off. Hold = brighter or darker. Nobody has to know which button does what.
- **Living group** (Living room, Hall, Corridor together), 4 steps: ambient → dining → kitchen → full. The ambient step follows the daylight.
- **Other rooms**, 2 steps: ambient → full (bathrooms: mirror → + ceiling). **Terrace** and **Balcony**: on, off.
- **"All off" by the front door:** every light off, shutters closed.
- **Master bedroom bed buttons:** ▲ once = own bedside light, twice = room ambient. ▼ once = own light off, twice = the room off. The Kid room and Guest room have none.
- **Shutters:** the wall switches stay where they are. Home Assistant can also move them (sunrise, nobody home).
- **Presence sensor in every room** (8): room empty → lights off. **Rule A:** in the Master bedroom, Kid room and Guest room a sensor never turns a light on.
- **Bathroom fans:** off some minutes after the person leaves. The fan and light buttons are outside the door; no switches inside the bathrooms.
- **One wall display** (Living room) and the phones show the whole flat. One water leak sensor (Technical room).
- **Later, not now:** the 2 Daikin AC units, the TV and the IKEA DIRIGERA join Home Assistant ([open decision 22](../OPEN-DECISIONS.md#d22)).

What is on at each step, and what every button does: the room pages.

## How it is built
- **Hub:** Home Assistant Green in the Technical room. **Matter and Wi-Fi first;** a Zigbee stick is only a backup. The owned IKEA lamps stay on the DIRIGERA, which passes them on over Matter.
- **Every light is smart:** a smart lamp or bulb on constant power, or a plain lamp behind a smart dimmer. GU10 lamps: plain dimmable bulbs with a Shelly Dimmer Gen3.
- **A switch** = a Shelly Wall Switch front (70 × 70 mm, in a Shelly frame) with a Shelly module behind it, in the existing box (VIMAR Neve Up, 50–80 mm deep). The module only reports the press; Home Assistant sets the lights. So the circuit behind a switch stays live.
- **A neutral wire (blue) in every switch box.** Rule: a module takes phase and neutral from the same circuit.
- **A new wall light** takes its power from the nearest socket. No new cable from the fuse board, no cutting into the concrete ceiling.
- **Presence sensor:** Shelly Presence Gen4, just above a small flush box with a USB-C outlet, fed from the box below.
- **Shutters:** one Shelly 2PM per motor, behind the existing shutter switch.
- **Per box and per light:** [`boxes.md`](boxes.md), [`lights.md`](lights.md). **What to buy:** [shopping list](../06-shopping/shopping-list.gen.md). **Not decided yet:** [`OPEN-DECISIONS.md`](../OPEN-DECISIONS.md) (smart home: 6, 7, 13, 14, 21–24, 26).

## Circuits
Fuse board +RS2, Hall south wall. From the electrical plan (private, see [`01-building`](../01-building/README.md)). Check each circuit with a tester before connecting.

| Circuit | Short name | Breaker | On the electrical plan |
| --- | --- | --- | --- |
| F1 | Living room lights and shutters | B10 | lighting Living room; plan also shows the Technical room ceiling, the Terrace lamps and the living-room shutter outlets on it |
| F2 | lights and shutters of the Hall and the rooms | B10 | lighting Hall and rooms; shutter outlets in Master bedroom, Technical room, Kid room, Guest room |
| F3 | bathroom lights and fans | B10 | bathroom lighting + fans |
| F14 | kitchen worktop sockets | B16 | kitchen worktop sockets |
| F15 | Living room sockets | B16 | living-room sockets |
| F16 | sockets of the Kid room and Guest room | B16 | room sockets: Kid room, Guest room |
| F17 | Master bedroom sockets | B16 | room sockets: Master bedroom |
| F18 | washing machine | B16 | washing machine |

## Who does what
- **Consultants:** the devices and the Home Assistant setup; the layout for the electrician; a check of the shopping list.
- **Zel's electrician:** all wiring and boxes, from that layout.
- **Zel:** lamps and bulbs.

## What we ask the consultants
1. **An offer now:** devices (ours or yours) and the Home Assistant setup, with a price per part. Not in this offer: the Daikin, TV and DIRIGERA.
2. **Check the [shopping list](../06-shopping/shopping-list.gen.md):** you know best what we missed.
3. **The layout for the electrician.** Our draft, with heights and distances for every box and light: the room pages above and the [print file](print.gen.pdf).

Why things were decided this way: [`journal.md`](journal.md).
