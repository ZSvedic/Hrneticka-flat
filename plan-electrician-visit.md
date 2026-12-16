# Plan: electrician visit, topics A–J

## Context
The electrician starts all electrical work on 2026-12-17 at 09:00 (grooves and boxes first, devices later). Zel put the cut-outs on the walls and dictated ten topics on 2026-12-16. Every "decided" below is Zel's, of that date. Nothing is carried out until he says so.

## Order of work
1. **This plan into the repo:** `plan-electrician-visit.md` in the root. **With it, Zel's reading list for tonight** (see below). One commit, push to `main`, reply with the link to the reading list. Then stop. The rest runs only on "carry out" (whole or per topic).
2. **Before 09:00:** page "Electrician, day 1" (C) · HRN026 (C) · shop research (F, H) · issues: HRN040 picked B, HRN039 done, HRN024 decided A (below), HRN036 high.
3. **Model, one commit each** (`make_sh3d.py`, steps in `04-model/README.md`): desk and lights (I) · sensor on the blank cover (A) · front colours (F) · network box (B, after the electrician's answers).
4. **Pages:** Shelly page (D, E) · VIMAR page (J) · cut-outs with "Behind" dots and part numbers (E, J).
5. **Laptop issues** (`Laptop: …`) for generated drawings and the print file. Checklist of `AGENTS.md` ("Change a light or a box") for every model change; journals and `OPEN-DECISIONS.md` at the end.

**Waits for Zel or the electrician:** the three network answers (B) · the USB-C power test (A) · the tape check of the desk (I) · seen or hidden per socket (F).

## Zel's reading list for tonight (first thing produced)
The plan is written for the next agent; what Zel needs is spread over it. So: one page for a human with 40 minutes before sleep.
- **File:** a new issue, `Read before the electrician comes` (type feature, high, needs-human), so it is on the board and has a link. Written with the `kiss-pm` rules: answer first, short lines, tick boxes.
- **At most 30 minutes of reading**, a time in minutes on each part, the parts in the order Zel uses them tomorrow.
- **Links, not bare codes:** every product is a link to its shop or maker page (from `06-shopping/products.md`, or the card on the VIMAR page); every box or light code a link to its place on the room page; every issue a link to its file. Full GitHub links, so they open on the phone.
- **Nothing new in it:** each line is copied from this plan or links to the file that owns the fact.

| Part | Min | Content |
|---|---|---|
| 1. Decide tonight | 5 | HRN024, with the three options and Claude's pick |
| 2. Say to the electrician at 09:00 | 5 | the three rules (C) · what changed since the cut-outs: sensor on the blank cover (A), network low by `tech-socket-1` (B), desk lights 10 cm south (I) |
| 3. Ask him | 5 | the network questions (B) and the list of C, as tick boxes with room for the answer |
| 4. The five Shelly modules | 5 | the colour table of D and the "look at the front" table of E, with the boxes photo |
| 5. Check on site | 3 | tape 140 cm for the desk (I) · pull down one ceiling spot (G) · photos (C) |
| 6. Shopping, after the morning | 7 | the table of G as tick boxes, grouped by shop, every part a link; the questions for the VIMAR dealer (J, F); what to read on a 24 V supply's label (H) |

Not in it: the reasons, the file changes, anything Zel already decided today (one line "decided today" with the six decisions, for the record).

## HRN024: decided A, the wall-light dimmer sits behind the feeding socket
Zel, 2026-12-16, after the plan and HRN043 were pushed. Not yet written into the repo (plan mode was on).
- 9 wall lights, each with a green Shelly Dimmer Gen3 (about 4 × 4 × 2 cm) behind the socket named in the column "Feed" of `05-works/lights.md`: `masbed-wall-light-1` → `masbed-socket-4` · `masbed-wall-light-2` → `masbed-socket-1` · `masbed-wall-light-3` → `masbed-socket-2` · `tech-wall-light-1` → `kid-socket-2` · `kid-wall-light-1` → `kid-socket-1` · `kid-wall-light-2` and `-3` → `kid-socket-3` (two dimmers in one box) · `guest-wall-light-1` → `guest-socket-3` · `guest-wall-light-2` → `guest-socket-1`.
- For the electrician: no box at the lamp; from the socket only the dimmed wire goes up to the lamp. The socket box must be deep enough for the socket and the dimmer; where it is not, he deepens it or, at that lamp only, sets a round box at the lamp (Zel's fallback, from HRN043).
- Tight ones to check on site: `kid-socket-3` (two dimmers) · `masbed-socket-4` (a dimmer, plus it feeds the wardrobe strip and the wardrobe's 1PM Mini) · `masbed-socket-1` and `-2` (bed buttons in the same box).
- Changes: HRN024 `picked: A`, thread line, move to `issues/done/`, its line out of `OPEN-DECISIONS.md`. `05-works/boxes.md`: each of the 8 feeding sockets gets "Shelly Dimmer Gen3" in "Behind" (two at `kid-socket-3`) and a row if it has none; `05-works/lights.md`: "Dimmed by" stays, the count of dimmers must not double (check `shopping.py`: 15 before and after). `05-works/wiring.md`: the line "Where it sits is open" → "behind the feeding socket". `05-works/smart-home.md` and `05-works/journal.md`: the decision and why (no new hole at the lamp, reachable by taking the socket out, no lamp in hand to prove B or C). HRN043 part 1: tick A. This plan's copy in the repo: the same edits as here.
- Tell the electrician at 09:00 (add to HRN043 part 2): "the dimmer of every wall light goes behind its socket: keep those socket boxes deep".

## A) Presence sensors
- Already in the plan: a VIMAR 2-module frame on a round Ø60 box, USB-C outlet + blank cover, 8 sensors (`boxes.md` rows `*-presence-1`). The cut-out drew the plate as one empty square with the sensor above it, so it read as a plain box.
- **Decided: HRN040 option B, the sensor is stuck on the blank cover.** Holds until the test shows the VIMAR 09292.C (25 W) can power the sensor (5 V, 1 A; Shelly warns against fast chargers). Zel buys one tomorrow (G).
- Changes: HRN040 `picked: B`, stays open until the test; the test into HRN016. Model: the 8 sensor pieces down onto the blank half; boxes do not move. `boxes.md` text of the 8 rows; `products.md` cable 0.3 m → 10 cm angled; `05-works/journal.md`. Cut-out and front drawing show two labelled modules, "USB-C" and "blank" (`sheets.py` `card()`, `rooms.py` `front_svg('presence')`); box column: "round Ø60 with a VIMAR 2-module frame".
- If the test fails: back to Zel with options.

## B) Technical room: network and power for the hub
- Today: `tech-hub-1` = a network socket only, 163 cm high, no power; hub plugs into `tech-socket-1` (96 cm). `tech-cable-end-1` (211 cm, east end) is the 24 V closet-light cable, unchanged.
- New: the electrician says network cable 6 of the patch panel ends at the intercom (`living-intercom-1`), on the other side of the same drywall.
- **Decided: network low, by `tech-socket-1`; UniFi router, hub (and a switch if needed) on the shelf.** Not a box behind the intercom (two boxes back to back in a 10 cm wall).
- **Claude recommends:** `tech-socket-1` stays 4 modules (2 earthed sockets: washing machine + a power strip for the shelf); a 2-module box beside it with 2 network modules (in from the Hall cabinet, out to the intercom). Zel's count with three small sockets = 7 modules, about 21 cm, but the three power supplies are blocks wider than one module and cover each other.
- Facts: UniFi Express 7 has 1 port in (WAN) and 1 out (LAN) ([specs](https://techspecs.ui.com/unifi/cloud-gateways/ux7?s=eu)); USB-C adapter 5 V/5 A included. Home Assistant Green: one network port, 12 V adapter (from memory). No unpowered switch exists: a 5-port switch (15–20 €) only if the intercom needs the flat's network. Iskon/HT router and optical box in the Hall cabinet with Wi-Fi off, cable to the UniFi's WAN: works; bridge mode is optional (ask Iskon).
- **Ask the electrician before wiring:** 1. Is the intercom cable the building's system or the flat's network? 2. Do the rooms need wired network (the other 5 cables get none unless a second cable returns from the router)? 3. Can the shelf sockets leave the washing machine's circuit (F18)?
- **Decided later (Zel, 2026-12-17): Wi-Fi for now.** UniFi on the shelf in the Technical room; internet in on the heat pump's network cable (one short cable in the Hall cabinet); a 5-port switch for the hub and the heat pump. No network box, no new cable, the intercom cable untouched. The room cables only if Wi-Fi is weak. Replaces the 2-module network box above.
- Changes after his answers: `tech-hub-1` marker moved and its front added in the model; its row in `boxes.md`; `03-design/README.md` Technical room; `05-works/journal.md`; `products.md` (network modules, drop the new CAT6 run); questions into HRN015.

## C) Tomorrow 09:00
- **HRN024 decided (Zel, 2026-12-16, after the plan was pushed): A, the dimmer of each wall light sits behind its feeding socket.** See "HRN024" above.
- **Claude after approval:** HRN026 (display box type and depth from its manual) · `tech-hub-1` per B · a page `05-works/electrician-day-1.md` with links and the questions only, linked from `05-works/README.md`.
- **Walk-through, three rules:** red square = do not drill (HRN003, HRN025, HRN026) · every switch box gets a neutral and stays deep · no smart lamp loses power at a switch (HRN006).
- **Questions:** B above · HRN007 · HRN015 (modules and depth of 8 switch boxes, breaker test, mirror outlets, Hall spot wire, fuse board space for HRN038) · a Shelly behind each bathroom mirror outlet: fine for him?
- **Photos:** every opened box with a tape · thermostats and manifold (HRN041) · the back of a shutter switch.
- Bring: voltmeter, wire detector, tape measure, the samples of G.

## D) Shelly modules: new page `05-works/shelly-modules.html`
Same look as `06-shopping/vimar-neve-up-shelly.html`. It owns the explanation and mnemonics; counts and per-box content stay in `boxes.md`, `lights.md`, `wiring.md`. Linked from the root `README.md`, `05-works/README.md`, `smart-home.md`, `wiring.md`, the day-1 page. Pictures cut from Zel's own photos (the boxes photo of 2026-12-16 is in the session; ask for one of the unpacked modules).

Reading a name: number = how many things it switches · i = input only · PM = power meter · Mini = small.

| Colour | Module | Mnemonic | Does | Where | Pcs |
|---|---|---|---|---|---|
| black, white box | 2PM Gen4 | black = blackout = shutters | two relays | one per shutter; bathrooms: the ceiling lamp | 12 |
| green box | Dimmer Gen3 | green = eco = light down | dims 230 V bulbs, reads its ▲▼ | wall lights, ceiling lamps, spots | 15 |
| red | 1PM Mini Gen4 | red = power button | one relay | fans, mirrors, Balcony lantern | 7 |
| orange | i4 Gen4 | orange = indicator: signals only | reads 4 buttons, switches nothing | "all off", command pairs | 6 |
| yellow | Plus RGBW PM | yellow = light = LED | dims 24 V, 4 outputs | strips, picture lights | 9 |

Colours from Zel's photo; the Dimmer module itself not seen (green box only). All modules are in the flat.

## E) Where each module goes (part 4 of the Shelly page)
Rule: the module sits behind the thing that controls it.

| The front shows | Behind it |
|---|---|
| shutter buttons with arrows (09062) | black 2PM, one per shutter |
| a ▲▼ light pair (09066) | green Dimmer if the old lamp wire is in the box; orange i4 if it only sends a command |
| one button (09008) | red 1PM Mini (fan) · orange i4 ("all off") |
| big blank white cover by a socket | 24 V supply 20 W + yellow: picture lights only (3 boxes) |
| a cable end at furniture height (LED strip) | nothing in the wall; at the furniture: 24 V supply 60 W + yellow (6 strips) |
| USB-C outlet with the sensor | nothing; in the two bathrooms a red one (mirror) |
| a lamp or ceiling outlet | nothing |

Exceptions: `living-switch-1` has three green ones, overflow goes into the lamp's ceiling box · a bathroom fan's red one may sit at the fan · wall-light dimmers: behind the feeding socket (HRN024, A).
Buttons: a button joins the phase to one S screw while pressed. Shutter ▲▼ → S1, S2 of the 2PM (O1, O2 → motor). Light ▲▼ → S1, S2 of the Dimmer (O → lamps) or SW1, SW2 of the i4. Single → SW of the 1PM Mini or SW3 of the i4. Screws: `wiring.md`.
LED order: socket 230 V → power supply → yellow → thin cable → light. Green is never used on 24 V.

Written today: "Behind it" on each room page (column "Behind" of `boxes.md`) and a module table late in the print file. Not on the cut-outs.
Changes: each cut-out gets "Behind: …" with coloured dots, or "nothing" (`sheets.py` `card()`); same dots on the room pages; the module table to the front of the print file, by room. For tomorrow Zel writes the dots on the cut-outs by hand.

## F) Colours: decided, closes HRN039
- **VIMAR total look** (plate and modules the same colour). **What you touch = carbon matt:** all switches and all sockets people see, counter height included, and the Master bedroom east wall. **What you never touch, above eye height = white:** sensor boxes, mirror outlets, high sockets.
- Hidden sockets stay white as they are; a box that gets new parts anyway gets carbon matt (Technical room sockets and network box).
- Unchanged: thermostats, intercom, blank covers of the 24 V boxes. Not checked: that VIMAR sells only these two total looks (ask the dealer).
- Changes: colour rule once in `03-design/README.md` (drop "white buttons on the dark wall"); `products.md`: opening note, white codes for the sensor box parts (USB-C, blank, plate), carbon matt plates per size (.14), socket modules; `boxes.md`: sensor rows, and Zel buys the plates (not the builder's white ones); model front colours; a line on the VIMAR page; journals; HRN039 to `issues/done/`.
- New issue, tick-list: every existing socket from the model (about 24), seen or hidden, with Claude's first guess. The carbon matt count comes from it.
- **Research (new issue "VIMAR carbon matt and 24 V supplies: who has stock"):** Zagreb shops with Neve Up `.CM` on the shelf (Ellabo says 15 days; Christmas). VIMAR dealer list, wholesalers, web shops with stock, EU shops with fast delivery. Parts: 09066.CM, 09062.CM, 09008.CM, 09041.CM, 09203.CM, USB-C outlet, network module, earthed socket, plates 2/3/4/7 modules. A table (shop, part, stock, price) for Zel to phone; Claude does not call or order. HRN036 joins it.

## G) Buy tomorrow, after the morning's measuring
White parts are fine for tests (carbon matt is not on the shelf). One of each:

| What | Test |
|---|---|
| VIMAR USB-C 09292.C + blank 09041 + 2-module frame and plate | A: powers the sensor for a day |
| VIMAR 09066, 09062, 09008 | fit a real box with a Shelly behind; press arrives; 09062 springs back (HRN016) |
| VIMAR 09203 narrow socket | fits the bedside box beside a 09066 |
| 2 VIMAR network modules + 2-module frame | B, after the electrician's answers |
| 24 V supply, 20–60 W | picture light and strip on the yellow one: smooth, no whine |
| 1 roll of LED strip (One Light 7844/EW) | hold it in each place in the evening (HRN031) |
| IKEA: NYMÅNE, SOLHETTA GU10 (2+), SOLHETTA E27 | green Dimmer: smooth, no flicker, no buzz |
| blue wire 1.5 mm² · short USB-C cable · strong double-sided tape · 3-way power strip · 2 network cables (· 5-port switch if needed) | |

- Dimmer test on the installed ceiling lights: only with a bulb marked "dimmable" (put a SOLHETTA in); never a smart bulb. Recessed spots: pull one down; GU10 = fine; a flat LED disc with a box marked in mA cannot be dimmed (photo to Claude).
- Phone with the Shelly app and hotspot. Ask the electrician which boxes he brings.
- Changes: this table as a tick-list in HRN016, results as thread lines; `products.md`: "arrived" on the Shelly rows.

## H) 24 V power supplies
| Model (Mean Well LPV, not ordered) | Power | Size mm | Pcs | For | Sits |
|---|---|---|---|---|---|
| LPV-20-24 | 20 W | 118 × 35 × 26 | 3 | picture lights (one also the closet light) | white flush box by the socket |
| LPV-60-24 | 60 W | 162.5 × 42.5 × 32 | 6 | LED strips | at the furniture, by the strip |

- The flush box "about 16×10×7 cm" is an estimate for LPV-20 + yellow module + connectors: any flush box with a blank cover, at least about 15 × 8 × 5 cm inside. Three boxes, all waiting for HRN003.
- **Decided: buy in a Zagreb shop, any brand:** 24 V constant voltage · at least 20 W or 60 W · at most about 12 cm long for the flush boxes. Research with F's, Zel's shops first: Art Rasvjeta · IKEA Zagreb (drivers likely only for IKEA lamps) · the VIMAR shop east of Novi Zagreb (Ellabo? check the address).
- Gaps to fix: no page says where each strip's supply and yellow module lie: a line per strip in `lights.md`, shown on the room pages; ask the carpenter with HRN025 for a reachable, ventilated spot of about 20 × 8 × 5 cm per strip. LPV-60 size into `products.md`. `boxes.md`: the flush box note.

## I) Sara's desk: decided 140 × 60
- Model today: 120 × 50 × 75, east wall of the Kid room; `kid-wall-light-2`, `-3` 90 cm apart, centred on it, 167 cm high. Her desk today is about 154 wide (photo). Free wall about 243 cm from the terrace door frame to the south wall; beanbag Ø75 in the SE corner. 150 touches the beanbag, 160 leaves no room, 140 leaves 14–20 cm.
- Model: desk 140 × 60, north end stays 9 cm from the door frame, so its middle moves 10 cm south. Moved 10 cm south with it: pinboard, chair (also 10 cm west), every object of both lights (lamp, bracket, "up", "down", outlet marker). Heights unchanged.
- `03-design/README.md` Kid room: "Desk 140×60" and why; journal: 150 and 160 not chosen. `lights.md`: no change. Generate; expected: only the two outlet distances change; check `kid-switch-2` and `kid-socket-3` stay clear.
- **On site first:** tape 140 cm on the wall, 9 cm from the frame. Another shift than 10 cm goes into the model instead. Until new cut-outs are printed Zel moves the two by hand.

## J) VIMAR push-buttons in carbon matt
Not re-checked on vimar.com (refuses automated reads); from the [VIMAR page](https://zsvedic.github.io/Hrneticka-flat/06-shopping/vimar-neve-up-shelly.html) and the journal.

| Asked | Exists | Part | In the flat |
|---|---|---|---|
| one press, 1 module | yes | [09008.CM](https://www.vimar.com/en/int/catalog/product/index/code/09008.CM) | 4 boxes |
| one press, 2 modules | yes | [09008.2.CM](https://www.vimar.com/en/int/catalog/product/index/code/09008.2.CM) | none |
| ▲▼, 2 modules | not found | – | none |

- The flat's ▲▼ are 1 module: [09066.CM](https://www.vimar.com/en/int/catalog/product/index/code/09066.CM) (light pairs, 14 pcs, not in Ellabo's web shop: the weak point) and [09062.CM](https://www.vimar.com/en/int/catalog/product/index/code/09062.CM) (shutters). A wider look: one 09066 under the plate "1 central module" [09661.14](https://www.vimar.com/en/int/catalog/product/index/code/09661.14).
- Ask the dealer: show a 09066.CM and 09062.CM, order 14, by when · any 2-module two-key push-button · plates .14 in stock.
- Changes: VIMAR page marks the parts the flat uses, with counts; part number under each module on the cut-outs (`MODLABEL` in `rooms.py`, `sheets.py`); HRN036 high with the three questions; if no 09066.CM can be had, a new decision issue.

## Verification
- `rooms.py`, `sheets.py`, `shopping.py`: no WARNING; printed counts (points for the electrician, GU10 bulbs, total €) change only where a topic says so.
- Spot checks: `kid-presence-1` cut-out (two labelled modules, sensor on the blank half) · Kid room page (two outlets 10 cm further south) · a switch cut-out (dots and part numbers).
- New pages return 200 on GitHub Pages; `git status` shows nothing private; pre-commit hook rebuilt `Home.gen.xml`.
