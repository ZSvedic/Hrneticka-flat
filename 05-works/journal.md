# 05-works: journal

Why things are the way they are in this folder. The full journal up to 2026-12-04 (every step, every version): [old journal](https://github.com/ZSvedic/Hrneticka-flat/blob/44eab2904cb3888c03ccbbf9d32c9d03516c112d/05-works/journal.md).

## Decisions in force, and why

**Wiring**
- **A neutral wire in every switch box** (Zel, 2026-12-01): where a box has none, the electrician brings one. For a module that only reads buttons: from the socket below. For a shutter switch: the next line. Why: every switch gets a Shelly module, and most modules need a neutral. The kinds without one draw power through the lamp, need a minimum load and do not suit smart bulbs.
- **Shutter switches: a blue wire is pulled** (Zel, 2026-12-06, option A). Why: the voltmeter found no neutral there, all three wires are in use (phase, up, down), and the earth wire must never serve as a neutral. The wire comes down the existing pipe from the box the brown wire comes from, so it is the same circuit whatever its number.
- **Same circuit** (Claude's rule, 2026-12-01): a module takes phase and neutral from the same circuit. Why: a breaker cuts only the phase, so a borrowed neutral can carry current while its own breaker is off; it carries the current of two circuits and no breaker guards it; and the safety switch (RCD) trips. So a module that only reads buttons may use the socket below; one that switches a lamp, fan or shutter uses its own lighting circuit.
- **A new outlet on a concrete wall starts at the existing wire above its feeding box** (Zel, 2026-12-06), where that is a shorter cut than from the box. Why: the electrician says a wire runs straight up from every box. living-led-strip-1, now fed from the nearer living-socket-5, needs about 30 cm of cutting instead of 1.8 m. The joint is the electrician's choice ([rules](README.md#rules)). In drywall nothing changes: the cable runs in the hollow.
- **Module behind the switch** (Zel, 2026-11-30). Why: most boxes take the buttons and one module; a module works behind any switch brand: the switch only closes a contact.
- **A box too shallow for its modules** (Zel, 2026-12-18; depths in [`boxes.md`](boxes.md)): at 5.5 cm a box takes the buttons and one module, so a fan's 1PM Mini sits at the fan (hall-switch-3, masbed-switch-3, tech-switch-1). masbed-switch-2 (4 cm) has none: its i4 sits behind masbed-socket-3 below ([HRN049](../issues/done/HRN049-masbed-switch-2-is-only-4-cm-deep.md) A). masbed-switch-1 (5 cm, plasterboard, three modules) is swapped for a deeper plasterboard box.
- **Shelly Dimmer Gen3, not Gen4** (Zel, 2026-12-03). Why: the Gen4 was sold out. Without a neutral the Gen3 needs an extra part (bypass) under 20 W; with a neutral it does not.
- **GU10 lamps: plain dimmable bulbs behind a dimmer** (Zel, 2026-11-30, option B). LEDARE is not sold at IKEA Croatia: SOLHETTA is the local bulb.

**Switches**
- **Every switch is VIMAR Neve Up push-buttons, with the Shelly module behind** (Zel, 2026-12-07). Why: a Shelly front is one 70 × 70 mm square: it cannot share a box with a socket, and two side by side need two frames. VIMAR is modular, narrow pieces under one plate, and matches the sockets. Modules, functions, positions and wiring did not change. Colour: carbon matt where people touch, white above eye height (Zel, 2026-12-16, [HRN039](../issues/done/HRN039-colour-of-the-vimar-buttons-and.md)).
- **All 10 shutter switches are replaced by VIMAR 09062** (Zel, 2026-12-07, option B; 120 € at Art Rasvjeta). The ones in the walls stay where they are pressed; the new ones spring back, and only one of the two can be pressed at a time.
- **Neve Up stays; no change to VIMAR Linea** (Zel, 2026-12-08). Zel's brother proposed Linea because the shutter switch they pressed in the flat stays down. That is the switch in the walls today, very likely the 09060. The 09062 on our list looks the same and springs back.
- **A free module gets a blank cover** (Zel, 2026-12-07), not a second pair of buttons.
- **living-switch-1 keeps its 4-module box** (Zel, 2026-12-07). Why: one pair uses one module, so the modules lie behind the free ones. A bigger box was planned only because the module did not fit behind a Shelly front.
- **The Terrace pair of the Living room is at living-switch-2** (Zel, 2026-12-07): the box has 3 modules or more.
- **Bed buttons: VIMAR 09066 in the box of the bedside socket** (Zel, 2026-12-02). Zel wants the same on both sides. The Kid room and Guest room have none: small rooms.
- **masbed-switch-1** (Zel on site, 2026-12-07): two shutters and the Balcony lantern, in a 3-module box. The lantern keeps its VIMAR switch. Its wire is in this box, so the switch goes straight into the lantern's Shelly 1PM Mini: no button reader (i4).
- **No switches inside the bathrooms** (Zel, 2026-12-02). Why: the white flaps there are hair-dryer sockets. So the fan button moved outside the door.
- **Fans follow presence, not humidity** (Zel, 2026-12-02): off some minutes after the person leaves. No humidity sensors.
- **Living group = Living room + Hall + Corridor** (Zel, 2026-12-01, option A). The Hall and Corridor are one open space with no door; the Living room is behind a door.
- **Plates** (Zel, 2026-12-16): Zel buys every carbon matt plate (switches, seen sockets); the builder fits them after the second painting (end of December). Why: the builder's plates are white.

**Print file**
- **One sheet per wall, no cut-outs** (Zel, 2026-12-27, [HRN055](../issues/done/HRN055-print-file-one-dense-sheet-per-wall.md)). Why: 65 cut-outs took too long to cut and tape, and the text needed reading glasses. Now the text is 10 pt or more, in a narrow font, and the top is free for the tape. Two stages, Now and Later, because the works have two phases (HRN047).
- **Short texts are written by hand** in the columns "Now" and "Later" of [`boxes.md`](boxes.md): cutting the long cells by script lost the point.

**Devices**
- **No consultants** (Zel, 2026-12-06): the firms he asked had no time. Zel and Claude choose and set up the devices; the electrician wires from [`wiring.md`](wiring.md).
- **Hub in the Technical room** (Zel, 2026-12-02), not in the Corridor. Why: the drywalls around it let the radio signal through. It stands on the shelf and plugs into a double socket (Zel, 2026-12-07), on a small network switch beside the UniFi router: no network socket, no box (Wi-Fi for now, Zel, 2026-12-17, [03-design](../03-design/README.md#technical-room)). Why a cable to the hub: Home Assistant should not depend on the Wi-Fi.
- **Closet light of the Technical room on 24 V** (Zel, 2026-12-07): channel 2 of the Shelly Plus RGBW PM in the 24 V box of living-picture-light-3, behind the same drywall. Why: that box is there anyway; no 1PM Mini, no 230 V cable. The two Xana bars take 11 W (5.5 W each, Paulmann), so the 20 W power supply leaves 5 W for the closet light at 80 % load.
- **Technical room fan on a button** (Zel, 2026-12-07): its old rocker was found in tech-switch-1. A 09008 and a 1PM Mini, so it also joins "all off".
- **Living room ceiling lamps on dimmers** (Zel, 2026-12-07, option C): plain dimmable bulbs (SOLHETTA E27), a Shelly Dimmer Gen3 per lamp behind living-switch-1: sofa, kitchen, and the dining pendant (a plain dimmable one, not the PILSKOTT, which flickers on a dimmer; Zel, option B). Two of them read both pairs. Why: Zel wants the old wires to switch the lamps, not smart bulbs on constant power. Not chosen: A smart bulbs behind relays that stay on; B plain bulbs on relays, on and off only. The Kid room and Guest room follow since 2026-12-26 (next line).
- **A light in every room works without Wi-Fi** (Zel, 2026-12-26, [HRN054](../issues/done/HRN054-no-wi-fi-a-light-in-every-room-must.md) option A; [rule](smart-home.md#no-wi-fi)). Why: a button works without Wi-Fi only on the same module as its lamp; the i4 has no output, so the Kid room, Guest room and Terrace had no light at all. Smart bulbs there were a choice of November; nobody checked "no Wi-Fi" until Zel's brother asked. Not chosen: IKEA battery remotes (batteries, Terrace stays dark). living-ceiling-light-1 is deleted: it was a junction box. Code never reused.
- **hall-switch-2: the pair works the Hall and Corridor spots** (Zel, 2026-12-07), not the Living group. A setting in Home Assistant: it can change later without wiring.
- **Matter and Wi-Fi first** (Zel, 2026-12-02). So the LED strips got Wi-Fi dimmers (Shelly Plus RGBW PM) instead of Zigbee ones.
- **Presence sensor on a USB-C box** (Zel, 2026-12-03). Why: any USB-C sensor can replace it later.
- **Presence sensor upright, never on its side** (Zel, 2026-12-12). Why: Shelly knows only wall, corner, shelf and upside down (180°). Turned 90°, the radar would likely read left-right as up-down, so people and zones would land in the wrong place. Where it must look sideways: the corner adapter.
- **Sensors higher, level with the tops of the door frames** (Zel, 2026-12-07). Not in the bathrooms.
- **Bathroom sensor on the mirror outlet** (Zel, 2026-12-07, option A): the sensor sits on that box, the mirror hangs under it. The mirror wire is joined to the phase at the door box, and a Shelly 1PM Mini in the mirror box switches the mirror. Why: no new hole in the tiles, no cable behind the mirror, and the sensor sees the room over the mirror.
- **Bathroom: a 2PM for the lights, a 1PM Mini for the fan** (Zel, 2026-12-07): Zel wants a separate fan button. ▲, ▼ and the fan button need three inputs; two 1PM Minis have two. Channel 2 of the 2PM is free. The 1PM Mini sits at the fan (above).
- **living-presence-1 on the entrance drywall** (Zel, 2026-12-03). Why: the first spot, above living-switch-2, was concrete and clashed with the Canadair picture. It needs a 45° wedge because the sensor's plate only screws flat.
- **living-led-strip-1: power supply and dimmer in the TV unit** (2026-12-17, the electrician's B, Zel agreed): plugged into living-socket-5, a 24 V cable up behind the TV panel. Why: no work in the wall, easy to reach.
- **living-led-strip-2 fed by living-cable-end-1** (Zel, 2026-12-18, A): power supply and dimmer in the corner wall cabinet. Why: that box sits behind the backsplash; this uses its cable and keeps the supply out of sight.
- **Terrace lamps: a dimmable GU10 and the Shelly Dimmer** (2026-12-18): Zel's photo shows a closed down-light, most likely GU10.
- **Works in two phases** (2026-12-17, [HRN047](../issues/HRN047-works-in-two-phases-before-and-after.md)): before the inspection only boxes, a few concrete outlets, the neutrals and blank covers. Why: big changes in a sampled flat can fail the building's certificate.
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

- **`electrician-day-1.md` stays as a record, marked done; the root plan of that visit is deleted** (Zel, 2026-12-18, [HRN052](../issues/done/HRN052-repo-cleanup-two-points-for-zel.md) 2A). Why: parts were out of date and the open points live in HRN015.

## Looked at and not chosen
- **Wall-light dimmer in a new box at the lamp, or inside the lamp's base** (HRN024 B, C; 2026-12-16): one more hole per lamp and NYMÅNE's 7 cm base may not cover it; no lamp in hand for C.
- **Hub on a network socket by the shelf** (option A, 2026-12-07); **a second network cable back to the Hall cabinet** (2026-12-16): replaced by Wi-Fi for now (2026-12-17).
- **The fan's module in the switch box** (2026-12-07): the boxes are 5.5 cm deep (2026-12-18).
- **The kitchen strip on living-socket-7** (2026-12-18, B).
- **A plain relay for the Terrace lamps** (2026-12-18): only if a lamp has no GU10.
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
- Neutral test, power off: two wires (three behind two rockers) and no blue wire = no neutral. A blue wire can usually be pulled through the pipe from the nearest junction box. A blue wire in a switch box is a switched phase or a shutter direction, never a neutral (2026-12-17).
- Where each box takes its neutral: column Feed in [`boxes.md`](boxes.md).
- **Smart lock (Nuki), checked 2026-11-25:** possible with the Smart Lock Ultra (own cylinder), or the Pro on a new cylinder with emergency function. First ask the door maker whether a new cylinder keeps the door's security and fire rating.

**Devices** (web, 2026-11-29 to 2026-12-03)
- Shelly Dimmer Gen3: 38×42.5×16.5 mm (shelly.com, 2026-12-06).
- **Shelly Wall Switch fronts** (shelly.com and the Shelly forum, 2026-12-06 and 2026-12-07): buttons rated 12 V DC / 18 V AC, 50 mA; listed for the Plus and Gen3 modules, and of Gen4 only the 1 and 1PM. No box uses one.
- The screws of each module: [`wiring.md`](wiring.md).
- Shelly Presence Gen4: best 2 m high, tilted about 15°; sees 140°; finds a still person up to 3 m. Mirrors make false readings behind the wall: its room-boundary setting removes them.
- Shelly Presence Gen4 ([Shelly guide](https://kb.shelly.cloud/knowledge-base/shelly-presence-gen4), 2026-12-12): mounted on a wall, in a corner (90° view, 45° to each wall) or on a shelf; "Flipped mounting" = upside down (180°); no 90°. The holder tilts up and down only. Only its own inside temperature, no room temperature or humidity. Power 5 V, 1 A over USB-C, 2.5 W; Shelly warns against fast chargers and multi-port chargers.
- Shelly Gen4 modules run Matter or Zigbee, one at a time, plus Wi-Fi.
- **Buzz when dimmed** (shelly.com and forums, 2026-12-06). LED strips: the Shelly Plus RGBW PM switches the 24 V 833 times a second, and a power supply can whine at that rate; its "High frequency mode" (22 kHz) is made against this. A smaller power supply does not help. GU10 bulbs: the Shelly Dimmer Gen3 cuts the mains wave (trailing edge); a buzz depends on the bulb. No report found for SOLHETTA: [try one](../issues/HRN016-buy-and-try-one-sample-of-each.md).
- The hub (a mini PC, or the Home Assistant Green) has no Zigbee or Thread radio. IKEA's KAJPLATS bulbs are Matter over Thread, so they go through the DIRIGERA. The Connect ZBT-2 stick does Zigbee or Thread, one at a time.
- VIMAR 09066 (data sheet): 22.3 mm wide, box at least 35 mm deep.
- **VIMAR Neve Up parts** (vimar.com, in a browser, 2026-12-07): 09066 two independent push-buttons · 09062 two push-buttons with arrows, locked against each other · 09008 one push-button (09008.2: the same, 2 modules wide) · 09041 blank module. All white; ".CM" = matt black. Not read: the depth of 09062 and 09008. No prices there.
- **Stay-put or spring-back** (vimar.com, 2026-12-08): Neve Up 09060 = "2-way switch with directional arrows and central OFF position": it stays pressed. 09062 = "two interlocked push buttons with directional arrows": it springs back. Linea: 30062.B is the same kind as the 09062; 30061.B is one key that springs back to the middle, 30066.B two independent push-buttons, 30008.B one push-button.
- Xana manual: plain 24 V lamps are chained behind Paulmann's own dimmer box, so another 24 V dimmer should work.
- vimar.com and shelly.com refuse automated page reads: use a browser.

- **Shelly 2PM as a shutter module** (Shelly's page for the 2PM Gen4, through a web search, 2026-12-07): with two inputs ("dual") it takes two push-buttons or two stay-put switches.

**Scripts**
- `scripts/data.py` reads the model file itself (`Home.gen.xml` can be stale until a commit). Run alone, it checks the tables against the model.
- It finds tables by heading and column name ("Terms" in `README.md`, "Short name" in `smart-home.md`, "Walls" in `02-as-built/README.md`): do not rename them.
- `scripts/wiring.py` finds a module by the table column "Terminal" in [`wiring.md`](wiring.md), and the rules by the heading "Rules". A section title is "what: product".
- `scripts/rooms.py`: an existing box is an "as built" item of the model. `tap()` decides where a new cable starts at an existing wire. `front_kind()` reads the modules of a switch plate from the column "Front" of `boxes.md`, left to right, by the part numbers in `MODS`; `sheets.py` draws the same modules in the row of the box.
- `scripts/sheets.py` warns when: a text does not fit, a label covers a point, the modules in "Later" and "Behind" differ, the modules on the sheets and in the shopping list differ, or a point with work is on no sheet.

## Log
New entries go here, newest at the bottom: date, what, why, what's next.

- **2026-12-04:** the repo was simplified: one row per light in `lights.md` and per box in `boxes.md`; `rooms.py` writes the room pages, `sheets.py` the print file, both through `data.py`. Why: the same fact stood in up to five files. A check by six reviewers followed: distances start at corners a worker sees; trade terms in Croatian on the pages.
- **2026-12-06:** Zel's notes on the printout: black-and-white signs; a blue wire to every shutter box; existing wires drawn; new page [`wiring.md`](wiring.md). LED strips brighter than designed: [HRN031](../issues/HRN031-the-led-strips-are-brighter-than-the.md), [HRN032](../issues/HRN032-a-line-per-led-strip-on-the-room-page.md).
- **2026-12-07:** VIMAR push-buttons in every switch box; masbed-switch-1 on site; Zel's site notes on the cut-outs applied; a print-again file.
- **2026-12-08:** VIMAR Linea looked at, Neve Up stays; the energy meter on the list ([HRN038](../issues/HRN038-energy-meter-shelly-pro-3em-what-it.md)).
- **2026-12-12:** the lamp rule; the sensor upright. Filed HRN040, HRN041, HRN042.
- **2026-12-16:** page [`electrician-day-1.md`](electrician-day-1.md); wall-light dimmers behind their feeding socket (HRN024); sensors on the blank cover (HRN040); the Shelly page and "Behind" on the cut-outs; hall-switch-2 bridged (HRN007).
- **2026-12-17:** network: Wi-Fi for now; the TV shelf power in the TV unit; works in two phases (HRN047); bedside boxes and the fuse board.
- **2026-12-18:** the kitchen strip on living-cable-end-1; terrace lamps on GU10; every switch box measured: the shallow ones and HRN049; a neutral pulled to every switch box.
- **2026-12-18:** cleanup: the fan modules sit at the fan in [`wiring.md`](wiring.md) too; links to issues instead of old decision numbers; the rules in the README link to [`smart-home.md`](smart-home.md). **Next:** the room pages and the print file on the laptop ([HRN051](../issues/HRN051-laptop-tech-hub-1-marker-room-pages.md)).
- **2026-12-19:** the electrician cut the chases for living-picture-light-1, -2 (with its 24 V box), the TV shelf and kid-wall-light-2, -3 now, in phase 1: marked `now:`; the picture lights no longer wait for HRN003. He sets a new round 60 mm box beside a socket instead of enlarging it. **Next:** Zel measures ([HRN053](../issues/HRN053-measure-the-new-chases-and-boxes.md)), then the model and the drawings.
- **2026-12-26:** no Wi-Fi: dimmers instead of the i4 in kid-switch-1, guest-switch-2 and living-switch-2; plain bulbs in the Kid room and Guest room (HRN054). Pages and print file rebuilt. **Next:** the electrician's two answers ([HRN015](../issues/HRN015-site-visit-list.md)); write and test the script ([HRN016](../issues/HRN016-buy-and-try-one-sample-of-each.md)).
- **2026-12-27:** the print file made again: 27 pages instead of 53, a dense sheet per wall, one first page, one wiring page (HRN055). `print-again.gen.pdf` deleted. masbed-socket-3 is now "existing box": the i4 goes behind it, so the electrician has 66 points, not 65. **Next:** [HRN053](../issues/HRN053-measure-the-new-chases-and-boxes.md) moves some points; then run the scripts again.
- **2026-12-29:** the hub is a mini PC, not the Home Assistant Green: Domadoo could not deliver it, and Zel wants English voice commands without the cloud. **Next:** Zel asks his brother, then orders ([HRN056](../issues/HRN056-smart-home-hub-order-again-which-one.md)).
