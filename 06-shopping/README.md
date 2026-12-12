# 06-shopping: what to buy

[Flat](../README.md) › Shopping

| File | What |
|---|---|
| [`shopping-list.gen.md`](shopping-list.gen.md) | **The shopping list:** one table per shop, quantity, price, the rooms that use each product. Generated: never edit |
| [`vimar-neve-up-shelly.html`](https://zsvedic.github.io/Hrneticka-flat/06-shopping/vimar-neve-up-shelly.html) | VIMAR Neve Up in carbon matt: push-buttons that work with Shelly, plates and sockets, with pictures and links to vimar.com |
| [`products.md`](products.md) | **One row per product:** link, shop, price. Plus the few things not tied to one box or light |
| `scripts/shopping.py` | The agent's tool: counts the products from [`lights.md`](../05-works/lights.md) and [`boxes.md`](../05-works/boxes.md) and writes the list |
| [`journal.md`](journal.md) | Why things are as they are: decisions, options not chosen, price dates, shop checks |

- **A quantity is counted, not typed.** A product is on the list because a light or a box needs it. The exception: the few things not tied to one box or light, typed in the last table of [`products.md`](products.md#not-tied-to-one-box-or-light). To change a quantity, change the row of that light or box, then run `python3 06-shopping/scripts/shopping.py` (no libraries needed).
- **A new product** needs a row in `products.md`: the script warns when one is missing or not used.
- Prices: "est." = not seen on the shop's own page. The dates are in the journal.
- **A new lamp:** check first which dimmer it goes on: [the rule](../05-works/smart-home.md#lamp-rule).
- Prefer Croatian shops (IKEA, Art Rasvjeta), then EU shops that deliver to Croatia.
- Never buy, fill in a form or create an account: Zel orders.
- Contractor contacts and private shopping links stay on Drive (Google Doc `Hrneticka-shopping-links`), never here.
