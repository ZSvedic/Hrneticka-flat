# 05-works: the work, room by room

[Flat](../README.md) › Works

What gets drilled, wired and made smart. Start with a room: its page shows how the room works, a plan, each wall with its boxes, lights and new cables, and the parts.

**Rooms:** [Living room](rooms/living.gen.md) · [Hall](rooms/hall.gen.md) · [Corridor](rooms/corridor.gen.md) · [Master bedroom](rooms/masbed.gen.md) · [Master bathroom](rooms/masbath.gen.md) · [Guest bathroom](rooms/guesbath.gen.md) · [Technical room](rooms/tech.gen.md) · [Kid room](rooms/kid.gen.md) · [Guest room](rooms/guest.gen.md) · [Terrace](rooms/terrace.gen.md) · [Balcony](rooms/balcony.gen.md)

| File | What |
|---|---|
| [`rooms/`](rooms/) | **A page per room**, with drawings. Generated: never edit |
| [`print.gen.pdf`](print.gen.pdf) | **The print file**, A4: a first page, one sheet per wall with work on it, one wiring page. Generated |
| [`lights.md`](lights.md) | **One row per light:** product, bulbs, brightness per step, dimmer, feed, work |
| [`boxes.md`](boxes.md) | **One row per box** (switch, socket, sensor, display): front, what it does, what is behind it, feed, work |
| [`smart-home.md`](smart-home.md) | How the control works: groups, steps, rules, circuits, open points |
| [`electrician-day-1.md`](electrician-day-1.md) | **Electrician, day 1** (2026-12-17): the rules to say, what changed, the questions, the photos |
| [`shelly-modules.html`](https://zsvedic.github.io/Hrneticka-flat/05-works/shelly-modules.html) | **The five Shelly modules:** colour, what each does, which goes behind which front |
| [`no-wifi.html`](https://zsvedic.github.io/Hrneticka-flat/05-works/no-wifi.html) | **No Wi-Fi: what still works,** room by room, and how the backup works |
| [`wiring.md`](wiring.md) | **Which wire goes into which screw** of each Shelly module, with a drawing per module. For the electrician |
| `scripts/` | The agent's tools: `data.py` reads the tables and the model, `rooms.py` writes the room pages, `sheets.py` the print file, `wiring.py` the wiring drawings in `img/` |
| [`journal.md`](journal.md) | Why things are as they are: decisions, options not chosen, facts checked once |

Positions are only in the model ([`04-model`](../04-model/README.md)). Products, links and prices are only in [`06-shopping/products.md`](../06-shopping/products.md). What waits for Zel: [`OPEN-DECISIONS.md`](../OPEN-DECISIONS.md).

## Rules
- How the switches, the neutral and the new wall lights are wired: [smart home](smart-home.md#how-it-is-built).
- A wire runs straight up to the ceiling from every existing box ([as-built](../02-as-built/README.md#electrics-as-built)). Find it with a detector before drilling near it.
- Where a new cable starts at an existing wire, the electrician picks the joint: a small box with a lid ("razvodna kutija"), or a second cable pulled up the same pipe from the box below.
- **The electrician's way** (2026-12-19, [as built](../02-as-built/README.md#electrics-as-built)): in concrete he cuts a new chase rather than pull a cable through an old pipe ("bužir"), and sets a new round 60 mm box beside a socket rather than enlarge it.
- Colours of the VIMAR fronts: [rule](../03-design/README.md#whole-flat); Zel buys the plates, the builder fits them. Which module is which: [Shelly modules](https://zsvedic.github.io/Hrneticka-flat/05-works/shelly-modules.html).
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
Print [`print.gen.pdf`](print.gen.pdf) on A4, landscape, and stick each sheet on its wall. The top 15 mm are free for the tape.

- **A wall sheet:** the wall with a number and a height at each point; below it, one row per point: where · now · later · the module behind · what works without Wi-Fi.
- **Now** = before the inspection, **Later** = after it ([HRN047](../issues/HRN047-works-in-two-phases-before-and-after.md)). These texts are the columns "Now" and "Later" of [`boxes.md`](boxes.md); a light's row is made from [`lights.md`](lights.md).
- **A wall with no work** has no sheet. Its name is on the first page.
- **Black and white works:** filled dot = new, ring = existing that changes, red square = do not drill yet, grey = no work. Dashed line = new cable in drywall, thick line with ticks = cut into concrete.
- **Last page:** the wires of each Shelly module, from the column "Short" in [`wiring.md`](wiring.md).
- **Something changed?** Print only that wall's page: page = sheet number + 1.
