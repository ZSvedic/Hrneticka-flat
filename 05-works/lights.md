# Lights

One row per light: the single home for what each light is. Positions are in the model. The room pages (`rooms/`), the shopping list and the render lamps are made from this table.

**Columns**
- **Product:** the name as in `06-shopping/products.md`. In brackets when nothing is bought: `(owned)`, `(installed)`, `(as built)`, `(not chosen)`, `(model only)`, `(carpenter)` = the carpenter brings it.
- **Lamps, Bulbs:** how many of the product this code takes, and the bulbs per lamp.
- **Step 1 … 4:** the brightness in each step of the room's up/down switch. `sensor` = on, brightness follows the daylight; `off`; `on`; or a percentage.
- **Dimmed by:** the device that switches or dims the light. `smart bulb` or `smart lamp` = the lamp itself. `→ code` = shares the device of that light or box.
- **Feed:** the socket or outlet the light takes power from (a code from `boxes.md`).
- **Work:** `new outlet`, `existing outlet` or `none`. Put `wait:` in front while it must not be drilled yet. A new one in concrete is marked AFTER THE INSPECTION ([HRN047](../issues/HRN047-works-in-two-phases-before-and-after.md)); put `now:` in front if the electrician does it before.
- **Waits:** the numbers of the open issues it waits for (3 = [HRN003](../issues/HRN003-paintings-not-chosen-living-room-east.md)); the list: [`OPEN-DECISIONS.md`](../OPEN-DECISIONS.md).
- **Render:** the light group and the lamp type for the lighting renders (both are defined in [`07-blender/groups.json`](../07-blender/groups.json)); `–` = not rendered.

A line of text under a room's title is shown at the top of that room's page.

## Living room
| Code | What | Product | Lamps | Bulbs | Step 1 ambient | Step 2 dining | Step 3 kitchen | Step 4 full | Dimmed by | Feed | Work | Waits | Render |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| living-ceiling-light-2 | ceiling lamp over the sofa | (not chosen) ceiling fitting | 1 | 1 × IKEA SOLHETTA E27 1055 lm | off | off | off | 100 % | → living-switch-1 | existing ceiling outlet | none | – | ceiling ceiling |
| living-ceiling-light-3 | ceiling lamp by the kitchen | (not chosen) ceiling fitting | 1 | 1 × IKEA SOLHETTA E27 1055 lm | off | off | 100 % | 100 % | → living-switch-1 | existing ceiling outlet | none | – | ceiling ceiling |
| living-pendant-1 | dining pendant, dimmable (Zel, 2026-12-07); the owned PILSKOTT is not used here | (not chosen) dimmable pendant | 1 | – | off | 80 % | 80 % | 100 % | → living-switch-1 | existing ceiling outlet | none | 1 | pendant pbar |
| living-picture-light-1 | light over the bicycle picture | Paulmann Xana 95575 | 1 | – | sensor | sensor | sensor | 100 % | → living-led-strip-1 | living-led-strip-1 | now: new outlet | 16 | artD piclight |
| living-picture-light-2 | light over the painting (not chosen), two bars | Paulmann Xana 95575 | 2 | – | sensor | sensor | sensor | 100 % | → living-picture-light-2: 24 V box | living-picture-light-2: 24 V box | now: new outlet | 16 | artE piclight |
| living-picture-light-3 | light over the Canadair picture (two bars; cable channel on the wall from the outlet) | Paulmann Xana 95575 | 2 | – | sensor | sensor | sensor | 100 % | → living-picture-light-3: 24 V box | living-picture-light-3: 24 V box | wait: new outlet | 3, 16 | artS piclight |
| living-shelf-light-1 | LED puck under the TV shelf | IKEA MITTLED LED spot | 1 | – | sensor | sensor | sensor | 100 % | → living-led-strip-1 | living-led-strip-1 | none | – | tv puck |
| living-shelf-light-2 | LED puck under the TV shelf | IKEA MITTLED LED spot | 1 | – | sensor | sensor | sensor | 100 % | → living-led-strip-1 | living-led-strip-1 | none | – | tv puck |
| living-led-strip-1 | up-light on the TV shelf, behind a raised lip. Its power supply and dimmer sit in the TV unit, plugged into living-socket-5; a 4-wire 24 V cable (+ and three −, at least 1.5 mm²) goes from a new round 60 mm box beside living-socket-4 up a chase in the wall to the shelf (as built 2026-12-19). They also feed the two pucks and living-picture-light-1, on a branch of the same chase | One Light COB strip 7844/EW | 1 | – | sensor | sensor | sensor | 100 % | Shelly Plus RGBW PM; Mean Well LPV-60-24 | living-socket-5 | none | – | tvshelf shelfup |
| living-led-strip-2 | kitchen bar under the wall cabinets. Its power supply and dimmer sit inside the corner wall cabinet, at a new outlet fed by the existing cable living-cable-end-1 (Zel, 2026-12-18) | One Light COB strip 7843E/EW | 1 | – | 40 % | 40 % | 100 % | 100 % | Shelly Plus RGBW PM; Mean Well LPV-60-24 | living-cable-end-1 | new outlet | – | kitchen bar |
| living-floor-lamp-2 | floor lamp beside the TV | (owned) IKEA PILSKOTT LED floor lamp 112 | 1 | – | sensor | sensor | sensor | 100 % | smart lamp | a socket, always on | none | – | low lowbar |
| living-table-lamp-2 | table lamp, only in the model | (model only) | 1 | – | – | – | – | – | – | – | none | – | other desk |

## Hall
| Code | What | Product | Lamps | Bulbs | Step 1 ambient | Step 2 dining | Step 3 kitchen | Step 4 full | Dimmed by | Feed | Work | Waits | Render |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hall-spot-1 | ceiling spot | (as built) recessed spot | 1 | 1 × IKEA SOLHETTA GU10 | off | off | off | 100 % | → hall-switch-1 | existing ceiling outlet | none | – | hallspots gu10 |
| hall-spot-2 | ceiling spot | (as built) recessed spot | 1 | 1 × IKEA SOLHETTA GU10 | off | off | off | 100 % | → hall-switch-1 | existing ceiling outlet | none | – | hallspots gu10 |
| hall-spot-3 | ceiling spot | (as built) recessed spot | 1 | 1 × IKEA SOLHETTA GU10 | off | off | off | 100 % | → hall-switch-1 | existing ceiling outlet | none | – | hallspots gu10 |
| hall-spot-4 | ceiling spot | (as built) recessed spot | 1 | 1 × IKEA SOLHETTA GU10 | off | off | off | 100 % | → hall-switch-1 | existing ceiling outlet | none | – | hallspots gu10 |
| hall-spot-5 | ceiling spot | (as built) recessed spot | 1 | 1 × IKEA SOLHETTA GU10 | off | off | off | 100 % | → hall-switch-1 | existing ceiling outlet | none | – | hallspots gu10 |
| hall-picture-light-1 | light over the artwork (not chosen) | Paulmann Xana 95575 | 1 | – | sensor | sensor | sensor | 100 % | → hall-picture-light-1: 24 V box | hall-picture-light-1: 24 V box | wait: new outlet | 3, 16 | artH piclight |
| hall-led-strip-1 | light bar in the wardrobe niche, behind the front of the top cabinet | One Light COB strip 7844/EW | 1 | – | sensor | sensor | sensor | 100 % | Shelly Plus RGBW PM; Mean Well LPV-60-24 | masbed-socket-4 | new outlet | – | hallbench hbar |

## Corridor
Part of the Living group, with the same four steps. Its switches are in the Hall: hall-switch-1 and hall-switch-2. The sensor hall-presence-1 watches the Corridor too.

| Code | What | Product | Lamps | Bulbs | Step 1 ambient | Step 2 dining | Step 3 kitchen | Step 4 full | Dimmed by | Feed | Work | Waits | Render |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| corridor-spot-1 | ceiling spot | (as built) recessed spot | 1 | 1 × IKEA SOLHETTA GU10 | off | off | off | 100 % | → hall-switch-1 | existing ceiling outlet | none | – | corrspots gu10 |
| corridor-spot-2 | ceiling spot | (as built) recessed spot | 1 | 1 × IKEA SOLHETTA GU10 | off | off | off | 100 % | → hall-switch-1 | existing ceiling outlet | none | – | corrspots gu10 |
| corridor-led-strip-1 | shelf niche: light profiles under the 4 upper shelves (of 5) and the niche ceiling | One Light COB strip 7844/EW | 1 | – | sensor | sensor | sensor | 100 % | Shelly Plus RGBW PM; Mean Well LPV-60-24 | guest-socket-2 | new outlet | – | niche profile |

## Master bedroom
| Code | What | Product | Lamps | Bulbs | Step 1 ambient | Step 2 full | Dimmed by | Feed | Work | Waits | Render |
|---|---|---|---|---|---|---|---|---|---|---|---|
| masbed-ceiling-light-1 | ceiling lamp | (not chosen) ceiling fitting | 1 | 1 × IKEA KAJPLATS E27 | off | 100 % | smart bulb | existing ceiling outlet | none | – | ceiling ceiling |
| masbed-wall-light-1 | up/down light north of the Master bathroom door | IKEA NYMÅNE up/down, hardwired, anthracite | 1 | 2 × IKEA SOLHETTA GU10 | sensor | 100 % | Shelly Dimmer Gen3 | masbed-socket-4 | new outlet | 16 | wall gu10 |
| masbed-wall-light-2 | bedside light, north side: bar upright, one head up, one down | Philips Wyatt | 1 | 2 × IKEA SOLHETTA GU10 | sensor | 100 % | Shelly Dimmer Gen3 | masbed-socket-1 | new outlet | 16 | wall gu10 |
| masbed-wall-light-3 | bedside light, south side: bar upright, one head up, one down | Philips Wyatt | 1 | 2 × IKEA SOLHETTA GU10 | sensor | 100 % | Shelly Dimmer Gen3 | masbed-socket-2 | new outlet | 16 | wall gu10 |
| masbed-led-strip-1 | up-light on top of the wardrobe | One Light COB strip 7844/EW | 1 | – | sensor | 100 % | Shelly Plus RGBW PM; Mean Well LPV-60-24 | masbed-socket-4 | new outlet | – | wardtop topup |

## Master bathroom
| Code | What | Product | Lamps | Bulbs | Step 1 mirrors | Step 2 full | Dimmed by | Feed | Work | Waits | Render |
|---|---|---|---|---|---|---|---|---|---|---|---|
| masbath-ceiling-light-1 | ceiling lamp, splash-proof (IP44) | IKEA BARLAST ceiling light | 1 | – | off | on | → masbed-switch-3 | existing ceiling outlet | none | – | ceiling bath |
| masbath-mirror-light-1 | one wide mirror with light (Zel, 2026-12-07) | (not chosen) LED mirror 150×70 | 1 | – | on | on | → masbath-presence-1 | existing mirror outlet, always on | existing outlet | 15, 17 | mirrorbar mirrorbar |

## Guest bathroom
| Code | What | Product | Lamps | Bulbs | Step 1 mirror | Step 2 full | Dimmed by | Feed | Work | Waits | Render |
|---|---|---|---|---|---|---|---|---|---|---|---|
| guesbath-ceiling-light-1 | ceiling lamp, splash-proof (IP44) | IKEA BARLAST ceiling light | 1 | – | off | on | → hall-switch-3 | existing ceiling outlet | none | – | ceiling bath |
| guesbath-mirror-light-1 | mirror with light over the basin | REA LED mirror 70×70 TOP | 1 | – | on | on | → guesbath-presence-1 | existing mirror outlet (round white cover over the basin), always on | existing outlet | 15, 17 | mirrorbar mirrorbar |

## Technical room
| Code | What | Product | Lamps | Bulbs | Step 1 wall light | Step 2 full | Dimmed by | Feed | Work | Waits | Render |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tech-spot-1 | ceiling spot | (as built) recessed spot | 1 | 1 × IKEA SOLHETTA GU10 | off | 100 % | → tech-switch-1 | existing ceiling outlet | none | – | ceiling gu10 |
| tech-spot-2 | ceiling spot | (as built) recessed spot | 1 | 1 × IKEA SOLHETTA GU10 | off | 100 % | → tech-switch-1 | existing ceiling outlet | none | – | ceiling gu10 |
| tech-spot-3 | ceiling spot | (as built) recessed spot | 1 | 1 × IKEA SOLHETTA GU10 | off | 100 % | → tech-switch-1 | existing ceiling outlet | none | – | ceiling gu10 |
| tech-spot-4 | ceiling spot | (as built) recessed spot | 1 | 1 × IKEA SOLHETTA GU10 | off | 100 % | → tech-switch-1 | existing ceiling outlet | none | – | ceiling gu10 |
| tech-spot-5 | ceiling spot | (as built) recessed spot | 1 | 1 × IKEA SOLHETTA GU10 | off | 100 % | → tech-switch-1 | existing ceiling outlet | none | – | ceiling gu10 |
| tech-spot-6 | ceiling spot | (as built) recessed spot | 1 | 1 × IKEA SOLHETTA GU10 | off | 100 % | → tech-switch-1 | existing ceiling outlet | none | – | ceiling gu10 |
| tech-wall-light-1 | up/down light on the south wall | IKEA NYMÅNE up/down, hardwired, anthracite | 1 | 2 × IKEA SOLHETTA GU10 | sensor | 100 % | Shelly Dimmer Gen3 | kid-socket-2 | new outlet | 16 | techwall gu10 |
| tech-cable-end-1 | cable for the light inside the closet: 24 V, at most 5 W; on when the door opens, not in the steps | (carpenter) closet light | 1 | – | – | – | → living-picture-light-3: 24 V box | living-picture-light-3: 24 V box | wait: new outlet | 3, 25 | – |

## Kid room
| Code | What | Product | Lamps | Bulbs | Step 1 ambient | Step 2 full | Dimmed by | Feed | Work | Waits | Render |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kid-ceiling-light-1 | ceiling lamp | (not chosen) ceiling fitting | 1 | 1 × IKEA SOLHETTA E27 1055 lm | off | 100 % | → kid-switch-1 | existing ceiling outlet | none | – | ceiling ceiling |
| kid-ceiling-light-2 | ceiling lamp | (not chosen) ceiling fitting | 1 | 1 × IKEA SOLHETTA E27 1055 lm | off | 100 % | → kid-switch-1 | existing ceiling outlet | none | – | ceiling ceiling |
| kid-wall-light-1 | reading light at the bed head | IKEA NYMÅNE up/down, hardwired, white | 1 | 2 × IKEA SOLHETTA GU10 | sensor | 100 % | Shelly Dimmer Gen3 | kid-socket-1 | new outlet | 16 | wall gu10 |
| kid-wall-light-2 | desk light, north of the desk | IKEA NYMÅNE up/down, hardwired, white | 1 | 2 × IKEA SOLHETTA GU10 | sensor | 100 % | Shelly Dimmer Gen3 | kid-socket-3 | now: new outlet | 16 | wall gu10 |
| kid-wall-light-3 | desk light, south of the desk | IKEA NYMÅNE up/down, hardwired, white | 1 | 2 × IKEA SOLHETTA GU10 | sensor | 100 % | Shelly Dimmer Gen3 | kid-socket-3 | now: new outlet | 16 | wall gu10 |
| kid-led-strip-1 | up-light on top of the wardrobe | One Light COB strip 7844/EW | 1 | – | sensor | 100 % | Shelly Plus RGBW PM; Mean Well LPV-60-24 | kid-socket-2 | new outlet | – | wardtop topup |

## Guest room
| Code | What | Product | Lamps | Bulbs | Step 1 ambient | Step 2 full | Dimmed by | Feed | Work | Waits | Render |
|---|---|---|---|---|---|---|---|---|---|---|---|
| guest-ceiling-light-1 | ceiling lamp | (not chosen) ceiling fitting | 1 | 1 × IKEA SOLHETTA E27 1055 lm | off | 100 % | → guest-switch-2 | existing ceiling outlet | none | – | ceiling ceiling |
| guest-wall-light-1 | reading light over the sofa bed | IKEA NYMÅNE up/down, hardwired, anthracite | 1 | 2 × IKEA SOLHETTA GU10 | sensor | 100 % | Shelly Dimmer Gen3 | guest-socket-3 | new outlet | 16 | wall gu10 |
| guest-wall-light-2 | up/down light between the door and the desk | IKEA NYMÅNE up/down, hardwired, anthracite | 1 | 2 × IKEA SOLHETTA GU10 | sensor | 100 % | Shelly Dimmer Gen3 | guest-socket-1 | new outlet | 16 | wall gu10 |
| guest-table-lamp-1 | table lamp, only in the model | (model only) | 1 | – | – | – | – | – | none | – | other desk |

## Terrace
One step: on. The up/down pairs are at living-switch-2 (Living room) and kid-switch-2 (Kid room).

| Code | What | Product | Lamps | Bulbs | Step 1 on | Dimmed by | Feed | Work | Waits | Render |
|---|---|---|---|---|---|---|---|---|---|---|
| terrace-wall-light-1 | lamp on the outside wall, already there: a black down-light, closed, most likely a GU10 inside (Zel, 2026-12-18; open it to check before buying the bulb) | (installed) outside wall lamp, down-light | 1 | 1 × IKEA SOLHETTA GU10 | 100 % | → living-switch-2 | circuit F1 (check that its wire ends in living-switch-2). A dimmable GU10 bulb makes it dimmable | none | 15 | other terrace |
| terrace-wall-light-2 | lamp on the outside wall, already there: a black down-light, closed, most likely a GU10 inside (Zel, 2026-12-18; open it to check before buying the bulb) | (installed) outside wall lamp, down-light | 1 | 1 × IKEA SOLHETTA GU10 | 100 % | → living-switch-2 | circuit F1 (check) | none | 15 | other terrace |

## Balcony
One step: on. Its switch is the third one in masbed-switch-1 (Master bedroom): the VIMAR switch stays.

| Code | What | Product | Lamps | Bulbs | Step 1 on | Dimmed by | Feed | Work | Waits | Render |
|---|---|---|---|---|---|---|---|---|---|---|
| balcony-wall-light-1 | lantern on the outside wall, already there | (installed) outdoor wall lantern | 1 | – | 100 % | Shelly 1PM Mini Gen4 | masbed-switch-1 (circuit F2): the module sits in that box, behind the lantern switch | none | – | – |
