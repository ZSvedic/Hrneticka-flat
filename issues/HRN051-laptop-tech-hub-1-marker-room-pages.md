---
type: feature
status: todo
priority: mid
created: 2026-12-18
---
# HRN051 Laptop: tech-hub-1 marker, room pages, print file

Work the cloud cannot finish. The cloud cleanup of 2026-12-18 updated the text and the room pages (`.gen.md`), not the drawings.

- [ ] **Model:** the marker `tech-hub-1: outlet` still says "network socket … CAT6 from the Hall cabinet". Since 2026-12-17 the hub stands on the shelf with no box ([03-design](../03-design/README.md#technical-room)). Rename or remove the marker, so the [Technical room page](../05-works/rooms/tech.gen.md#tech-hub-1) no longer shows a height on the wall. Then the plan PNG.
- [x] **Drawings:** (2026-12-27) run `rooms.py` and `sheets.py`, commit the `.gen.svg` and `print.gen.pdf` (box texts changed: hall-switch-1 depth, tech-hub-1, the corridor niche).
- [ ] **Drawings, 2026-12-19:** the Living room and Kid room walls still draw red squares for the picture lights and "after the inspection" for the kid desk lights; the `.gen.md` pages are up to date. Best after [HRN053](HRN053-measure-the-new-chases-and-boxes.md) moves the points.
- [x] **`print-again.gen.pdf`:** deleted 2026-12-27 (HRN055). Was: out of date since 2026-12-07. Delete it (and its row in `pipeline.md`), or write it again with the changed codes.

## Thread
- 2026-12-27 Claude: drawings and print file rebuilt. Left: the model marker, and the points HRN053 moves.
- 2026-12-19 Claude: the drawings of the 2026-12-19 chases added.
- 2026-12-18 Claude: filed during the repo cleanup.
