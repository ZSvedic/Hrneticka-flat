# Open decisions (Zel)

The one list of what waits for Zel. Each line points to the file with the details and options. Updated at the end of every session: add new items, and remove settled ones (the decision goes into that module's file and journal).

**Version:** v47 (2026-12-04)

## Design
| # | Decision | Options | Details |
|---|---|---|---|
| <a id="d1"></a>1 | **living-pendant-1 vs the dining table.** The real ceiling outlet (measured, `02-as-built/as-built.md`) is not over the model's table centre but over its north edge | A1 move the outlet to the pendant in a painted surface channel · A2 chase the ceiling (breaks the no-ceiling-cut rule) · C move the table to the outlet (less room to the kitchen worktop) | `05-works/light-points.md` living-pendant-1; `02-as-built/as-built.md` |
| <a id="d3"></a>3 | **Paintings** for living-picture-light-2 and hall-picture-light-1 are not chosen yet (sizes assumed 150×70 and 90×140); also confirm the real size of the bicycle (72×91) and Canadair (210×60) pictures. Their light points and 24 V boxes wait | – | [`05-works/lights.md`](05-works/lights.md) |
| <a id="d19"></a>19 | **Terrace and Balcony floor** | A wood decking · B tiles 60×60 · C artificial grass | `03-design/design.md` Terrace |
| <a id="d20"></a>20 | **Terrace shade:** pergola or sails; mounting on the building likely needs co-owner approval | A pergola · B sails | `03-design/design.md` Terrace |

## Smart home (`05-works/smart-home.md` section 3)
| # | Open point |
|---|---|
| <a id="d6"></a>6 | Constant power to smart lights at each switch position |
| <a id="d7"></a>7 | Master-switch wiring (cuts the ceiling circuits?); the box by the front door must take two switches ("all off" + living up/down) |
| <a id="d13"></a>13 | Remotes if no module fits: A RODRET (AAA) · B kinetic · C keep looking |
| <a id="d21"></a>21 | Shelly Wall Switch fronts (70×70 mm) on the boxes: each gets a Shelly frame (14 × 1-gang, 3 × 2-gang; on the shopping list), but Shelly gives no screw spacing and no adapter for Italian boxes. Does a front fit each box (sample on one box)? living-switch-1 (4-module oval) doesn't: its new, bigger box must take the front. Two fronts side by side: living-switch-2, hall-switch-2, masbed-switch-1. Front views of every box: last pages of the electrician PDF and the brief |
| <a id="d22"></a>22 | **Later, not in the first offer** (Zel, 2026-12-03): joining the 2 Daikin AC units, the TV (model: Samsung or LG) and the IKEA DIRIGERA to Home Assistant; then whether the Daikin heat pump joins "all off". Until then "all off" = lights and shutters. (Presence sensors decided: 8 × Shelly Presence Gen4 on USB-C boxes) |
| <a id="d23"></a>23 | Exact spot and circuit of tech-hub-1: proposed above the shelf over the machines, on the washing machine's circuit (F18) |
| <a id="d14"></a>14 | Feed for the second Master bathroom mirror (masbath-mirror-light-2): A chase · B low-voltage cable · C one wide mirror |
| <a id="d24"></a>24 | **Where each wall-light dimmer sits** (Shelly Dimmer Gen3, about 40×40×20 mm): A in the box of the feeding socket (is there room behind the socket?) · B in a new flush box at the lamp · C inside the lamp's base (NYMÅNE: check the sample, item 16). The room pages show every wall light as waiting on this |
| <a id="d26"></a>26 | **Box of the wall display** ([living-display-1](05-works/rooms/living.gen.md#living-display-1), Shelly Wall Display X2i): box type and depth from the display's manual; then the electrician makes the new box |

## Site checks and samples (Zel)
| # | What |
|---|---|
| <a id="d15"></a>15 | Check: which switch boxes already have a neutral (blue wire seen in living-switch-1 and -3, confirm with a tester; the rest get one, smart-home point 8), number of shutters (one Shelly 2PM per motor, point 9 decided; living-switch-2 settled: 2); whether the mirror outlets have their own wire at hall-switch-3 and masbed-switch-3, and whether the round cover over the Guest bathroom basin is the mirror outlet; exact spots of tech-switch-2 and guest-switch-1 (read from photos); not measured on 2026-12-02 (short visit): the Hall boxes, Living-room box depths, bedside heights, wall material (knock test); where the Balcony lantern (balcony-wall-light-1) is fed from (through masbed-switch-1?); what the rocker in masbed-socket-1 switches; whether a vanity 90 wide fits between the guest bathroom's basin centre and the bath as modelled (basin centre to the bath edge, basin centre to the niche step); the free height under the sofa Zel buys (the C table's foot needs 3 cm); correct the box depths read from IMG_2534–2540 if they are wrong (`02-as-built/as-built.md`). **Boxes to measure** (shape: round or rectangular, number of modules, depth; marked "?" on the box pages; Zel, 2026-12-03): living-switch-2, -3, -4; hall-switch-1, -2, -3; masbed-switch-1, -2, -3; tech-switch-1, -2; kid-switch-1, -2, -3; guest-switch-1, -2; masbed-socket-2 (about 2 modules: 09203 + 09066 must fit); masbath-socket-1 and guesbath-socket-1 (a free module for the USB-C outlet of the presence sensor?); living-display-1 (box type from the display's manual) |
| <a id="d16"></a>16 | Buy samples: VIMAR 09066 + 09203 (do both fit in the south bedside box, masbed-socket-2?); SOLHETTA GU10 + one Shelly Dimmer Gen3 (smooth dimming at 2 × 2.5 W? the Gen4 is sold out); one Shelly Wall Switch with its frame on a real box (item 21), NYMÅNE (black enough? cable entry?), Explore Long; Philips Wyatt in the Art Rasvjeta showroom before buying (heads flat to the wall, one up and one down, hinges hold: `06-shopping` section 5); Paulmann Xana + Shelly Plus RGBW PM + Mean Well LPV-20-24 (smooth dimming? cable from the wall behind the bracket? does the head tilt?) |
| <a id="d17"></a>17 | REA 70×70 mirror: colour temperature, IP44, hardwired, light at the edge ([products](06-shopping/products.md)) |
| <a id="d18"></a>18 | The exact name of the "Prigine Rasvjeta" shop |
| <a id="d25"></a>25 | Ask the carpenter where the cable for the closet light must come out ([tech-cable-end-1](05-works/rooms/tech.gen.md#tech-cable-end-1), Technical room) |
| <a id="d27"></a>27 | **Two walls where the old electrician list and the architect's plan differ** (the room pages follow the plan; knock on the wall to settle it). 1: Master bathroom north wall with the two mirrors ([masbath-mirror-light-1, -2](05-works/rooms/masbath.gen.md)): the plan says concrete (outside wall to the Balcony), the old list said drywall. 2: [living-picture-light-3](05-works/rooms/living.gen.md#living-picture-light-3): in the model its outlet sits between the two bars, on the concrete part of the south wall; the old list wanted it in the drywall part (about 65 cm to the west, cable channel on the wall to both bars). A move the outlet to the drywall · B keep it and cut into concrete |

## Waiting on the above
- **Smart-home consultants:** offer received 2026-12-02, corrections requested. Send them the corrections (Zel's draft reply is in `private/`, not published) with links to [`05-works/smart-home.md`](05-works/smart-home.md) and the [room pages](05-works/README.md). Their revised offer may settle 7, 13 and 21.
- **Electrician:** 57 points on the [room pages](05-works/README.md): 26 new, 20 existing ones that change, 11 marked "do not drill yet" (they wait for items 3, 14, 23, 25, 26). Walk-through with the print file first.
- **Shopping list:** [`06-shopping/shopping-list.gen.md`](06-shopping/shopping-list.gen.md), about 4,550 €. Its column "Open" names the item each product waits for.
