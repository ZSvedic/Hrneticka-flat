# Hrnetička light points

**Version:** v32 (2026-12-01)

**Positions are in the model** (`04-model/Hrneticka.sh3d`); `electrician.py` reads them from there for the electrician files. This file says what each light is and whether it is decided.

- Codes: `room-what-number`; old labels (1–21, A16, D, K, M1 …) in `old-codes.md`.
- Control: every light is smart. Each room group has up/down switches; up steps to the next brighter scene, down to the next darker (Zel, 2026-12-01; groups and steps in `smart-home.md` sections 1 and 5). In the "Control / group" column: room group and step, then the render group in the mixer (ambient, ceiling, day).
- New wall lights are fed from the nearest socket (no new cables from the board, no cutting the concrete ceiling).
- "Up/down" = cylinder wall light with two GU10 lamps, IKEA LEDARE LED1931R5, 345 lm, 2700 K, 36° (at IKEA Croatia now SOLHETTA 345 lm dimmable). Plain bulbs, each wall light dimmed by its own Shelly Dimmer Gen4 (Zel, 2026-11-30, smart-home open point 12 B). "Shielded" = wide shielded up/down reading light, base on the wall.

## Rules for all lights (Zel, 2026-11-27)
- CRI 90 or more for every lamp; 95 or more for the picture lights (the chosen Paulmann Xana has > 90: Zel accepted it, 2026-12-01).
- Ambient lights 2700 K; ceiling lights may be 3000 K. (The model still renders the TV pucks, kitchen bar and hall bar at 3000 K.)
- Picture lights: tube about 10 cm above the picture's top edge; width one third to one half of a landscape picture, about half of a portrait one.
- Picture lights (Zel, 2026-12-01): Paulmann Xana 95575, 35.3 cm, 420 lm, 2700 K, 24 V, arm about 25 cm. Chain: socket circuit 230 V → 24 V power supply → Shelly Plus RGBW PM (dims the 24 V) → thin 24 V cable in the wall → lamp. The power supply and the Shelly sit in a flush box with a cover next to the socket that feeds the light (marker `<code>: 24 V box` in the model). For living-picture-light-1 they sit behind the TV shelf, shared with living-led-strip-1. Where two bars light one picture, they share one cable and dim together.
- Night lights (Zel, 2026-11-30): IKEA MÖRKRÄDD LED plug-in night lights with a light sensor (on when dark), white, in two double sockets: living-socket-1 (Living room south wall, below the intercom, made double) and the new hall-socket-1 (Hall north wall at the T, fed from bedroom-socket-3). No light codes; not smart.

## Lights
| Code | What | Product | Control / group | Status | Note |
|---|---|---|---|---|---|
| **Living room** | | | | | |
| living-ceiling-light-1, -2, -3 | ceiling lamps (as built) | smart ceiling lamp | living group: -3 from step 3 (kitchen), -1 and -2 at step 4 / ceiling | decided | |
| living-pendant-1 | dining pendant on the existing ceiling point | IKEA PILSKOTT LED pendant 97, 1,100 lm (owned) | living group, from step 2 (dining) / ambient | **waits: dining point** | model hangs it over the table centre, not at the measured ceiling point (`02-as-built/as-built.md`). Options: A1 move the outlet in a painted surface channel; A2 chase the ceiling (breaks the no-ceiling-cut rule); C move the table. Higher end towards the kitchen |
| living-picture-light-1 | over the bicycle picture | Paulmann Xana 35 (1 bar) | living group, from step 1 / ambient | **waits: picture size** | 24 V from the TV shelf (Shelly output 3, see living-led-strip-1); replaces the old ceiling track |
| living-picture-light-2 | over the painting | Paulmann Xana 35, 2 bars side by side (70) | living group, from step 1 / ambient | **waits: painting not chosen** | 24 V box next to living-socket-6 (concrete); painting assumed 150×70 |
| living-picture-light-3 | over the Canadair picture (210×60) | Paulmann Xana 35, 2 bars side by side (70); a short wall channel joins the outlet to both arms | living group, from step 1 / ambient | **waits: picture size** | 24 V box next to living-socket-1 (drywall); replaces 3 ceiling spots (the AC would shade the wall) |
| living-shelf-light-1, -2 | LED pucks under the TV shelf | IKEA MITTLED (or any 24 V puck) | living group, from step 1 / ambient | decided | TV Shelly output 2 (see living-led-strip-1) |
| living-led-strip-1 | up-light strip behind a raised 5 cm lip on the TV shelf, full 250 | LED strip, 150 lm/m | living group, from step 1 / ambient | decided | dimmer than the niche. Behind the shelf: one 24 V power supply (60 W) + one Shelly Plus RGBW PM, outputs 1 this strip, 2 the pucks, 3 living-picture-light-1 |
| living-led-strip-2 | kitchen bar under the wall cabinets, a third of the cabinet depth from the wall | LED bar, 900 lm/m, 2700 K | living group: 40 % at steps 1–2, 100 % from step 3 / ambient | decided | worktop needs 300–500 lx |
| living-floor-lamp-1, -2 | floor lamps | IKEA PILSKOTT LED floor lamp 112, 700 lm (owned) | living group, from step 1 / ambient | decided | plain always-on sockets; lamp places are free |
| living-table-lamp-1 | table lamp on the side table | lamp + smart bulb | living group, from step 1 / ambient | decided | always-on socket |
| living-table-lamp-2 | lamp in the model | – | render: ambient | model only | not in any plan; check what it is |
| **Hall** | | | | | |
| hall-spot-1 … -5 | ceiling spots (as built) | GU10, plain bulbs + one Shelly Dimmer Gen4 per circuit (open point 12 B) | living group, step 4 / ceiling | decided | no change |
| hall-picture-light-1 | over the vertical artwork at the T | Paulmann Xana 35 (1 bar) | living group, from step 1 / ambient | **waits: artwork not chosen** | 24 V box next to hall-socket-1 (drywall); artwork assumed 90×140; replaces two lights by the front door |
| hall-led-strip-1 | bar hidden behind the front of the top cabinet in the wardrobe niche | LED bar 140, 300 lm/m, 2700 K | living group, from step 1 / ambient | decided | feed route from the bedroom to check on site |
| **Corridor** | | | | | |
| corridor-spot-1, -2 | ceiling spots (as built) | GU10, as hall | living group, step 4 / ceiling | decided | |
| corridor-led-strip-1 | shelf niche: profiles under 4 shelves and the niche ceiling (5 × 58), one feed plus room for the 24 V driver | LED profile with opal cover, 200 lm/m | living group, from step 1 / ambient | decided | |
| **Bedroom** | | | | | |
| bedroom-ceiling-light-1 | ceiling lamp (as built) | smart ceiling lamp | Bedroom group, step 2 / ceiling | decided | |
| bedroom-wall-light-1 | west drywall, north of the bedroom-bathroom door | up/down | Bedroom group, from step 1 / ambient | decided | on drywall, not the concrete north wall (easier) |
| bedroom-wall-light-2, -3 | bedside lights either side of the bed: one head up (wall and ceiling), one down (nightstand; turns to the pillow for reading) | Philips Wyatt 2× GU10, black (Zel, 2026-12-01) | Bedroom group, from step 1; own bed up/down pair (bedroom-button-1, -2) / ambient | decided | bed centred between the bedside sockets; balcony door misses the bed |
| bedroom-led-strip-1 | up-light on the wardrobe top behind a raised 5 cm lip on the front edge, lights the west wall | LED bar 160, 300 lm/m | Bedroom group, from step 1 / ambient | decided | feed and driver above the wardrobe |
| bedroom-floor-lamp-1 | removed (Zel, 2026-12-01) | – | – | removed | its socket bedroom-socket-5 is removed too |
| (no code) | wardrobe interior light, on when the door opens | – | own door switch; master "all off" | decided | power from the existing double socket behind the wardrobe (bedroom-socket-4); no new point; not in the model |
| **Bedroom bathroom** | | | | | |
| bedroom-bath-ceiling-light-1 | ceiling lamp Ø30, IP44 | plain lamp on a Shelly channel | Bedroom-bathroom group (bedroom-switch-3, bedroom-bath-switch-1), step 2 / ceiling | decided | |
| bedroom-bath-mirror-light-1 | west mirror on the existing mirror outlet | mirror 70×70 with LED border, about 1,000 lm, 2700 K | Bedroom-bathroom group, from step 1 / ambient | decided | |
| bedroom-bath-mirror-light-2 | east mirror | as -1 | Bedroom-bathroom group, from step 1 / ambient | **waits: open point 14** | how the feed gets there (`smart-home.md`) |
| **Bathroom** | | | | | |
| bath-ceiling-light-1 | ceiling lamp Ø30, IP44 | plain lamp on a Shelly channel | Bathroom group (bath-switch-1), step 2 / ceiling | decided | |
| bath-mirror-light-1 | mirror over the basin | mirror 70×70 with LED border, about 1,000 lm, 2700 K | Bathroom group, from step 1 / ambient | decided | |
| **Laundry** | | | | | |
| laundry-spot-1 … -6 | ceiling spots (as built) | GU10, as hall | Laundry group (laundry-switch-1), step 2 / ceiling | decided | |
| laundry-wall-light-1 | south wall, opposite the kid-room socket | up/down | Laundry group, from step 1; render: ambient | decided | not on the ambient scenes: an empty laundry shouldn't light up |
| laundry-cable-end-1 | feed for the closet interior light, on when the door opens | – | own door switch; master "all off" | **waits: carpenter** | inside the planned closets |
| **Kid room (Sara, 17)** | | | | | |
| kid-ceiling-light-1, -2 | ceiling lamps (as built) | smart ceiling lamp | Kid-room group (kid-switch-1), step 2 / ceiling | decided | |
| kid-wall-light-1 | reading light above the pillow at the bed's south end | shielded | Kid-room group, from step 1; own button kid-button-1 / ambient | decided | reads for the bed and the corner chair |
| kid-wall-light-2, -3 | desk lights left (north) and right (south) of the desk | up/down (white) | Kid-room group, from step 1 / ambient | decided | pinboard between them |
| kid-led-strip-1 | up-light on the wardrobe top behind a raised 5 cm lip on the front edge, lights the north wall | LED bar 150, 300 lm/m | Kid-room group, from step 1 / ambient | decided | |
| **Guest room** | | | | | |
| guest-ceiling-light-1 | ceiling lamp (as built) | smart ceiling lamp | Guest-room group (guest-switch-2), step 2 / ceiling | decided | |
| guest-wall-light-2 | east wall, halfway between the open door leaf and the desk | up/down | Guest-room group, from step 1 / ambient | decided | no light south of the desk (old 14 removed) |
| guest-wall-light-1 | reading light over the sofa bed, straight across from guest-wall-light-2 | shielded | Guest-room group, from step 1; own button guest-button-1 / ambient | decided | |
| guest-table-lamp-1 | lamp in the model | – | render: ambient | model only | not in any plan; check what it is |
| **Terrace, Balcony** | | | | | |
| terrace-wall-light-1, -2 | facade lamps (installed) | smart bulbs or one module | Terrace group (up/down at living-switch-1 and living-switch-2) | decided | |
| balcony-wall-light-1 | outdoor wall lantern (real, Zel 2026-12-01) | – | Balcony group (up/down at bedroom-switch-1) | decided | feed: check on site (likely through bedroom-switch-1); Shelly 1PM Mini Gen4 or smart bulb |

## Sockets for lamps
- living-floor-lamp-1, -2 and living-table-lamp-1 use existing sockets. bedroom-floor-lamp-1 and its socket bedroom-socket-5 are removed (2026-12-01).
- Night lights: living-socket-1 becomes a double socket; new double socket hall-socket-1 (there was no socket in the Hall or Corridor).
- No socket is switched: the PILSKOTT lamps are smart and need constant power.

## Open
- Smart-home open points 5–14: `smart-home.md`.
- Picture lights wait for the real pictures; the dining pendant waits for Zel (above).
