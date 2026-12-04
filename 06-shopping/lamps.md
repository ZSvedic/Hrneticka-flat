# Hrnetička lamp table: one row per light code

**The only place** that says which product each light code is, how many lamps and bulbs it takes, and which render role it has. `scripts/lamps.py` reads it, writes the lamp and bulb counts into `shopping-list.md` (between `<!-- lamp-counts -->` markers) and checks it against the model, the render rules and the shopping list.

**How to edit** (one row per code; positions stay in the model):
- **Code:** the light code from the model (`kid-wall-light-2`). A new light in the model needs a row here.
- **Product:** the short name exactly as it starts in the shopping list's Item cell (`IKEA NYMÅNE up/down, hardwired, white`). Write it in brackets when nothing is bought: `(as built)`, `(owned) …`, `(installed) …`, `(not chosen) …`, `(model only)`.
- **Lamps:** how many of that product the code takes (2 for a picture light with two Xana bars). For LED strips 1 = one strip (bought by the roll; lengths are in the model).
- **Bulbs per lamp:** `2 × IKEA SOLHETTA GU10`, `1 × IKEA KAJPLATS E27`, `–` (LED built in) or `?` (not known yet).
- **Role:** the lamp data the renders use for it (`07-blender/groups.json`, chosen by the code in `RULES` of `07-blender/scripts/make_lights.py`); `–` if the model has no light source for it.
- Then run `<venv>/bin/python 06-shopping/scripts/lamps.py` (or system `python3`: it needs no libraries) and fix every warning it prints.

| Code | Product | Lamps | Bulbs per lamp | Role |
|---|---|---|---|---|
| living-ceiling-light-1 | (not chosen) ceiling fitting | 1 | 1 × IKEA KAJPLATS E27 | ceiling |
| living-ceiling-light-2 | (not chosen) ceiling fitting | 1 | 1 × IKEA KAJPLATS E27 | ceiling |
| living-ceiling-light-3 | (not chosen) ceiling fitting | 1 | 1 × IKEA KAJPLATS E27 | ceiling |
| living-pendant-1 | (owned) IKEA PILSKOTT LED pendant 97 | 1 | – | pbar |
| living-picture-light-1 | Paulmann Xana 95575 | 1 | – | piclight |
| living-picture-light-2 | Paulmann Xana 95575 | 2 | – | piclight |
| living-picture-light-3 | Paulmann Xana 95575 | 2 | – | piclight |
| living-shelf-light-1 | IKEA MITTLED LED spot | 1 | – | puck |
| living-shelf-light-2 | IKEA MITTLED LED spot | 1 | – | puck |
| living-led-strip-1 | One Light COB strip 7844/EW | 1 | – | shelfup |
| living-led-strip-2 | One Light COB strip 7843E/EW | 1 | – | bar |
| living-floor-lamp-2 | (owned) IKEA PILSKOTT LED floor lamp 112 | 1 | – | lowbar |
| living-table-lamp-2 | (model only) | 1 | – | desk |
| hall-spot-1 | (as built) | 1 | 1 × IKEA SOLHETTA GU10 | gu10 |
| hall-spot-2 | (as built) | 1 | 1 × IKEA SOLHETTA GU10 | gu10 |
| hall-spot-3 | (as built) | 1 | 1 × IKEA SOLHETTA GU10 | gu10 |
| hall-spot-4 | (as built) | 1 | 1 × IKEA SOLHETTA GU10 | gu10 |
| hall-spot-5 | (as built) | 1 | 1 × IKEA SOLHETTA GU10 | gu10 |
| hall-picture-light-1 | Paulmann Xana 95575 | 1 | – | piclight |
| hall-led-strip-1 | One Light COB strip 7844/EW | 1 | – | hbar |
| corridor-spot-1 | (as built) | 1 | 1 × IKEA SOLHETTA GU10 | gu10 |
| corridor-spot-2 | (as built) | 1 | 1 × IKEA SOLHETTA GU10 | gu10 |
| corridor-led-strip-1 | One Light COB strip 7844/EW | 1 | – | profile |
| masbed-ceiling-light-1 | (not chosen) ceiling fitting | 1 | 1 × IKEA KAJPLATS E27 | ceiling |
| masbed-wall-light-1 | IKEA NYMÅNE up/down, hardwired, anthracite | 1 | 2 × IKEA SOLHETTA GU10 | gu10 |
| masbed-wall-light-2 | Philips Wyatt | 1 | 2 × IKEA SOLHETTA GU10 | gu10 |
| masbed-wall-light-3 | Philips Wyatt | 1 | 2 × IKEA SOLHETTA GU10 | gu10 |
| masbed-led-strip-1 | One Light COB strip 7844/EW | 1 | – | topup |
| masbath-ceiling-light-1 | IKEA BARLAST ceiling light | 1 | – | bath |
| masbath-mirror-light-1 | REA LED mirror 70×70 TOP | 1 | – | mirrorbar |
| masbath-mirror-light-2 | REA LED mirror 70×70 TOP | 1 | – | mirrorbar |
| guesbath-ceiling-light-1 | IKEA BARLAST ceiling light | 1 | – | bath |
| guesbath-mirror-light-1 | REA LED mirror 70×70 TOP | 1 | – | mirrorbar |
| tech-spot-1 | (as built) | 1 | 1 × IKEA SOLHETTA GU10 | gu10 |
| tech-spot-2 | (as built) | 1 | 1 × IKEA SOLHETTA GU10 | gu10 |
| tech-spot-3 | (as built) | 1 | 1 × IKEA SOLHETTA GU10 | gu10 |
| tech-spot-4 | (as built) | 1 | 1 × IKEA SOLHETTA GU10 | gu10 |
| tech-spot-5 | (as built) | 1 | 1 × IKEA SOLHETTA GU10 | gu10 |
| tech-spot-6 | (as built) | 1 | 1 × IKEA SOLHETTA GU10 | gu10 |
| tech-wall-light-1 | IKEA NYMÅNE up/down, hardwired, anthracite | 1 | 2 × IKEA SOLHETTA GU10 | gu10 |
| kid-ceiling-light-1 | (not chosen) ceiling fitting | 1 | 1 × IKEA KAJPLATS E27 | ceiling |
| kid-ceiling-light-2 | (not chosen) ceiling fitting | 1 | 1 × IKEA KAJPLATS E27 | ceiling |
| kid-wall-light-1 | IKEA NYMÅNE up/down, hardwired, white | 1 | 2 × IKEA SOLHETTA GU10 | gu10 |
| kid-wall-light-2 | IKEA NYMÅNE up/down, hardwired, white | 1 | 2 × IKEA SOLHETTA GU10 | gu10 |
| kid-wall-light-3 | IKEA NYMÅNE up/down, hardwired, white | 1 | 2 × IKEA SOLHETTA GU10 | gu10 |
| kid-led-strip-1 | One Light COB strip 7844/EW | 1 | – | topup |
| guest-ceiling-light-1 | (not chosen) ceiling fitting | 1 | 1 × IKEA KAJPLATS E27 | ceiling |
| guest-wall-light-1 | IKEA NYMÅNE up/down, hardwired, anthracite | 1 | 2 × IKEA SOLHETTA GU10 | gu10 |
| guest-wall-light-2 | IKEA NYMÅNE up/down, hardwired, anthracite | 1 | 2 × IKEA SOLHETTA GU10 | gu10 |
| guest-table-lamp-1 | (model only) | 1 | – | desk |
| terrace-wall-light-1 | (installed) facade lamp, type unknown | 1 | ? | terrace |
| terrace-wall-light-2 | (installed) facade lamp, type unknown | 1 | ? | terrace |
| balcony-wall-light-1 | (installed) outdoor wall lantern | 1 | ? | – |
