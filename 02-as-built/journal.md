# 02-as-built: journal

Why things are the way they are in this folder. The full journal up to 2026-12-04 (every step, every version): [old journal](https://github.com/ZSvedic/Hrneticka-flat/blob/44eab2904cb3888c03ccbbf9d32c9d03516c112d/02-as-built/journal.md).

## Decisions in force, and why
- **Walls by rule, not by table** (Zel, 2026-12-04): the material comes from the architect's plan; only a wall checked on site gets a row. Why: the drawing shows it, and one rule replaces 40 rows.
- **Master bathroom north wall is concrete** (Zel, 2026-12-04). An older electrician list said drywall; the architect's plan says concrete too.
- **Photos keep their GPS** (Zel, 2026-11-30). The first 67 had it removed before that.

## Facts checked once
- **Dining point:** the model had assumed the outlet over the table centre; Zel's tape (2026-11-30) puts it 36 cm east and 48 cm north of that. The electrical plan agrees.
- **Was wrong, bathroom white covers:** read as switches; they are hair-dryer sockets (Zel, 2026-12-02; the electrical plan shows them).
- **Was wrong, Hall:** "no socket in the Hall". hall-socket-2 is by the front door, with hall-switch-2 above it, not on the south wall (IMG_2474).
- **Was wrong, box sizes:** 2 to 4 modules, not 3 to 4 (IMG_2475).
- **Was wrong, living-switch-3:** its blue wire was read as a neutral. The voltmeter found none in the shutter switch boxes (Zel, 2026-12-06).
- **Was wrong, living-ceiling-light-1:** read from IMG_1959, IMG_2024 and IMG_2025 as a third Living room ceiling lamp. It is a junction box with a round plastic cover (Zel, 2026-12-07). The Living room has two ceiling lamps and the dining point.
- **Was wrong, guest-switch-1:** it is west of the window (IMG_2460, IMG_1963).
- **Not measured, read from photos by Claude:** the distance of guest-switch-1, the place of tech-switch-2, the round cover over the Guest bathroom basin as the mirror outlet (IMG_2477). See the site visit list ([`OPEN-DECISIONS.md`](../OPEN-DECISIONS.md) item 15).
- **Front door:** hinged on the south side, opens inwards against the Hall south wall (IMG_2473, IMG_2474).
- **Corridor niche:** open, about 60 wide and 33 deep, full height. Read from photos, not measured (2026-11-18).
- **From the electrical plan only, never seen in a photo:** the two bathroom ceiling lamps; the shaft boxes in the Technical room north-west corner and in the Hall wardrobe niche. Check on site.

## Log
New entries go here, newest at the bottom: date, what, why, what's next.

### 2026-12-04: the repo was simplified
- The main document and the README are now one [`README.md`](README.md).
- New section "Walls": the rule, plus a table for walls checked on site.
- The garage photos moved here: `photos/Garage/`.

### 2026-12-04: check after the simplification
- README: the circuits link, the bulb to buy (SOLHETTA) next to the bulb Zel owns (LEDARE), and one stale sentence removed.

### 2026-12-06: the voltmeter and the electrician's word
- No neutral in the shutter switch boxes (Zel, voltmeter).
- How the wires run: from ceiling boxes straight down to each switch box and socket, nothing in the floor (the electrician, said; there is no drawing).
- Why it matters: [`05-works`](../05-works/journal.md) draws these wires and starts new cables at them.
- Next: check with a detector on site ([site visit list](../OPEN-DECISIONS.md)).

### 2026-12-07: masbed-switch-1 (Zel on site)
- The balcony door has 2 shutters, not 3. The 3-module box holds two shutter switches and the Balcony lantern switch.
- living-switch-1 also switches the Hall and Corridor spots. Why it matters: one dimmer is planned for those spots, at hall-switch-1; it must sit where their wire ends.
- Next: the depth of that box; in which box the wire to the spots ends ([site visit list](../OPEN-DECISIONS.md)).

### 2026-12-07: site notes on the cut-outs
- 26 photos (IMG_2593–IMG_2618) in the room folders: hall-switch-2 and hall-switch-3 measured, the modules of 9 boxes, the second rockers of tech-switch-1 (fan) and living-switch-3 (a blank cover), the rockers of living-switch-1, the Guest bathroom mirror outlet a little further south.
- **Was wrong, hall-switch-3:** drawn 45 west of the Guest bathroom door; it is 18 (IMG_2595).
- **Not measured:** the round cover near the Living room NW corner (the measurements in IMG_2608 were not saved); the shift of the Guest bathroom mirror outlet is read from IMG_2604.
- **Shutters:** 10, counted by Zel from memory; the same as the model. So 10 Shelly 2PM for shutters.

### 2026-12-08: the heat pump model
- Zel gave the shop page of his heat pump: Daikin Altherma 3 with a hot-water tank, 8 kW. The facts are in the [README](README.md).
- **Not checked:** the indoor unit's code (the page gives a 4 kW one), and whether it has Daikin's Wi-Fi part (the shop sells it as an extra).
- Next: read both nameplates ([site visit list](../OPEN-DECISIONS.md)).

### 2026-12-11: the garage photos
- The two garage photos (bicycles on the wall, IMG_2532 and IMG_2533) are removed from the repo: Zel keeps them on his Drive. `photos/Garage/` is gone.

### 2026-12-12: terrace glass on the terrace side
- Zel noticed it: in IMG_2027 and IMG_2028 the glass railing is fixed to the terrace side of the upstand. Written in the [README](README.md); the model copies it.

### 2026-12-17: Zel's answers and photos (HRN015, HRN041)
- New in the [README](README.md): masbed-socket-2 (round, 2 modules, 6 deep), the bedside rocker (two-way with masbed-switch-2), the opened fuse board, the network box, the thermostat brand (Idealterm), the manifold, the back of a shutter switch.
- The shutter switch has no product code (three photos). Hands in photos are fine (Zel); green-yellow reused in a switch box is normal practice here (Zel): not flagged.
- Next: a thermostat's back, a Hall ceiling spot, what the 40 A contactor switches.

### 2026-12-18: the ceiling spots are GU10 (HRN015)
- Zel confirms GU10 in the recessed spots; no ladder check needed. In the [README](README.md).
- Next: a thermostat's back, what the 40 A contactor switches.

### 2026-12-18: the box on the Living room west wall (HRN015)
- The round cover near the NW corner is a 230 V cable end, measured. In the [README](README.md).
- It is too low: the kitchen glass goes there. Zel and the electrician talked about an outlet above it, inside a wall cabinet. Waits for Zel's answer before the model changes.

### 2026-12-18: phone measurements (HRN015)
- Zel measured with the phone: the Guest room door face (19 wide; thermostat about 127, switch 92, socket 45), guest-switch-1, tech-switch-2, both bedside sockets. In the [README](README.md); the old photo estimates were up to 18 cm off.
- Next: the switch boxes' modules and depth, with the electrician (phase 2, HRN047).

### 2026-12-18: Guest bathroom east wall (HRN015)
- Mirror outlet 190, 38 from the corner by the bath, above the basin's tap; hair-dryer socket 142, 49 from the north wall. In the [README](README.md).
- Next: the vanity width ([HRN048](../issues/HRN048-guest-bathroom-vanity-90-cm-does-not.md)).

### 2026-12-18: heat pump nameplate, bath edge (HRN015)
- Indoor unit EHVX08S18EJ6V, Wi-Fi built in. The X means reversible by Daikin's naming; the shop page said EHVH. The QR code on the Wi-Fi label is blurred in the public photo.
- The bath's front is in line with the niche corner.
- Next: the outdoor unit's nameplate.

### 2026-12-18: terrace lamps
- Black closed down-lights, most likely GU10 (Zel's photo). Not opened yet.

### 2026-12-18: switch box depth photos
- Eight photos with the tape in the box, by code, in `photos/` (the numbers are in 05-works/boxes.md).

### 2026-12-18: no neutral in any switch box
- Zel: none of the switch boxes has a neutral; the old note that living-switch-1 likely had one is replaced.

### 2026-12-18: the heat pump does not cool
- Zel: it heats only; two AC units cool the flat. Replaces the guess from the model name (EHVX = reversible).
