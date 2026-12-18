# 04-model: journal

Why things are the way they are in this folder. The full journal up to 2026-12-04 (every step, every version): [old journal](https://github.com/ZSvedic/Hrneticka-flat/blob/44eab2904cb3888c03ccbbf9d32c9d03516c112d/04-model/journal.md).

## Decisions in force, and why
- **One model file, codes in the names** (Zel, 2026-11-30); no name holds a position. Why: Zel can move anything in Sweet Home 3D without hunting for copies of its position in text files.
- **Invisible `<code>: outlet` markers:** every outlet or box the electrician must make is an invisible object, so its place lives in the model like everything else. A reused box has no marker: its as-built item is the point. The 24 V boxes of the picture lights are markers too (`<code>: 24 V box (…)`).
- **`<code> – front: …` pieces** (Zel asked, 2026-12-04): for the renders only. Why: the renders showed bare black carriers and no sensors or display. The coded items stayed, so no list changed. A front is twice as thick as it stands out, to cover the black carrier.
- **A switch plate is as wide as its box** (2026-12-07): 8.2 cm for 2 modules, 11.8 for 3, 14.2 for 4, the sizes of the socket plates. living-switch-1 and living-switch-2 have 4 modules, masbed-switch-1 has 3; every other switch box has 2 (measured by Zel, 2026-12-18: [`boxes.md`](../05-works/boxes.md)).
- **Hall and Corridor are one room, "Hall":** one open T-shape without a door, one room for the architect too. [`05-works/scripts/data.py`](../05-works/scripts/data.py) cuts the Corridor off at the wall with the Living room door. So hall-socket-1 and hall-picture-light-1 are `hall-`: their wall belongs to the Hall outline.
- **Outlet of living-picture-light-3 moved into the drywall** (Zel, 2026-12-04: "Move Canadair outlet west to the start of drywall"). Why: the marker sat between the two bars, on the concrete part of the south wall. Now the cable runs inside the hollow wall; a cable channel on the wall goes from the outlet to both bars. The bars and light sources did not move: no render needed.
- **living-presence-1** is on the drywall above the living-switch-1 column (2026-12-04). Why: the first place, above living-switch-2, was concrete and touched the Canadair picture.
- **Wall display is landscape** (2026-12-02): 178 mm wide, 87 high on Shelly's page; first modelled upright by mistake.
- **Placed by Claude, not by Zel** (move the marker to change it): hall-socket-1 (Zel pointed at the spot in IMG_2539), the 24 V boxes, living-display-1, tech-hub-1 (its marker still says network socket: out of date, the hub stands on the shelf with no box), the wide mirror in the Master bathroom (150×70, centred on the wall, the width of the two old ones).
- **The name is "Hrnetička", not "S15"** (Zel, 2026-11-28). Why: people mixed up flat S15 with version 15. Code names (`S15Tool.java`, `s15_blender.py`) stayed.
- **Interior doors are drawn open** (Zel, 2026-11-26): a separate leaf at 90°, plus the swing in the plan. Why: Sweet Home 3D cannot open a door model. Front, Terrace and Balcony doors stay closed in 3D.
- **Options are furniture groups** (2026-10-20): three Terrace floors, sails extended or rolled up. Switch them with the "Visible" box in the furniture list. Why: Sweet Home 3D has no option picker.

## Facts checked once
- **Paulmann Xana:** overall depth 27.4 cm (Paulmann); modelled a little less.
- **Shutters** are not objects in the model: the drawings add one above every outside opening.
- **Replacing a lamp by script:** leave its `: outlet` marker and centre the new fixture on it.
- **Trap:** `scripts/make_sh3d.py` once cut the model short when writing over its input (fixed 2026-11-30). If the model breaks, restore it from git.
- **How the walls were made:** first traced from the developer's plan (about ±5 cm). On 2026-11-18 all walls were snapped to the architect's vector plan, starting from the Living room north-east inner corner. The room areas then matched the plan within about 0.1 m².

## Log
New entries go here, newest at the bottom: date, what, why, what's next.

- **2026-12-04:** the repo was simplified: tools in `scripts/`, the readable copy `Home.gen.xml` rebuilt by the commit hook, the plan with a date in its title. The Hall is cut at the Living room door for the distances ([HRN029](../issues/HRN029-strip-behind-the-hall-living-room.md)).
- **2026-12-07:** VIMAR plates on every switch box. Zel's site notes: sensors higher, one wide Master bathroom mirror, both bathroom sensors on their mirror outlet, living-ceiling-light-1 was a junction box. The PILSKOTT stays over the dining table as a placeholder.
- **2026-12-09:** the Master bedroom east wall is dark.
- **2026-12-12:** the terrace glass moved to the terrace side of the upstand ([as-built](../02-as-built/README.md)).
- **2026-12-16:** Sara's desk 140×60 with its lights; presence sensors on the blank cover ([HRN040](../issues/HRN040-presence-sensor-above-its-box-or.md)); fronts carbon matt ([HRN045](../issues/HRN045-seen-or-hidden-the-colour-of-each.md)).
- **2026-12-17:** the Kid room desk lights to Zel's site marks.
- **2026-12-18:** Zel's phone measurements in the model; living-cable-end-1 and the kitchen strip outlet; the bed set centred again; the Guest bathroom mirror outlet, socket, vanity 75 and bath edge. The real bath width is not measured. **Next:** the tech-hub-1 marker ([HRN051](../issues/HRN051-laptop-tech-hub-1-marker-room-pages.md)).
