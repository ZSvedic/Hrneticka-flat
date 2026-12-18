# Electrician, day 1

[Flat](../README.md) › [Works](README.md) › Electrician, day 1

**Done on 2026-12-17.** Kept as a record; what is still open: [HRN015](../issues/HRN015-site-visit-list.md).

2026-12-17, 09:00: grooves and boxes first, devices later. Bring the [print file](print.gen.pdf) and this page. The reasons: [plan](https://github.com/ZSvedic/Hrneticka-flat/blob/a008291c9d16e3072572944820e0b7ebcf3ce2c3/plan-electrician-visit.md) (old copy).

## 1. Say first: four rules
- [ ] **Skip the 8 points of the pictures and the closet light for now** (pictures are chosen last; [HRN003](../issues/HRN003-paintings-not-chosen-living-room-east.md), [HRN025](../issues/HRN025-ask-the-carpenter-about-the-closet.md)): [living-picture-light-1](rooms/living.gen.md#living-picture-light-1), [-2](rooms/living.gen.md#living-picture-light-2) and [-3](rooms/living.gen.md#living-picture-light-3) with their 24 V boxes, [hall-picture-light-1](rooms/hall.gen.md#hall-picture-light-1) with its 24 V box, [tech-cable-end-1](rooms/tech.gen.md#tech-cable-end-1). On the cut-outs their number sits in a **square**. Everything else may be drilled, the wall display [living-display-1](rooms/living.gen.md#living-display-1) too.
- [ ] **Every switch box gets a neutral ("nula", blue wire) and is at least 60 mm deep:** push-button 35 mm + Shelly module about 20 mm + wires. A new box: a deep one ("duboka kutija"). An existing box under 60 mm: he deepens it.
- [ ] **No smart lamp loses its power at a switch** ([HRN006](../issues/HRN006-constant-power-to-the-smart-lights-at.md)): where the room page says so, the old switch wires are joined through.
- [ ] **Each wall light's dimmer goes behind the socket that powers it** (its "feeding socket": a short new cable runs from that socket's box up to the lamp). So those socket boxes are 60 mm deep or more; no box at the lamp. The 8 sockets: [masbed-socket-1](rooms/masbed.gen.md#masbed-socket-1), [-2](rooms/masbed.gen.md#masbed-socket-2), [-4](rooms/masbed.gen.md#masbed-socket-4), [kid-socket-1](rooms/kid.gen.md#kid-socket-1), [-2](rooms/kid.gen.md#kid-socket-2), [-3](rooms/kid.gen.md#kid-socket-3) (two dimmers), [guest-socket-1](rooms/guest.gen.md#guest-socket-1), [-3](rooms/guest.gen.md#guest-socket-3). Too shallow and cannot be deepened: a round box at that lamp only.
- [ ] **The switch by the front door ([hall-switch-2](rooms/hall.gen.md#hall-switch-2)) cuts the ceiling circuits today (Zel): join its wires through**, so the lamps always have power; the push-buttons replace it. It is the master switch of all the flat's lights: both old switches in that box are bridged.

## 2. Changed since the cut-outs went up
- [ ] **Presence sensors** (8, e.g. [kid-presence-1](rooms/kid.gen.md#kid-presence-1)): the box does not move. The sensor sits on the blank half of its plate ([HRN040](../issues/HRN040-presence-sensor-above-its-box-or.md)).
- [ ] **Kid room desk lights** [kid-wall-light-2](rooms/kid.gen.md#kid-wall-light-2) and [kid-wall-light-3](rooms/kid.gen.md#kid-wall-light-3): 10 cm further south (desk 140 cm). Move the two cut-outs by hand, after the tape check below.
- [ ] **Network: Wi-Fi for now (Zel).** No network box in the Technical room: [tech-hub-1](rooms/tech.gen.md#tech-hub-1) is not drilled. Leave all 6 network cables as they are. Later, in the Hall cabinet: a short cable from the Iskon/HT box to the port of the heat pump's cable; the UniFi router stands on the shelf by the heat pump.
- [ ] **The sockets that feed a wall light** now have a cut-out too: "Behind: green" = a dimmer behind it.

## 3. Ask him
Network:
- [ ] Is the intercom's network cable (cable 6 of the patch panel) part of the **building's** intercom, or of the flat's own network? Answer:
- [ ] Which patch panel number goes to which room? (Expected: Living room TV, intercom (6), Master bedroom west wall, Kid room, Guest room, heat pump.) Write them down. Answer:
- [ ] The three cables at the intercom wall: read the print on each ("CAT", "UTP" = network). Does the heat pump have Daikin's network adapter? Answer:
- [ ] Can the shelf sockets in the Technical room leave the washing machine's circuit (F18)? Answer:

The rest:
- [ ] A Shelly module behind each bathroom mirror outlet ([masbath-presence-1](rooms/masbath.gen.md#masbath-presence-1), [guesbath-presence-1](rooms/guesbath.gen.md#guesbath-presence-1)): fine for him? Answer:
- [ ] Which boxes does he bring (round, 3/4/7-module, the flush box for the 24 V power supplies)? Answer:
- [ ] The site list, [HRN015](../issues/HRN015-site-visit-list.md): modules and depth of the 8 switch boxes not counted yet · the breaker test · the mirror outlets · where the wire to the Hall spots ends · free places in the fuse board ([HRN038](../issues/HRN038-energy-meter-shelly-pro-3em-what-it.md)).

## 4. Check on site
- [ ] **Desk:** tape 140 cm on the Kid room east wall, from 9 cm south of the terrace door frame; something 75 cm wide in the south-east corner for the beanbag. Fits? Another shift than 10 cm: tell Claude.
- [ ] **A ceiling spot:** pull one down. GU10 bulb = fine. A flat LED disc with a box marked in mA = cannot be dimmed: photo to Claude.

## 5. Photos (to Claude)
- [ ] Every opened box, with a tape measure in the picture.
- [ ] The thermostats and the floor-heating manifold ([HRN041](../issues/HRN041-photos-the-thermostats-their-back-the.md)).
- [ ] The back of one shutter switch (its code).

## Bring
Voltmeter · wire detector · tape measure · phone with the Shelly app and its hotspot · the samples of [HRN016](../issues/HRN016-buy-and-try-one-sample-of-each.md). Which Shelly goes where: [Shelly modules](https://zsvedic.github.io/Hrneticka-flat/05-works/shelly-modules.html) · screws: [wiring](wiring.md).
