# 05-works: the work, room by room

[Flat](../README.md) › Works

What gets drilled, wired and made smart. Start with a room: its page shows how the room works, a plan, each wall with its boxes, lights and new cables, and the parts.

**Rooms:** [Living room](rooms/living.gen.md) · [Hall](rooms/hall.gen.md) · [Corridor](rooms/corridor.gen.md) · [Master bedroom](rooms/masbed.gen.md) · [Master bathroom](rooms/masbath.gen.md) · [Guest bathroom](rooms/guesbath.gen.md) · [Technical room](rooms/tech.gen.md) · [Kid room](rooms/kid.gen.md) · [Guest room](rooms/guest.gen.md) · [Terrace](rooms/terrace.gen.md) · [Balcony](rooms/balcony.gen.md)

| File | What |
|---|---|
| [`rooms/`](rooms/) | **A page per room**, with drawings. Generated: never edit |
| [`print.gen.pdf`](print.gen.pdf) | **The print file**, A4: a sheet per wall, then cut-outs to stick on the wall: every new or changed switch, socket, sensor and box at real size, and a small card for each lamp outlet. Generated |
| [`lights.md`](lights.md) | **One row per light:** product, bulbs, brightness per step, dimmer, feed, work |
| [`boxes.md`](boxes.md) | **One row per box** (switch, socket, sensor, display): front, what it does, what is behind it, feed, work |
| [`smart-home.md`](smart-home.md) | How the control works: groups, steps, rules, circuits, open points |
| `scripts/` | The agent's tools: `data.py` reads the tables and the model, `rooms.py` writes the room pages, `sheets.py` the print file |
| [`journal.md`](journal.md) | Why things are as they are: decisions, options not chosen, facts checked once |

Positions are only in the model ([`04-model`](../04-model/README.md)). Products, links and prices are only in [`06-shopping/products.md`](../06-shopping/products.md). What waits for Zel: [`OPEN-DECISIONS.md`](../OPEN-DECISIONS.md).

## Rules
- A new wall light takes its power from the nearest socket: no new cable from the fuse board, no cutting into the concrete ceiling (Zel, 2026-11-29).
- A neutral wire (blue) in every switch box.
- Red on a drawing = do not drill yet: an open decision is in the way.
- Cable lines on the drawings are a proposal: the electrician picks the real route.
- Heights and distances come from the model, to the centre of the box.

## Change something
1. **Where it is:** move or add it in the model ([`04-model`](../04-model/README.md)).
2. **What it is:** edit its row in [`lights.md`](lights.md) or [`boxes.md`](boxes.md) (a new product also needs a row in [`products.md`](../06-shopping/products.md)).
3. **Run** `<venv>/bin/python 05-works/scripts/rooms.py`, then `<venv>/bin/python 05-works/scripts/sheets.py` and `python3 06-shopping/scripts/shopping.py`. Fix every WARNING. The first two need a venv with matplotlib.

## Terms
Trade terms on the room pages, with the word a worker in Zagreb uses. `scripts/rooms.py` adds it in quotes: the wall terms every time, the wiring terms the first time on a page. Only trade terms: no everyday English words.

| English | Croatian |
|---|---|
| wall chasing | štemanje kanala |
| drywall | knauf |
| concrete | beton |
| new flush box | nova podžbukna kutija |
| new outlet | novi izvod |
| neutral | nula |
| phase | faza |
| fuse board | razvodni ormar |
| power supply | napajanje |
| push-buttons | tipkala |
| shutter | roleta |
| dimmer | dimer |

## Print file
- Print [`print.gen.pdf`](print.gen.pdf) on A4 at **100 %** (not "fit to page"). Every page has a 100 mm bar: measure it.
- **Wall sheets** (landscape): the wall seen from inside the room, the scale is written on the sheet, and a table with heights and distances.
- **Cut-outs** (portrait): cut along the dashed line. The number is the dot on the wall sheet. The red cross is the point the height and the distance refer to.
- Only boxes are at real size: switches, sockets, bed buttons, presence sensors, the display, the 24 V box covers. A lamp gets a small card that marks its outlet.
