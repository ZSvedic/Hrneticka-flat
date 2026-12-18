# 04-model: journal

Why things are the way they are in this folder. The full journal up to 2026-12-04 (every step, every version): [old journal](https://github.com/ZSvedic/Hrneticka-flat/blob/44eab2904cb3888c03ccbbf9d32c9d03516c112d/04-model/journal.md).

## Decisions in force, and why
- **One model file, codes in the names** (Zel, 2026-11-30); no name holds a position. Why: Zel can move anything in Sweet Home 3D without hunting for copies of its position in text files.
- **Invisible `<code>: outlet` markers:** every outlet or box the electrician must make is an invisible object, so its place lives in the model like everything else. A reused box has no marker: its as-built item is the point. The 24 V boxes of the picture lights are markers too (`<code>: 24 V box (…)`).
- **`<code> – front: …` pieces** (Zel asked, 2026-12-04): for the renders only. Why: the renders showed bare black carriers and no sensors or display. The coded items stayed, so no list changed. A front is twice as thick as it stands out, to cover the black carrier.
- **A switch plate is as wide as its box** (2026-12-07): 8.2 cm for 2 modules, 11.8 for 3, 14.2 for 4, the sizes of the socket plates. Known: living-switch-1 (4), living-switch-2 (3 or more: Zel), masbed-switch-1 (3), kid-switch-2 (2), hall-switch-3 (about 2). Every other switch plate has 2 modules: assumed from the photos (square carriers). Correct them when the boxes are measured.
- **Hall and Corridor are one room, "Hall":** one open T-shape without a door, one room for the architect too. [`05-works/scripts/data.py`](../05-works/scripts/data.py) cuts the Corridor off at the wall with the Living room door. So hall-socket-1 and hall-picture-light-1 are `hall-`: their wall belongs to the Hall outline.
- **Outlet of living-picture-light-3 moved into the drywall** (Zel, 2026-12-04: "Move Canadair outlet west to the start of drywall"). Why: the marker sat between the two bars, on the concrete part of the south wall. Now the cable runs inside the hollow wall; a cable channel on the wall goes from the outlet to both bars. The bars and light sources did not move: no render needed.
- **living-presence-1** is on the drywall above the living-switch-1 column (2026-12-04). Why: the first place, above living-switch-2, was concrete and touched the Canadair picture.
- **Wall display is landscape** (2026-12-02): 178 mm wide, 87 high on Shelly's page; first modelled upright by mistake.
- **Placed by Claude, not by Zel** (move the marker to change it): hall-socket-1 (Zel pointed at the spot in IMG_2539), the 24 V boxes, living-display-1, tech-hub-1 (now a network socket only), the wide mirror in the Master bathroom (150×70, centred on the wall, the width of the two old ones).
- **The name is "Hrnetička", not "S15"** (Zel, 2026-11-28). Why: people mixed up flat S15 with version 15. Code names (`S15Tool.java`, `s15_blender.py`) stayed.
- **Interior doors are drawn open** (Zel, 2026-11-26): a separate leaf at 90°, plus the swing in the plan. Why: Sweet Home 3D cannot open a door model. Front, Terrace and Balcony doors stay closed in 3D.
- **Options are furniture groups** (2026-10-20): three Terrace floors, sails extended or rolled up. Switch them with the "Visible" box in the furniture list. Why: Sweet Home 3D has no option picker.

## Facts checked once
- **Paulmann Xana:** overall depth 27.4 cm; modelled with the bar 25 cm from the wall.
- **Shutters** are not objects in the model: the drawings add one above every outside opening.
- **Replacing a lamp by script:** leave its `: outlet` marker and centre the new fixture on it.
- **Trap:** `scripts/make_sh3d.py` once cut the model short when writing over its input (fixed 2026-11-30). If the model breaks, restore it from git.
- **How the walls were made:** first traced from the developer's plan (about ±5 cm). On 2026-11-18 all walls were snapped to the architect's vector plan, starting from the Living room north-east inner corner. The room areas then matched the plan within about 0.1 m².

## Log
New entries go here, newest at the bottom: date, what, why, what's next.

### 2026-12-04: the repo was simplified
- The tools moved to `scripts/`.
- The unpacked model folder became one readable copy, `Home.gen.xml`, rebuilt by the commit hook (link the hook once per clone).
- The plan is `Hrneticka-plan.gen.png`, with a date in its title instead of a version.

### 2026-12-04: check after the simplification
- **Guest room switch column moved 7 cm west** (guest-switch-2, guest-thermostat-1, guest-socket-2, guest-presence-1), to the middle of the 20 cm of wall west of the door. Why: it stood 3 cm from the door frame, where an 86 mm plate cannot sit (photo IMG_2461). Measure it on site ([site visit list](../OPEN-DECISIONS.md#d15)).
- **The strip behind the Hall → Living room door** is Hall in the model. `05-works/scripts/data.py` now cuts the Hall at that door, so distances start at corners a worker sees. The outlines in the model are unchanged ([open decision 29](../OPEN-DECISIONS.md#d29)).
- `scripts/nano_banana.py` and `scripts/run_render_mac.sh` (Sweet Home 3D previews and mood images) removed: nothing used them (Zel, 2026-12-04).

### 2026-12-07: VIMAR plates on every switch box
- masbed-switch-1 first (Zel on site): a 3-module plate, not two Shelly fronts.
- Then the 16 other switch fronts: a Shelly front in its frame became a VIMAR plate. No centre moved. Why: [`05-works`](../05-works/journal.md).
- No render made.
- **Next:** the plate widths, when Zel's photos of the boxes come.

### 2026-12-07: Zel's site notes
- Six sensors up 30 cm (marker, plate, sensor). hall-presence-1 on a 45° wedge, turned into the Hall, like living-presence-1.
- hall-switch-3 moved east to the door; hall-switch-2 3 cm lower (as-built item and front).
- Master bathroom: masbath-mirror-light-2 deleted; masbath-mirror-light-1 is one 150×70 mirror, top edge just under the outlet, with 18 light sources. Both bathroom sensors sit on their mirror outlet; the Guest bathroom mirror is 10 cm lower and its outlet 10 cm further south (an estimate from IMG_2604).
- Plates of 4 modules: living-switch-2, tech-socket-1, tech-socket-2. tech-cable-end-1 back to back with the 24 V lamp outlet of living-picture-light-3. kid-wall-light-1 up 46 cm, to the height of the desk lights.
- No render made.

### 2026-12-07: living-ceiling-light-1 was a junction box
- Zel: the third Living room "ceiling lamp" is a junction box with a round plastic cover. Its lamp and light source are gone; an uncoded as-built piece marks the box.
- No render made: the renders still show that lamp until the next render.

### 2026-12-07: the dining pendant
- The PILSKOTT pendant stays in the model as a placeholder until the dimmable pendant is chosen. Its code, living-pendant-1, stays.

### 2026-12-09: Master bedroom east wall dark
- Zel: that wall will be dark. The model already has it dark: the piece "Accent wall – bed wall, wallpaper 373733".
- Its three fronts (masbed-switch-1, masbed-socket-1, masbed-socket-2): plate carbon matt #3B3C3E, and a white piece per module in front, `<code> – front: white key <n>` (option B of [open decision 39](../OPEN-DECISIONS.md#d39)).
- Rendered: the 4 Master bedroom views only (set v30). The other views are stale; the next set needs `--full`.

### 2026-12-12: terrace glass moved to the terrace side
- The 14 glass railing panels stood on the outer face of the upstand; the photos ([as-built](../02-as-built/README.md)) show them on the terrace side. Now 2 cm off the inner face, on all three sides; each run ends at the glass of the next side, so the panels got 1–9 cm narrower. Height unchanged (top 117 above the tiles).
- Plan PNG drawn again. The terrace renders are stale until the next render.

### 2026-12-16: Sara's desk 140×60
- Desk 120×50 → 140×60, north end and wall side unchanged, so its middle moved 10 cm south. Moved 10 cm south with it: pinboard, chair (also 10 cm west), every object of kid-wall-light-2 and -3. Heights unchanged. Why: [03-design](../03-design/README.md).

### 2026-12-16: presence sensors on the blank cover
- The 8 sensor fronts moved down onto their 2-module plate: centred on its height, on the blank half (right as seen from the room), just in front of the plate. Boxes and markers did not move; the marker names say "stuck on its blank cover". Why: [HRN040](../issues/HRN040-presence-sensor-above-its-box-or.md) B.

### 2026-12-16: VIMAR fronts carbon matt
- Every switch plate and the sockets people see: carbon matt (3B3C3E), keys included (the white keys of the Master bedroom east wall too). White stay: the sensor plates, the hidden sockets, the 24 V box covers. Which socket is seen is Claude's first guess, from the furniture in front of it: [HRN045](../issues/HRN045-seen-or-hidden-the-colour-of-each.md). Why: [03-design](../03-design/README.md) (Zel, 2026-12-16).

### 2026-12-17: Kid room desk lights, Zel's site marks
- Zel marked on the east wall: kid-wall-light-2 21 cm south of the terrace door, kid-wall-light-3 140 cm (was 34 and 124). Every object of both moved; height 175 unchanged. Zel's cards were printed before the desk change of 2026-12-16, so his numbers are the distances, not shifts.
- No render made: the Kid room renders are stale until the evening render.

### 2026-12-18: Zel's phone measurements, kitchen strip outlet
- Moved every object of masbed-socket-1, -2 (with the bed-button markers), guest-switch-1, guest-switch-2, guest-socket-2, guest-thermostat-1, tech-switch-2 to the measured spots ([as-built](../02-as-built/README.md)).
- New as-built item living-cable-end-1 (west wall box); living-led-strip-2's outlet moved into the corner wall cabinet above it. North backsplash: dark blue glass.
- The bed set (bed, nightstands, both Wyatt wall lights with their outlets, the two pictures, the rug) moved 3 cm north, centred between the measured bedside sockets again (Zel). Each wall light is now right above its socket.

### 2026-12-18: Guest bathroom mirror outlet and socket
- Mirror outlet with the presence sensor and guesbath-socket-1 moved to Zel's measurements. The mirror went 10 cm lower (115–185), so the sensor plate stays visible above it, as in the Master bathroom.
- Not yet: the vanity and basin. The model's basin centre is 13 cm north of the tap Zel measured, and the bath may stick out past the corner ([HRN048](../issues/HRN048-guest-bathroom-vanity-90-cm-does-not.md)).

### 2026-12-18: Guest bathroom vanity 75, centred
- Vanity 75 wide; vanity, basin, mixer and mirror centred on the measured tap (13 cm south of where the basin was drawn). Still to check on site: does the bath's edge stick out past the corner?

### 2026-12-18: Guest bathroom bath
- The bath's front moved 12 cm south, in line with the niche corner (Zel's photo); its depth now fills the space to the south wall as drawn (65). The real width is not measured.
