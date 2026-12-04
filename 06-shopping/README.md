# 06-shopping: what to buy

| File | What |
|---|---|
| `shopping-list.md` | Fixtures, bulbs, LED strips, switches, Shelly modules, hub, sensor: product, quantity, price, shop, and the open point each item waits for |
| `lamps.md` | **The lamp table**: one row per light code (product, lamps, bulbs per lamp, render role). The only place for these facts |
| `lamps.py` | Reads `lamps.md`, writes the lamp and bulb counts into `shopping-list.md` (section 4, between `<!-- lamp-counts -->` markers) and prints warnings: model codes missing from the table or the other way round, roles that differ from `07-blender/make_lights.py` RULES or have no lamp data in `07-blender/groups.json`, shopping-list Qty cells that differ from the table |
| `images/` | Zel's product and sample photos (parquet samples, doors, bedside shelf, desk), moved from Drive 2026-11-30 without GPS |
| `journal.md` | Work log of this module |

- Shopping links and contractor contacts: Google Doc `Hrneticka-shopping-links` on Drive (stays private: it has contractors' phones and e-mails).

- Quantities come from `05-works/smart-home.md` (section 6); lamps and bulbs only from `lamps.md`.
- **A light changed** (new code, other product, other bulb): edit its row in `lamps.md`, then run `python3 06-shopping/lamps.py` from the repo root (no libraries needed; the venv python works too). Fix every WARNING (usually a Qty cell or a price total in `shopping-list.md`), then bump the shopping-list version line.
- Items name the light and point codes of the model (`kid-wall-light-2`, `masbed-button-1` …), never positions; positions live only in `04-model/Hrneticka.sh3d`.
- Prices: say where each one was seen and when; "est." = not seen on the shop's own page.
- Prefer Croatian shops (IKEA hr, Art Rasvjeta, Conrad via nabava.net), then EU shops that deliver to Croatia.
- Never buy, fill in a form or create an account: Zel orders.
