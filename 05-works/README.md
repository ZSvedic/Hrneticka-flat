# 05-works: the work, room by room

[Flat](../README.md) › Works

What gets drilled, wired and made smart. Start with a room: its page shows how the room works, a plan, each wall with its boxes, lights and new cables, and the parts.

**Rooms:** [Living room](rooms/living.gen.md) · [Hall](rooms/hall.gen.md) · [Corridor](rooms/corridor.gen.md) · [Master bedroom](rooms/masbed.gen.md) · [Master bathroom](rooms/masbath.gen.md) · [Guest bathroom](rooms/guesbath.gen.md) · [Technical room](rooms/tech.gen.md) · [Kid room](rooms/kid.gen.md) · [Guest room](rooms/guest.gen.md) · [Terrace](rooms/terrace.gen.md) · [Balcony](rooms/balcony.gen.md)

| File | What |
|---|---|
| [`rooms/`](rooms/) | **A page per room**, with drawings. Generated: never edit |
| [`print.gen.pdf`](print.gen.pdf) | **The print file**, A4: a sheet per wall, then cut-outs to stick on the wall: every new or changed switch, socket, sensor and box at real size, and a small card for each lamp outlet. After the first page: which Shelly module sits in which box, by room, with coloured dots; each cut-out also shows "Behind:" and the VIMAR part numbers. Last: the wiring of the modules. Generated |
| [`print-again.gen.pdf`](print-again.gen.pdf) | **Only what changed with Zel's site notes of 2026-12-07:** sensors higher, the bathroom mirrors, the Technical room, hall-switch-3. The first page, 15 wall sheets, 23 cut-outs, the wiring pages. 30 pages. Throw away the old card of masbath-mirror-light-2: that mirror is gone. Whoever printed before the VIMAR change: print the whole file. Generated |
| [`lights.md`](lights.md) | **One row per light:** product, bulbs, brightness per step, dimmer, feed, work |
| [`boxes.md`](boxes.md) | **One row per box** (switch, socket, sensor, display): front, what it does, what is behind it, feed, work |
| [`smart-home.md`](smart-home.md) | How the control works: groups, steps, rules, circuits, open points |
| [`electrician-day-1.md`](electrician-day-1.md) | **Electrician, day 1** (2026-12-17): the rules to say, what changed, the questions, the photos |
| [`shelly-modules.html`](https://zsvedic.github.io/Hrneticka-flat/05-works/shelly-modules.html) | **The five Shelly modules:** colour, what each does, which goes behind which front |
| [`wiring.md`](wiring.md) | **Which wire goes into which screw** of each Shelly module, with a drawing per module. For the electrician |
| `scripts/` | The agent's tools: `data.py` reads the tables and the model, `rooms.py` writes the room pages, `sheets.py` the print file, `wiring.py` the wiring drawings in `img/` |
| [`journal.md`](journal.md) | Why things are as they are: decisions, options not chosen, facts checked once |

Positions are only in the model ([`04-model`](../04-model/README.md)). Products, links and prices are only in [`06-shopping/products.md`](../06-shopping/products.md). What waits for Zel: [`OPEN-DECISIONS.md`](../OPEN-DECISIONS.md).

## Rules
- A new wall light takes its power from the nearest socket, or from that socket's wire in the wall: no new cable from the fuse board, no cutting into the concrete ceiling (Zel, 2026-11-29 and 2026-12-06).
- A wire runs straight up to the ceiling from every existing box (the electrician; not measured). Find it with a detector before drilling near it.
- Where a new cable starts at an existing wire, the electrician picks the joint: a small box with a lid ("razvodna kutija"), or a second cable pulled up the same pipe from the box below.
- Switches are VIMAR Neve Up push-buttons, one module each ([VIMAR page](https://zsvedic.github.io/Hrneticka-flat/06-shopping/vimar-neve-up-shelly.html)). The Shelly module sits behind them. Carbon matt where people touch them, white above eye height ([rule](../03-design/README.md#whole-flat)); Zel buys the plates, the builder fits them. Which module is which: [Shelly modules](https://zsvedic.github.io/Hrneticka-flat/05-works/shelly-modules.html).
- A neutral wire (blue) in every switch box. A shutter switch box has none: a blue wire is pulled down its pipe, from the box its brown wire comes from.
- A square on a drawing (red) = do not drill yet: an open decision is in the way.
- Cable lines on the drawings are a proposal: the electrician picks the real route.
- Heights and distances come from the model, to the centre of the box.

## Change something
1. **Where it is:** move or add it in the model ([`04-model`](../04-model/README.md)).
2. **What it is:** edit its row in [`lights.md`](lights.md) or [`boxes.md`](boxes.md) (a new product also needs a row in [`products.md`](../06-shopping/products.md)).
3. **Run** `<venv>/bin/python 05-works/scripts/rooms.py`, then `<venv>/bin/python 05-works/scripts/sheets.py` and `python3 06-shopping/scripts/shopping.py`. Fix every WARNING. The first two need a venv with matplotlib. `sheets.py` also draws the wiring pictures of [`wiring.md`](wiring.md).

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
- **Cut-outs** (portrait): cut along the dashed line. The number is the dot on the wall sheet. The cross is the point the height and the distance refer to.
- Only boxes are at real size: switches, sockets, bed buttons, presence sensors, the display, the 24 V box covers. A lamp gets a small card that marks its outlet.
- **Black and white works:** the shape of a dot says its state (filled = new, ring = existing that changes, square = do not drill yet, small dotted ring = no work). A cable inside drywall is a thin dashed line; a cable cut into concrete is a thick line with ticks. An existing wire is a grey dash-dot line.
- **Printed an earlier file?** [`print-again.gen.pdf`](print-again.gen.pdf) holds only the pages that changed since. A changed cut-out replaces the old one with the same number. Made with `scripts/sheets.py --again <list>`; the list of what changed is typed by hand.
- **Module pages** (portrait), after the first page: which Shelly module sits in which box, by room. The dot colour is the colour of the module's box ([Shelly page](https://zsvedic.github.io/Hrneticka-flat/05-works/shelly-modules.html)).
- **Wiring pages** (portrait), last: the rules and a drawing per module from [`wiring.md`](wiring.md).
