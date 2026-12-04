# Lights

One row per light: the single home for what each light is. Positions are in the model. The room pages (`rooms/`), the shopping list and the print file are made from this table.

**Columns**
- **Step 1 … 4:** the brightness in each step of the room's up/down switch. `sensor` = follows the daylight; `off`; or a percentage.
- **Dimmed by:** the device that switches or dims the light. `smart bulb` = the bulb itself.
- **Feed:** the socket or outlet the light takes power from (a code from `boxes.md`).
- **Work:** `new outlet`, `existing outlet` or `none`. Put `wait:` in front while it must not be drilled yet.
- **Waits:** numbers of the open decisions in `OPEN-DECISIONS.md`.
- **Render:** the lamp type for the lighting renders (`07-blender/groups.json`).

## Kid room
| Code | What | Product | Lamps | Bulbs | Step 1 | Step 2 | Dimmed by | Feed | Work | Waits | Render |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kid-wall-light-1 | reading light at the bed head | IKEA NYMÅNE up/down, hardwired, white | 1 | 2 × IKEA SOLHETTA GU10 | sensor | 100 % | Shelly Dimmer Gen3 | kid-socket-1 | new outlet | 24 | gu10 |
| kid-wall-light-2 | desk light, north of the desk | IKEA NYMÅNE up/down, hardwired, white | 1 | 2 × IKEA SOLHETTA GU10 | sensor | 100 % | Shelly Dimmer Gen3 | kid-socket-3 | new outlet | 24 | gu10 |
| kid-wall-light-3 | desk light, south of the desk | IKEA NYMÅNE up/down, hardwired, white | 1 | 2 × IKEA SOLHETTA GU10 | sensor | 100 % | Shelly Dimmer Gen3 | kid-socket-3 | new outlet | 24 | gu10 |
| kid-led-strip-1 | up-light on top of the wardrobe | One Light COB strip 7844/EW | 1 | – | sensor | 100 % | Shelly Plus RGBW PM; Mean Well LPV-60-24 | kid-socket-2 | new outlet | – | topup |
| kid-ceiling-light-1 | ceiling lamp | (not chosen) ceiling fitting | 1 | 1 × IKEA KAJPLATS E27 | off | 100 % | smart bulb | existing ceiling outlet | none | – | ceiling |
| kid-ceiling-light-2 | ceiling lamp | (not chosen) ceiling fitting | 1 | 1 × IKEA KAJPLATS E27 | off | 100 % | smart bulb | existing ceiling outlet | none | – | ceiling |
