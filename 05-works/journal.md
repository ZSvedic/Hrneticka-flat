# 05-works: journal

Why things are the way they are in this folder. The full journal up to 2026-12-04 (every step, every version): [old journal](https://github.com/ZSvedic/Hrneticka-flat/blob/44eab2904cb3888c03ccbbf9d32c9d03516c112d/05-works/journal.md).

## Decisions in force, and why

**Wiring**
- **A neutral wire in every switch box** (Zel, 2026-12-01): where a box has none, the electrician brings one. For a module that only reads buttons: from the socket below. For a shutter switch: the next line. Why: every switch gets a Shelly module, and most modules need a neutral. The kinds without one draw power through the lamp, need a minimum load and do not suit smart bulbs.
- **Shutter switches: a blue wire is pulled** (Zel, 2026-12-06, option A). Why: the voltmeter found no neutral there, all three wires are in use (phase, up, down), and the earth wire must never serve as a neutral. The wire comes down the existing pipe from the box the brown wire comes from, so it is the same circuit whatever its number.
- **Same circuit** (Claude's rule, 2026-12-01): a module takes phase and neutral from the same circuit. Why: a breaker cuts only the phase, so a borrowed neutral can carry current while its own breaker is off; it carries the current of two circuits and no breaker guards it; and the safety switch (RCD) trips. So a module that only reads buttons may use the socket below; one that switches a lamp, fan or shutter uses its own lighting circuit.
- **A new outlet on a concrete wall starts at the existing wire above its feeding box** (Zel, 2026-12-06), where that is a shorter cut than from the box. Why: the electrician says a wire runs straight up from every box. living-led-strip-1, now fed from the nearer living-socket-5, needs about 30 cm of cutting instead of 1.8 m. The joint is the electrician's choice ([rules](README.md#rules)). In drywall nothing changes: the cable runs in the hollow.
- **Module behind the switch** (Zel, 2026-11-30). Why: the measured boxes are 50–80 mm deep. A module works behind any switch brand: the switch only closes a contact.
- **Shelly Dimmer Gen3, not Gen4** (Zel, 2026-12-03). Why: the Gen4 was sold out. Without a neutral the Gen3 needs an extra part (bypass) under 20 W; with a neutral it does not.
- **GU10 lamps: plain dimmable bulbs behind a dimmer** (Zel, 2026-11-30, option B). LEDARE is not sold at IKEA Croatia: SOLHETTA is the local bulb.

**Switches**
- **Every switch is VIMAR Neve Up push-buttons, with the Shelly module behind** (Zel, 2026-12-07). Why: a Shelly front is one 70 × 70 mm square: it cannot share a box with a socket, and two side by side need two frames. VIMAR is modular, narrow pieces under one plate, and matches the sockets. Modules, functions, positions and wiring did not change. Colour: carbon matt where people touch, white above eye height (Zel, 2026-12-16, [HRN039](../issues/done/HRN039-colour-of-the-vimar-buttons-and.md)).
- **All 10 shutter switches are replaced by VIMAR 09062** (Zel, 2026-12-07, option B; 120 € at Art Rasvjeta). The ones in the walls stay where they are pressed; the new ones spring back, and only one of the two can be pressed at a time.
- **Neve Up stays; no change to VIMAR Linea** (Zel, 2026-12-08). Zel's brother proposed Linea because the shutter switch they pressed in the flat stays down. That is the switch in the walls today, very likely the 09060. The 09062 on our list looks the same and springs back.
- **A free module gets a blank cover** (Zel, 2026-12-07), not a second pair of buttons.
- **living-switch-1 keeps its 4-module box** (Zel, 2026-12-07). Why: one pair uses one module, so the Shelly i4 lies behind the three free ones. A bigger box was planned only because the module did not fit behind a Shelly front.
- **The Terrace pair of the Living room is at living-switch-2** (Zel, 2026-12-07): the box has 3 modules or more.
- **Bed buttons: VIMAR 09066 in the box of the bedside socket** (Zel, 2026-12-02). Zel wants the same on both sides. The Kid room and Guest room have none: small rooms.
- **masbed-switch-1** (Zel on site, 2026-12-07): two shutters and the Balcony lantern, in a 3-module box. The lantern keeps its VIMAR switch. Its wire is in this box, so the switch goes straight into the lantern's Shelly 1PM Mini: no button reader (i4).
- **No switches inside the bathrooms** (Zel, 2026-12-02). Why: the white flaps there are hair-dryer sockets. So the fan button moved outside the door.
- **Fans follow presence, not humidity** (Zel, 2026-12-02): off some minutes after the person leaves. No humidity sensors.
- **Living group = Living room + Hall + Corridor** (Zel, 2026-12-01, option A). The Hall and Corridor are one open space with no door; the Living room is behind a door.
- **Plates** (Zel, 2026-12-16): Zel buys every carbon matt plate (switches, seen sockets); the builder fits them after the second painting (end of December). Why: the builder's plates are white.

**Devices**
- **No consultants** (Zel, 2026-12-06): the firms he asked had no time. Zel and Claude choose and set up the devices; the electrician wires from [`wiring.md`](wiring.md).
- **Hub in the Technical room** (Zel, 2026-12-02), not in the Corridor. Why: the drywalls around it let the radio signal through. It stands on the shelf and plugs into a double socket (Zel, 2026-12-07). A network cable from the Hall cabinet ends in a network socket by the shelf (option A). Why: Home Assistant Green has no Wi-Fi, and Home Assistant advises a cable.
- **Closet light of the Technical room on 24 V** (Zel, 2026-12-07): channel 2 of the Shelly Plus RGBW PM in the 24 V box of living-picture-light-3, behind the same drywall. Why: that box is there anyway; no 1PM Mini, no 230 V cable. The two Xana bars take 11 W (5.5 W each, Paulmann), so the 20 W power supply leaves 5 W for the closet light at 80 % load.
- **Technical room fan on a button** (Zel, 2026-12-07): its old rocker was found in tech-switch-1. A 09008 and a 1PM Mini, so it also joins "all off".
- **Living room ceiling lamps on dimmers** (Zel, 2026-12-07, option C): plain dimmable bulbs (SOLHETTA E27), a Shelly Dimmer Gen3 per lamp behind living-switch-1: sofa, kitchen, and the dining pendant (a plain dimmable one, not the PILSKOTT, which flickers on a dimmer; Zel, option B). Two of them read both pairs. Why: Zel wants the old wires to switch the lamps, not smart bulbs on constant power. Not chosen: A smart bulbs behind relays that stay on; B plain bulbs on relays, on and off only. living-ceiling-light-1 is deleted: it was a junction box. Code never reused.
- **hall-switch-2: the pair works the Hall and Corridor spots** (Zel, 2026-12-07), not the Living group. A setting in Home Assistant: it can change later without wiring.
- **Matter and Wi-Fi first** (Zel, 2026-12-02). So the LED strips got Wi-Fi dimmers (Shelly Plus RGBW PM) instead of Zigbee ones.
- **Presence sensor on a USB-C box** (Zel, 2026-12-03). Why: any USB-C sensor can replace it later.
- **Presence sensor upright, never on its side** (Zel, 2026-12-12). Why: Shelly knows only wall, corner, shelf and upside down (180°). Turned 90°, the radar would likely read left-right as up-down, so people and zones would land in the wrong place. Where it must look sideways: the corner adapter.
- **Sensors at 230, not 200** (Zel, 2026-12-07): up to the door frames. Not in the bathrooms.
- **Bathroom sensor on the mirror outlet** (Zel, 2026-12-07, option A): the sensor sits on that box, the mirror hangs under it. The mirror wire is joined to the phase at the door box, and a Shelly 1PM Mini in the mirror box switches the mirror. Why: no new hole in the tiles, no cable behind the mirror, and the sensor sees the room over the mirror.
- **Bathroom door boxes keep the 2PM and the 1PM Mini** (Zel, 2026-12-07): Zel wants a separate fan button. ▲, ▼ and the fan button need three inputs; two 1PM Minis have two. Channel 2 of the 2PM is now free.
- **living-presence-1 on the entrance drywall** (Zel, 2026-12-03). Why: the first spot, above living-switch-2, was concrete and clashed with the Canadair picture. It needs a 45° wedge because the sensor's plate only screws flat.
- **Night lights plug in** (IKEA MÖRKRÄDD, not the Xiaomi battery lights; Zel, 2026-11-30). The Corridor and the middle of the Hall had no socket: hence hall-socket-1.

**Picture lights**
- **Paulmann Xana, 24 V** (Zel, 2026-12-01): socket → 24 V power supply → Shelly Plus RGBW PM → thin 24 V cable → lamp. The Shelly Dimmer only dims 230 V.
- **Power supply in a flush box beside the feeding socket**, not a plug-in adapter behind the sofa (Zel, 2026-12-01). Why: only a thin cable goes up the wall, no big hole behind the lamp, and the power supply can be replaced.
- **The east painting has its own box**, not a long groove from the TV corner (Zel, 2026-12-01).

**Lights**
- **Paintings get picture lights** (Zel, 2026-11-19). Why: up/down GU10 cylinders are "not good for paintings".
- **living-picture-light-3, no ceiling spots** (Zel, 2026-11-26). Why: the AC unit hangs above the Canadair picture; ceiling spots lit its underside and spilled onto the dining table.
- **masbed-wall-light-1 on the drywall to the Master bathroom** (Zel, 2026-11-28). Why: easier to fit than on the concrete north wall.
- **tech-wall-light-1 on the south wall** (Zel, 2026-11-19). Why: on the east wall it was in the way of the Terrace door; the Kid room socket that feeds it is behind the south wall.
- **living-led-strip-2 one third of the cabinet depth from the wall** (Zel, 2026-11-19). The reviewer proposed the front edge.
- **Smart modules behind normal push buttons, not wall dimmers** (Zel, 2026-11-28). Why: plain bulbs, one app. IKEA sells no in-wall relay or dimmer, so the modules are another brand.
- **Which lamp on which dimmer** (Zel, 2026-12-12; [rule](smart-home.md#lamp-rule)). Why: the Shelly Plus RGBW PM gives out 24 V DC, so a lamp with its own 230 V transformer cannot go on it; no Shelly dims a constant-current (mA) transformer.
- **Wall-light dimmer behind its feeding socket** (Zel, 2026-12-16, [HRN024](../issues/done/HRN024-where-each-wall-light-dimmer-sits.md) option A): 9 wall lights, 8 sockets; kid-socket-3 holds two. Why: no new hole at the lamp, the dimmer is reached by taking the socket out, and no lamp is in hand to prove that its base or a box under it would hold the dimmer. A socket box too shallow and not deepened: a round box at that lamp only.
- **Wall display on a round Ø60 box, at least 40 mm deep** ([HRN026](../issues/done/HRN026-box-type-and-depth-for-the-wall.md)): from the display's manual (power base about 25 mm deep, L and N only).
- **Colour** (Zel, 2026-11-27): ambient lights 2700 K; ceiling lights may be 3000 K; colour quality CRI 90 or better. Check a new bulb or lamp against it.

## Looked at and not chosen
- **Wall-light dimmer in a new box at the lamp, or inside the lamp's base** (HRN024 B, C; 2026-12-16): one more hole per lamp and NYMÅNE's 7 cm base may not cover it; no lamp in hand for C.
- **Shutter module at the motor end** (2026-12-06): no new wire. Dropped because the buttons of a Shelly front are rated for 12 V DC / 18 V AC and would have sat metres from the module on 230 V wires. VIMAR buttons take 230 V: look at it again if a blue wire cannot be pulled somewhere.
- **living-led-strip-1: power supply in the TV unit, Shelly up at the shelf** (A, 2026-12-17): only 2 wires up and better Wi-Fi; the electrician chose B, everything in the TV unit, easy to reach.
- **living-led-strip-1: 230 V up to a joint at shelf height** (chosen 2026-12-06, dropped 2026-12-17): a cut in the concrete wall and the power supply hard to reach behind the shelf lip.
- **Freelight Matisse 45 picture light:** colour quality (CRI) not given; it has its own dimmer on the lamp, so a Shelly could only switch it.
- **Shelly Wall Switch fronts** (chosen 2026-12-01, dropped 2026-12-07): one size, own frames, and the 2-button front has its buttons side by side, not one above the other. Zel buys one 2-button and one 4-button front to try.
- **Keeping the shutter switches that are in the walls** (2026-12-07): no cost, and a Shelly 2PM takes stay-put switches. Zel chose new push-buttons.
- **A second pair of buttons on a free module** (2026-12-07), for example Terrace lights at living-switch-1: Zel chose blank covers.
- **VIMAR Linea** (Zel's brother, 2026-12-08): flat keys that stay level. Its frames and plates do not fit Neve Up: 19 boxes would need new ones, and the switches would no longer match the sockets. About 250–300 € more.
- **Presence sensor turned 90° on its holder instead of the corner adapter** (Zel's brother's question, 2026-12-12): no such mounting in Shelly's guide; see Decisions.
- **VIMAR half-buttons 09755.2:** they belong to Vimar's wireless range.
- **Explore Long reading light** (one bulb, shielded): Zel chose NYMÅNE up/down (2026-12-04).
- **Removed, codes never reused** (Zel): masbed-floor-lamp-1, masbed-socket-5, living-floor-lamp-1, living-table-lamp-1, kid-button-1, guest-button-1, corridor-hub-1.
- **Corridor niche:** one ceiling puck; vertical strips behind the shelves; a small downlight under each shelf. Chosen: a profile under each shelf's front edge (Zel, 2026-11-19).
- **One wide-beam (60°) light centred over the desk**, Kid room and Guest room (2026-11-28): Zel went back to the earlier layout the next day.
- **Switched sockets for floor and table lamps** (2026-11-29): such lamps are smart themselves and use plain sockets.
- **Two complete lighting designs by reviewer agents** (2026-11-26): Zel took single points only: strip strengths, lit mirrors, colour rules.

## Facts checked once

**Electrical plan** (private)
- Technical text p. 22, rooms p. 56, circuits p. 62.
- Board +RS2 (drawing p. 62, text pp. 21–24; read 2026-12-06): one phase, 230 V, main breaker C50. Two safety switches (RCD) of 63 A, 30 mA, two poles: Q1 for F1–F8, Q2 for F11–F19, each with its own neutral bar. Every circuit is drawn as its own three-wire cable (phase, neutral, earth). The breakers are drawn with one pole: they cut only the phase. The text does not mention sharing a neutral; it asks for a neutral and an earth wire beside the phase "for each consumer".
- It gives no box depth, no master switch and no wire counts, so it does not say whether a switch box has a neutral. Usual practice here: only phase and the switched wire.
- Shutters: 14 outlets, switches at 8 places.
- hall-switch-2 ([HRN007](../issues/done/HRN007-does-the-switch-by-the-front-door-cut.md): yes, it cuts the ceiling circuits; bridged): p. 56 shows it as one of two switches for the same light, the other at hall-switch-1.

**On site**
- Neutral test, power off: two wires (three behind two rockers) and no blue wire = no neutral. A blue wire can usually be pulled through the pipe from the nearest junction box. A blue wire in a shutter switch box can be a direction wire: living-switch-3.
- Where each box takes its neutral: column Feed in [`boxes.md`](boxes.md). living-switch-1 and hall-switch-2 are on F1 and F2 there. If the tester finds no neutral in them: their module only reads buttons, so it may take phase and neutral from the socket below (living-socket-1; hall-socket-2, F17 on the plan).
- **Smart lock (Nuki), checked 2026-11-25:** possible with the Smart Lock Ultra (own cylinder), or the Pro on a new cylinder with emergency function. First ask the door maker whether a new cylinder keeps the door's security and fire rating.

**Devices** (web, 2026-11-29 to 2026-12-03)
- Shelly Dimmer Gen3: 38×42.5×16.5 mm (shelly.com, 2026-12-06).
- **Shelly Wall Switch fronts** (shelly.com and the Shelly forum, 2026-12-06 and 2026-12-07): buttons rated 12 V DC / 18 V AC, 50 mA; listed for the Plus and Gen3 modules, and of Gen4 only the 1 and 1PM. No box uses one.
- The screws of each module: [`wiring.md`](wiring.md).
- Shelly Presence Gen4: best 2 m high, tilted about 15°; sees 140°; finds a still person up to 3 m. Mirrors make false readings behind the wall: its room-boundary setting removes them.
- Shelly Presence Gen4 ([Shelly guide](https://kb.shelly.cloud/knowledge-base/shelly-presence-gen4), 2026-12-12): mounted on a wall, in a corner (90° view, 45° to each wall) or on a shelf; "Flipped mounting" = upside down (180°); no 90°. The holder tilts up and down only. Only its own inside temperature, no room temperature or humidity. Power 5 V, 1 A over USB-C, 2.5 W; Shelly warns against fast chargers and multi-port chargers.
- Shelly Gen4 modules run Matter or Zigbee, one at a time, plus Wi-Fi.
- **Buzz when dimmed** (shelly.com and forums, 2026-12-06). LED strips: the Shelly Plus RGBW PM switches the 24 V 833 times a second, and a power supply can whine at that rate; its "High frequency mode" (22 kHz) is made against this. A smaller power supply does not help. GU10 bulbs: the Shelly Dimmer Gen3 cuts the mains wave (trailing edge); a buzz depends on the bulb. No report found for SOLHETTA: [try one](../OPEN-DECISIONS.md#d16).
- Home Assistant Green has no Zigbee or Thread radio. IKEA's KAJPLATS bulbs are Matter over Thread, so they go through the DIRIGERA. The Connect ZBT-2 stick does Zigbee or Thread, one at a time.
- VIMAR 09066 (data sheet): 22.3 mm wide, box at least 35 mm deep.
- **VIMAR Neve Up parts** (vimar.com, in a browser, 2026-12-07): 09066 two independent push-buttons · 09062 two push-buttons with arrows, locked against each other · 09008 one push-button (09008.2: the same, 2 modules wide) · 09041 blank module. All white; ".CM" = matt black. Not read: the depth of 09062 and 09008. No prices there.
- **Stay-put or spring-back** (vimar.com, 2026-12-08): Neve Up 09060 = "2-way switch with directional arrows and central OFF position": it stays pressed. 09062 = "two interlocked push buttons with directional arrows": it springs back. Linea: 30062.B is the same kind as the 09062; 30061.B is one key that springs back to the middle, 30066.B two independent push-buttons, 30008.B one push-button.
- Xana manual: plain 24 V lamps are chained behind Paulmann's own dimmer box, so another 24 V dimmer should work.
- vimar.com and shelly.com refuse automated page reads: use a browser.

- **Shelly 2PM as a shutter module** (Shelly's page for the 2PM Gen4, through a web search, 2026-12-07): with two inputs ("dual") it takes two push-buttons or two stay-put switches.

**Background for open decisions**
- Remotes ([13](../OPEN-DECISIONS.md#d13)): IKEA RODRET and SOMRIG take 1 AAA, STYRBAR and BILRESA 2 AAA; none takes one AA. A: RODRET with a rechargeable battery. B: battery-free switches (EnOcean, or Zigbee Green Power such as Friends of Hue). C: keep looking.
- Dining ([1](../OPEN-DECISIONS.md#d1)): moving the table all the way leaves about 67 cm between the north chairs and the kitchen worktop; half way, about 90 cm.

**Scripts**
- `scripts/data.py` reads the model file itself (`Home.gen.xml` can be stale until a commit). Run alone, it checks the tables against the model.
- It finds tables by heading and column name ("Terms" in `README.md`, "Short name" in `smart-home.md`, "Walls" in `02-as-built/README.md`): do not rename them.
- `scripts/wiring.py` finds a module by the table column "Terminal" in [`wiring.md`](wiring.md), and the rules by the heading "Rules". A section title is "what: product".
- `scripts/rooms.py`: an existing box is an "as built" item of the model. `tap()` decides where a new cable starts at an existing wire. `front_kind()` reads the modules of a switch plate from the column "Front" of `boxes.md`, left to right, by the part numbers in `MODS`; `sheets.py` draws the same modules on the cut-out.
- `scripts/sheets.py --again <list>` writes `print-again.gen.pdf`: only the listed cut-outs and pages. The list is typed by hand; the script does not find what changed. The file is not rebuilt by a normal run: after the next change of the print file, write it again or delete it.
- `scripts/sheets.py`: the plate of the two bed-button boxes is not in the model (drawn 120 × 80 mm). Zel accepted the assumed size (2026-12-04); check it against the real plate.

## Log
New entries go here, newest at the bottom: date, what, why, what's next.

### 2026-12-04: the repo was simplified
- One row per light in `lights.md` and per box in `boxes.md`. Why: the same fact stood in up to five files.
- `scripts/rooms.py` writes the room pages and `scripts/sheets.py` the print file, both through `scripts/data.py`.
- Wall material comes from the model: a room of the flat behind a wall = drywall, anything else = concrete. A wall checked on site goes in the Walls table of `02-as-built/README.md`.
- The Hall and Corridor are one room in the model; `data.py` splits it.
- Cut-outs are at real size only for boxes; a lamp gets an outlet mark (Zel, 2026-12-04). Sensors, the display and the 24 V box covers count as boxes (Zel agreed, 2026-12-04).
- The 57 points for the electrician = 26 new + 11 waiting + 20 existing that change.

### 2026-12-04: check after the simplification
- Six reviewers answered the same questions as before the simplification. Their findings are fixed here or listed in [`OPEN-DECISIONS.md`](../OPEN-DECISIONS.md) (27 to 30, and the site visit list).
- **Corners:** a distance now starts at a corner the worker sees. Before, the wall beside the Hall → Living room door was measured from a point behind the door.
- **Drawings:** a band under the ceiling shows drywall or concrete; a new cable is blue inside drywall and brown where it is cut into concrete; a wall is sampled every 2 cm.
- **Print file:** a first page (how to use, colours, rules, walls to repair before painting, list of sheets, small plan). Bed buttons are cut out with the plate of their socket.
- **Circuits:** F19 added (dryer and Guest bathroom socket); F18 also feeds the Master bathroom socket. From the numbers on the electrical plan; check with a tester.
- **Put back** after the shortening cut too much: what each module does at hall-switch-3 and masbed-switch-3, which neutral a switching module takes, the full "all off" list, the "detached" and "cover" settings, the relay for Terrace lamps that cannot be dimmed.
- **Wiring terms** (neutral, phase, shutter …) get the worker's word the first time on a page: table "Terms" in the [README](README.md#terms).
- Steps with the same lights are one line on a room page.

### 2026-12-06: Zel's notes on the printout
- **Black and white:** blue and brown cables, and three of the four dots, gave the same grey. Now the shape of a dot and the pattern of a line carry the meaning; the colours stay.
- **Shutter switches:** no neutral in the boxes (voltmeter). A blue wire is pulled to each of the eight.
- **Existing wires** (the electrician): drawn above every existing box. Four outlets on concrete now start at one: living-led-strip-1, kid-wall-light-2 and -3, guest-wall-light-1.
- **New page [`wiring.md`](wiring.md)**, with a drawing per module, also in the print file. Why: no consultants, and the electrician has not worked with Shelly.
- **"Is the neutral not shared anyway?"** (Zel's brother): only in the board, and there in two groups, one per safety switch ([circuits](smart-home.md#circuits)). The "same circuit" rule stays.
- **LED strips at full are 2 to 4 times the design brightness** (Zel's brother). They are dimmed; the limit is not in `lights.md` yet: [open decision 31](../OPEN-DECISIONS.md#d31). His wish for a line per strip on the printout: [32](../OPEN-DECISIONS.md#d32).
- **Next:** the detector and the breaker test on site ([site visit list](../OPEN-DECISIONS.md)); the front with each module on the day the parcel arrives.

### 2026-12-07: masbed-switch-1, on site
- Zel in the flat: the balcony door has 2 shutters, not 3, and the third switch in the box switches the Balcony lantern.
- The box keeps its VIMAR switches; 2 × Shelly 2PM for the shutters and the lantern's 1PM Mini behind them. One i4, one 2PM, two fronts and a 2-gang frame fewer: about 74 € less.
- **Next:** the depth of this box.

### 2026-12-07: VIMAR push-buttons in every switch box
- Zel was not satisfied with the Shelly fronts: not modular, one fixed size, two side by side need two frames. Why they were chosen on 2026-12-01 is not recorded.
- His choices: every shutter switch is replaced (09062), blank covers on free modules, living-switch-1 keeps its box, white, the Terrace pair stays at living-switch-2.
- In the tables: 11 × 09066, 10 × 09062, 3 × 09008, 3 blank covers at living-switch-1. The room pages and the cut-outs draw the plate with its modules.
- Still 57 points: living-switch-1 is now an existing box that changes, not a new box.
- **Assumed, not measured:** a switch box without a number has 2 modules (the photos show square carriers). The plate widths in the model and the 10 more blank covers on the shopping list follow from that.
- **Next:** Zel's photos of the boxes (modules, depth) → `boxes.md`, the plates in the model, the blank covers. One 09066 and one 09062 with a module in a real box, before the bulk order ([open decision 16](../OPEN-DECISIONS.md#d16)).

### 2026-12-07: a small file to print again
- Zel had printed the file before the change to VIMAR. Compared card by card: 17 cut-outs changed, all switches; no number, height or distance changed.
- [`print-again.gen.pdf`](print-again.gen.pdf), 10 pages: the first page, wall sheet 3 (living-switch-1 is no longer a new box), the 17 cut-outs on 4 sheets, the wiring pages.
- Not in it: 15 wall sheets where only the product name in a table row changed.
- **Next:** when the boxes are measured, some plate widths change: write the file again with those codes.

### 2026-12-07: Zel's site notes on the cut-outs
- Zel stuck the old cut-outs on the walls and wrote on them; 26 photos, now in [`02-as-built/photos/`](../02-as-built/photos/).
- Applied: 6 sensors up 30 cm, the Hall one on a 45° wedge; hall-switch-3 moved to the door, hall-switch-2 3 cm lower; one wide mirror in the Master bathroom (masbath-mirror-light-2 deleted; open decision 14 settled as C); both bathroom sensors on the mirror outlet; double sockets in the Technical room; the closet light on 24 V; the fan button at tech-switch-1; kid-wall-light-1 at the height of the desk lights; module counts and blank covers from the photos.
- 58 points: the second mirror is gone; the two Technical room sockets are new boxes. tech-hub-1 is a network socket only (decision 23, A).
- [`print-again.gen.pdf`](print-again.gen.pdf) holds the changed pages.
- **Next:** choose the dimmable pendant; the round cover above living-led-strip-2, to be measured.

### 2026-12-08: Linea looked at, energy meter
- Zel's brother wrote that the Neve Up shutter switch is "mechanical" and that Linea is needed. Checked in Vimar's catalogue: the switch in the walls and the 09062 are two different parts. Zel keeps Neve Up.
- A Shelly Pro 3EM for the fuse board is on the shopping list (Zel's brother). It has no code: it is not a wall box. What it measures and who wires it: [open decision 38](../OPEN-DECISIONS.md#d38).
- The room pages got new shop links; in [`print.gen.pdf`](print.gen.pdf) only the date changed: nothing to print again.
- **Next:** one 09062 with a Shelly 2PM in a real box ([open decision 16](../OPEN-DECISIONS.md#d16)); read the code on the back of a shutter switch when one is out.

### 2026-12-12: lamp rule, sensor upright, room temperature
- The rule for which lamp goes on which dimmer is in [smart-home.md](smart-home.md#lamp-rule) (Zel: the Shelly 24 V dimmer works only with 24 V lamps).
- The presence sensor is mounted upright; the corner adapter stays for living-presence-1 and hall-presence-1.
- Filed: [HRN040](../issues/HRN040-presence-sensor-above-its-box-or.md) (sensor stuck on its box, Zel's brother), [HRN041](../issues/HRN041-photos-the-thermostats-their-back-the.md) (thermostat photos), [HRN042](../issues/HRN042-room-temperature-and-humidity-in-home.md) (room temperature in Home Assistant).
- **Next:** Zel's photos for HRN041; then HRN042.

### 2026-12-16: electrician day 1, HRN024, HRN026
- New page [`electrician-day-1.md`](electrician-day-1.md): what to say, ask and photograph on 2026-12-17.
- HRN024 A written into [`boxes.md`](boxes.md) (8 feeding sockets: "Behind" and work "existing box"), [`wiring.md`](wiring.md), [`smart-home.md`](smart-home.md). The dimmers stay counted once, in `lights.md`.
- HRN026: living-display-1 no longer waits.
- **Next:** the model changes of the [plan](../plan-electrician-visit.md) (desk, sensors, colours), then the Shelly page.

### 2026-12-16: presence sensor on the blank cover
- [HRN040](../issues/HRN040-presence-sensor-above-its-box-or.md) B: the 8 sensor rows of [`boxes.md`](boxes.md), the front drawing (`rooms.py`), [`smart-home.md`](smart-home.md). Boxes do not move. Cable 10 cm, angled.
- **Next:** the test of the USB-C outlet with a sensor ([HRN016](../issues/HRN016-buy-and-try-one-sample-of-each.md)).

### 2026-12-16: Shelly page, cut-outs with "Behind"
- New [Shelly page](https://zsvedic.github.io/Hrneticka-flat/05-works/shelly-modules.html): the five modules by box colour, a mnemonic each, and which goes behind which front. Pictures cut from Zel's photo of the boxes.
- Print file: the module table moved to the front, by room, with dots in the module's colour. Each box cut-out shows "Behind:" with the same dots (or "nothing") and the VIMAR part number under each module; a sensor cut-out shows "USB-C" and "blank", with the sensor on the blank half. Room pages: the same dots in "Behind it".
- The 8 sockets that feed a wall light are now "existing, changes": they get a cut-out. Points for the electrician 58 → 66 (and living-display-1 no longer waits). Dimmers still 15.
- **Next:** new cut-outs are printed only if Zel asks; until then he moves the two Kid room desk-light cut-outs by hand.

### 2026-12-16: Zel's answers before day 1
- hall-switch-2 cuts the ceiling circuits today: bridged, push-buttons instead ([HRN007](../issues/done/HRN007-does-the-switch-by-the-front-door-cut.md)).
- Wired network wanted in the Living room (TV + intercom), Kid room and Guest room, not the Master bedroom. With the router in the Technical room that needs a second cable back to the Hall cabinet; the network box itself still waits for the electrician (plan topic B).
- Rule for the electrician: a box with a Shelly behind is 60 mm deep or more (button 35 mm + module about 20 mm + wires). The do-not-drill points are named by code, not only by the square: the pictures come last.

### 2026-12-17: network, Wi-Fi for now
- tech-hub-1: no network socket, no box; the hub stands by the UniFi on the shelf, on a 5-port switch. Why: Zel, 2026-12-17 ([03-design](../03-design/README.md)).

### 2026-12-17: TV shelf power in the TV unit
- living-led-strip-1: power supply and Shelly RGBW PM in the TV unit, plugged into living-socket-5; a 4-wire 24 V cable (+ and one − per light: strip, pucks, picture light) up behind the wooden TV panel. No new outlet, no work in the wall: one cut-out less. Why: the electrician's idea, Zel agreed on site.
- Site answers so far ([HRN015](../issues/HRN015-site-visit-list.md)): hall-switch-1 is 5.5 cm deep; old light-switch boxes have no neutral (the blue wire is the switched phase). Claude advised against using the green-yellow wire as neutral: pull a blue wire. **Next:** questions 4–10 from the chat when Zel is back in the flat.

### 2026-12-17: works in two phases
- The chief electrical engineer: the building's certificate may fail if a sampled flat shows big changes. Before Christmas only boxes (drywall), a few concrete outlets, a neutral to each switch box, blank covers; Shelly, fronts and the rest after the inspection ([HRN047](../issues/HRN047-works-in-two-phases-before-and-after.md)). Marked on the room pages and the print file: a new outlet in concrete says AFTER THE INSPECTION (3 today: kid-wall-light-2, -3, guest-wall-light-1); `now:` in the Work column takes one back to phase 1. **Next:** the electrician's list of what he does now.

### 2026-12-17: bed boxes and the fuse board
- masbed-socket-2 is 2 modules and 6 cm deep: the narrow socket, the bed buttons and the dimmer fit as planned.
- The rocker in masbed-socket-1 is two-way with masbed-switch-2 (ceiling lamp): its wires are joined through in both boxes, so the smart bulb always has power. Why: the bed buttons replace that rocker.
- The open board confirms two safety switches, F1–F8 and F11–F19, one phase; there is room for the energy meter ([HRN038](../issues/HRN038-energy-meter-shelly-pro-3em-what-it.md)).

### 2026-12-18: kitchen strip fed from the west wall box
- living-led-strip-2: power supply and dimmer in the corner wall cabinet, fed by the existing cable living-cable-end-1, not living-socket-7 (Zel, A). Why: the box sits behind the backsplash; this uses its cable and keeps the supply out of sight. Not chosen: B, the strip stays on living-socket-7.
- Room pages and sheets regenerated after Zel's phone measurements (Guest room, Technical room, Master bedroom).

### 2026-12-18: terrace lamps
- terrace-wall-light-1, -2: most likely GU10 (Zel's photo), so each gets a dimmable SOLHETTA GU10 and the Shelly Dimmer stays. Not chosen: a plain relay (only if the lamp has no GU10).

### 2026-12-18: switch box depths
- Zel measured 8 boxes: all 2 modules; 4 to 9 cm deep. 5.5 cm takes the buttons and one module (as at hall-switch-1).
- masbed-switch-3 (5.5): the fan's 1PM Mini goes to the fan, as planned for a shallow box.
- masbed-switch-2 (4): no module fits: [HRN049](../issues/HRN049-masbed-switch-2-is-only-4-cm-deep.md).

### 2026-12-18: a neutral in every switch box
- living-switch-1, hall-switch-1, -2, -3 and tech-switch-1 now say "pull a blue wire" too, like the shutter boxes. Why: Zel found no neutral in any switch box; their modules (Dimmer Gen3, i4, 2PM, 1PM Mini) all need one.

### 2026-12-18: the last switch box depths
- hall-switch-2, kid-switch-2: 8.5 cm, fine. hall-switch-3, tech-switch-1: 5.5 cm, so their fan modules go to the fans.
- masbed-switch-1: 5 cm in plasterboard, three modules: swap for a deeper plasterboard box (easy in plasterboard).
- masbed-switch-2: its i4 moves to masbed-socket-3 below (Zel picked A in HRN049).
