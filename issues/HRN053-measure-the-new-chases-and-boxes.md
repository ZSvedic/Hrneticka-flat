---
type: feature
status: needs-human
priority: high
created: 2026-12-19
---
# HRN053 Measure the new chases and boxes

The electrician cut chases in three concrete walls and set two new round 60 mm boxes (2026-12-19, [as built](../02-as-built/README.md#electrics-as-built)). The model still has the planned points. Before the walls are painted, Zel measures and answers; then the model moves to the real points.

Photos: [Living room north](../02-as-built/photos/Living-room/2026-12-19-north-wall-chases.jpg) · [Living room east](../02-as-built/photos/Living-room/2026-12-19-east-wall-chases.jpg) · [Kid room east](../02-as-built/photos/Kid-room/2026-12-19-east-wall-chases.jpg).

## For Zel, on site (phone or tape, to the centre)
- [ ] **Each cable end:** height, and distance from the nearest corner or window: living-picture-light-1, the TV shelf end (living-led-strip-1), living-picture-light-2, kid-wall-light-2, kid-wall-light-3.
- [ ] **Each new box:** height, distance, depth: the round box by living-socket-4, the square 24 V box by living-socket-6, the round box by kid-socket-3. A Shelly needs 60 mm or more ([HRN047](HRN047-works-in-two-phases-before-and-after.md)).
- [ ] **Each chase:** a photo with a tape along it, or the line drawn on a photo. A chase is where nobody may drill later.
- [ ] **Ask the electrician:**
  1. Which cable lies in each chase: 24 V (4 wires, at least 1.5 mm²) in the Living room north wall? 230 V (3 wires) to the Kid room lamps?
  2. Is each new round box joined to the socket beside it, or does it take power some other way?
  3. Kid room: do the two dimmers go into the new round box (not behind kid-socket-3)? Two Shelly Dimmer Gen3 in one 60 mm box is tight.

## Then (cloud or laptop)
- [ ] The model: move the outlets, add the new boxes as "as built" items.
- [ ] `boxes.md`: the new boxes, and where the kid dimmers sit. Then `rooms.py`, `sheets.py` ([HRN051](HRN051-laptop-tech-hub-1-marker-room-pages.md)).

## Thread
- 2026-12-19 Claude: filed from Zel's three photos. The outlets are marked `now:` in `lights.md` and `boxes.md`; the picture lights no longer wait for [HRN003](HRN003-paintings-not-chosen-living-room-east.md).
