---
type: feature
status: done
priority: high
created: 2026-12-16
closed: 2026-12-18
---
# HRN043 Read before the electrician comes

For Zel, tonight: 30 minutes, six parts, in the order you use them tomorrow (2026-12-17, 09:00). Everything here is copied from the [plan](https://github.com/ZSvedic/Hrneticka-flat/blob/main/plan-electrician-visit.md); the plan has the reasons.

Decided today, for the record: sensor on the blank cover ([HRN040](https://github.com/ZSvedic/Hrneticka-flat/blob/main/issues/HRN040-presence-sensor-above-its-box-or.md), B) · network low by the double socket · colours: touch = carbon matt, never touch = white · power supplies from a Zagreb shop · Sara's desk 140 × 60 · a Shelly page.

## 1. Decided tonight (done)
[HRN024](https://github.com/ZSvedic/Hrneticka-flat/blob/main/issues/done/HRN024-where-each-wall-light-dimmer-sits.md): where the green dimmer of each wall light sits. 9 wall lights: 7 [IKEA NYMÅNE](https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-gore-dolje-umrezena-antracit-20415211/), 2 [Philips Wyatt](https://art-rasvjeta.hr/wyatt-philips-led-reflektor-spot-2xgu10-crni/41232/product/). The dimmer is about 4 × 4 × 2 cm.

- **A: behind the feeding socket.** No new box at the lamp; you reach it by taking the socket out. Needs a deep socket box. **Claude's pick.**
- **B: a new round flush box at the lamp.** One more hole per lamp; the lamp's base must cover it (NYMÅNE's base is 7 cm: too small to be sure).
- **C: inside the lamp's base.** Not known to fit: no lamp is in hand yet.

- [x] **Picked: A, behind the feeding socket** (Zel, 2026-12-16). If a socket box turns out too shallow: B at that lamp only.

## 2. Say to the electrician at 09:00 (5 min)
Four rules:
- [ ] **Skip the 8 points of the pictures and the closet light for now** (pictures are chosen last; [HRN003](https://github.com/ZSvedic/Hrneticka-flat/blob/main/issues/HRN003-paintings-not-chosen-living-room-east.md), [HRN025](https://github.com/ZSvedic/Hrneticka-flat/blob/main/issues/HRN025-ask-the-carpenter-about-the-closet.md)): [living-picture-light-1](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/living.gen.md#living-picture-light-1), [living-picture-light-2](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/living.gen.md#living-picture-light-2) and its 24 V box, [living-picture-light-3](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/living.gen.md#living-picture-light-3) and its 24 V box, [hall-picture-light-1](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/hall.gen.md#hall-picture-light-1) and its 24 V box, [tech-cable-end-1](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/tech.gen.md#tech-cable-end-1) (closet light). On the black-and-white cut-outs: the number sits in a **square**, not a circle. Everything else may be drilled, the wall display too ([HRN026](https://github.com/ZSvedic/Hrneticka-flat/blob/main/issues/done/HRN026-box-type-and-depth-for-the-wall.md)).
- [ ] **Every switch box gets a neutral (blue wire) and is at least 60 mm deep.** Boxes come in standard depths (about 40 to 70 mm). Behind the push-button (35 mm) sits a Shelly module (about 20 mm) plus the wires: so 60 mm or more. A new box: a deep one ("duboka kutija", 60 mm or more). An existing box under 60 mm: he deepens it. Where two modules go into one box (marked "tight" on the room page): as deep as he can.
- [ ] **No smart lamp loses its power at a switch**: old switch wires are joined through where the room page says so.
- [ ] **Each wall light's dimmer goes behind the socket that powers it.** Every new wall light gets its power from the nearest socket: a short new cable runs from that socket's box up to the lamp. That socket is its "feeding socket". The green dimmer sits in that box, behind the socket, so the box must be 60 mm deep or more. No box at the lamp. The 8 sockets: [masbed-socket-1](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/masbed.gen.md#masbed-socket-1), [masbed-socket-2](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/masbed.gen.md#masbed-socket-2), [masbed-socket-4](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/masbed.gen.md#masbed-socket-4), [kid-socket-1](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/kid.gen.md#kid-socket-1), [kid-socket-2](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/kid.gen.md#kid-socket-2), [kid-socket-3](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/kid.gen.md#kid-socket-3) (two dimmers), [guest-socket-1](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/guest.gen.md#guest-socket-1), [guest-socket-3](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/guest.gen.md#guest-socket-3). If one is too shallow and cannot be deepened: a round box at that lamp only.

What changed since the cut-outs went up:
- [ ] **Presence sensors** (8, e.g. [kid-presence-1](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/kid.gen.md#kid-presence-1)): the box does not move. The sensor will sit on the blank half of the plate, not above it.
- [ ] **Network: Wi-Fi for now (Zel).** No network box in the Technical room: [tech-hub-1](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/tech.gen.md#tech-hub-1) is not drilled. Leave all 6 network cables as they are. Later, in the Hall cabinet: a short cable from the Iskon/HT box to the port of the heat pump's cable; the UniFi router stands on the shelf by the heat pump.
- [ ] **Kid room desk lights** [kid-wall-light-2](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/kid.gen.md#kid-wall-light-2) and [kid-wall-light-3](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/rooms/kid.gen.md#kid-wall-light-3): 10 cm further south (after the tape check in part 5). Move the two cut-outs by hand.
- [ ] "Where does each Shelly go?": part 4. **No need to print everything again:** print only **pages 2 and 3** of the [print file](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/print.gen.pdf) (which module sits in which box, by room, with coloured dots). On the cut-outs you already have, write the colour by hand. The screws: [wiring](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/wiring.md).

## 3. Ask him (5 min)
Network:
- [ ] Is the intercom's network cable part of the **building's** intercom, or of the flat's own network? Answer:
- [x] Wired network in the rooms? **Not now: Wi-Fi for now (Zel, 2026-12-17).** The UniFi stands in the Technical room; the internet comes in on the heat pump's cable; a 5-port switch there for the hub and the heat pump. The room cables are used only if Wi-Fi is weak.
- [ ] Which patch panel number goes to which room, and the print on the three cables at the intercom wall ("CAT", "UTP" = network). Answer:
- [ ] Can the shelf sockets in the Technical room leave the washing machine's circuit? Answer:

The rest:
- [x] The switch by the front door cuts the ceiling circuits: **yes (Zel).** Tell him: its wires are joined through (always on), and the smart push-buttons replace it ([HRN007](https://github.com/ZSvedic/Hrneticka-flat/blob/main/issues/done/HRN007-does-the-switch-by-the-front-door-cut.md)). It is the master switch of all the flat's lights: both old switches in that box are bridged.
- [ ] Is a Shelly module behind each bathroom mirror outlet fine for him? Answer:
- [ ] Which boxes does he bring himself (round, 3/4/7-module, the flush box for the power supplies)? Answer:
- [ ] The site list, [HRN015](https://github.com/ZSvedic/Hrneticka-flat/blob/main/issues/HRN015-site-visit-list.md): modules and depth of the 8 switch boxes not counted yet · the breaker test · the mirror outlets · where the wire to the Hall spots ends · free places in the fuse board.

## 4. The five Shelly modules (5 min)
![The Shelly boxes on the table](pics/HRN043-a.jpg)

Read the name: the number = how many things it switches · i = input only · PM = it also measures power · Mini = small.

| Colour | Module | Remember | Does |
|---|---|---|---|
| black (white box) | [2PM](https://www.shelly.com/products/shelly-2pm-gen4) | black = blackout = shutters | shutter up and down |
| green box | [Dimmer](https://www.shelly.com/products/shelly-dimmer-gen3) | green = eco = light down | dims plain 230 V bulbs |
| red | [1PM Mini](https://www.shelly.com/products/shelly-1pm-mini-gen4) | red = the power button | one thing on/off: fan, mirror |
| orange | [i4](https://www.shelly.com/products/shelly-i4-gen4) | orange = a car's indicator: signals only | reads buttons, switches nothing |
| yellow | [RGBW PM](https://www.shelly.com/products/shelly-plus-rgbw-pm) | yellow = light = LED | dims 24 V strips and picture lights |

Stand in front of a box and look at its front:

| The front shows | Behind it |
|---|---|
| shutter buttons with arrows | black, one per shutter |
| a ▲▼ pair for lights | green if the old lamp wire is in that box; orange if the pair only sends a command (the room page says which, under "Behind it") |
| one single button | red for a fan · orange for "all off" |
| a big blank white cover by a socket | small 24 V power supply + yellow (picture lights only) |
| a cable end at furniture height, for an LED strip | nothing in the wall; at the furniture: big 24 V power supply + yellow |
| USB-C outlet with the presence sensor | nothing (in the two bathrooms: a red one, for the mirror) |

- A button is a doorbell button: while pressed it joins the phase to one "S" screw of the module.
- LED order: socket → power supply → yellow → thin cable → light. Power first, yellow second, light last.

## 5. Check on site (3 min)
- [ ] **Desk:** tape 140 cm on the Kid room east wall, starting 9 cm from the terrace door frame; something beanbag-sized (75 cm) in the corner. Fits? Then the two desk lights go 10 cm south.
- [ ] **A ceiling spot:** pull one down. A GU10 bulb = fine. A flat LED disc with a small box marked in mA = cannot be dimmed: photo to Claude.
- [ ] **Photos:** every opened box with a tape in the picture · thermostats and the floor-heating manifold ([HRN041](https://github.com/ZSvedic/Hrneticka-flat/blob/main/issues/HRN041-photos-the-thermostats-their-back-the.md)) · the back of one shutter switch.

## 6. Shopping, after the morning (7 min)
White parts are fine for the tests: carbon matt is mostly not on the shelf. Call before driving. Measure the switch boxes with him first.

**VIMAR dealer** (pictures of every part: [VIMAR page](https://zsvedic.github.io/Hrneticka-flat/06-shopping/vimar-neve-up-shelly.html)), one of each:
- [ ] [USB-C outlet 09292.C](https://www.ellabo.hr/index.php?route=product/product&product_id=10140) + [blank cover 09041](https://www.ellabo.hr/index.php?route=product/product&product_id=5273) + a 2-module frame and [plate](https://www.vimar.com/en/int/catalog/product/index/code/09662.14): does it power a presence sensor for a day?
- [ ] [09066, two push-buttons](https://www.vimar.com/en/int/catalog/product/index/code/09066.CM) · [09062, shutter push-buttons](https://www.ellabo.hr/index.php?route=product/product&product_id=5258) · [09008, one push-button](https://www.ellabo.hr/index.php?route=product/product&product_id=5257): do they fit a real box with a Shelly behind?
- [ ] [09203 narrow socket](https://www.ellabo.hr/index.php?route=product/product&product_id=5248): fits the bedside box beside a 09066?
- [ ] 2 network modules (RJ45, Neve Up) + a 2-module frame: only if part 3 says yes.
- [ ] Ask: can you order 14 of the [09066.CM](https://www.vimar.com/en/int/catalog/product/index/code/09066.CM), by when? ([HRN036](https://github.com/ZSvedic/Hrneticka-flat/blob/main/issues/HRN036-vimar-09066-cm-ask-ellabo-to-order-it.md))
- [ ] Ask: is there any two-key push-button 2 modules wide? (expected: no; the wide single key is the [09008.2.CM](https://www.vimar.com/en/int/catalog/product/index/code/09008.2.CM))
- [ ] Ask: carbon matt plates in stock for 2, 3, 4, 7 modules, and the ["1 central module" plate](https://www.vimar.com/en/int/catalog/product/index/code/09661.14)? Is "total look" only carbon matt and white?

**IKEA Zagreb:**
- [ ] 1 [NYMÅNE wall lamp](https://www.ikea.com/hr/hr/p/nymane-zidna-lampa-gore-dolje-umrezena-antracit-20415211/)
- [ ] 2 or more [SOLHETTA GU10](https://www.ikea.com/hr/hr/p/solhetta-led-zarulja-gu10-345-lm-prigusivo-20584096/)
- [ ] 1 [SOLHETTA E27](https://www.ikea.com/hr/hr/p/solhetta-led-zarulja-e27-1055-lm-prigusivo-kuglasto-opalno-bijela-30591464/)

**Art Rasvjeta:**
- [ ] 1 roll of [LED strip One Light 7844/EW](https://art-rasvjeta.hr/led-traka-24vdc-8wm-cob-led-680lmm-2700k-ip20-8mm-5m-cri90/4907/product/)
- [ ] A 24 V power supply, if they have one. On its label: **24 V, constant voltage** · **20 W or more** for a picture light, **60 W or more** for a strip · for a flush box at most about 12 cm long. Planned: [Mean Well LPV-20-24](https://www.meanwell.com/webapp/product/search.aspx?prod=LPV-20) (118 × 35 × 26 mm) and [LPV-60-24](https://www.reichelt.com/hr/en/shop/product/switching_power_supply_for_led_60_w_24_v_0_25_a-100627) (162.5 × 42.5 × 32 mm).

**Any electrical shop:**
- [ ] blue wire 1.5 mm² · a short USB-C cable · strong double-sided tape · a 3-way power strip · 2 short network cables · a 5-port network switch only if the intercom needs the flat's network.

**Dimmer test:** only with a bulb marked "dimmable" (put a SOLHETTA in first). Never a smart bulb on a dimmer. Watch: smooth, no flicker at the lowest step, no buzz.

Bring: phone with the Shelly app and its hotspot · voltmeter · wire detector · tape measure.

## Thread
- 2026-12-18 Claude: resolved. Out of date: written for the electrician's visit on 2026-12-17, which has happened.
- 2026-12-17 Zel: network is Wi-Fi for now; UniFi in the Technical room on the heat pump's cable, a 5-port switch for the hub and the heat pump.
- 2026-12-16 Zel: red square does not work (black-and-white print, pictures chosen last); box depth?; what is a feeding socket?; reprint?; network yes in Living, Kid, Guest rooms; the front door switch cuts the ceiling circuits. Claude: part 2 and 3 rewritten.
- 2026-12-16 Claude: HRN026 settled (display box); the page for tomorrow: [Electrician, day 1](https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/electrician-day-1.md).
- 2026-12-16 Claude: HRN024 picked A; a fourth rule for the electrician added.
- 2026-12-16 Claude: written from the plan of 2026-12-16, on Zel's request (chat).
