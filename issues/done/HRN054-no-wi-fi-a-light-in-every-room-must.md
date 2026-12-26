---
type: decision
status: done
priority: high
created: 2026-12-26
closed: 2026-12-26
---
# HRN054 No Wi-Fi: a light in every room must still work

Zel's brother is right: with no Wi-Fi, no light in the Kid room, the Guest room and the Terrace can be switched on. No setting can fix that: the wiring must change. The other rooms need only a setting and a small script. **Ask the electrician now: from where does the blue wire (neutral, "nula") come to kid-switch-1 and guest-switch-2?** It was planned for before Christmas ([HRN047](../HRN047-works-in-two-phases-before-and-after.md)); A needs it from the ceiling lamp's circuit.

**The rule:** a button works without Wi-Fi only if it is wired to the same Shelly module as the lamp. A Shelly i4 only reports the press over Wi-Fi: it has no lamp on it.

## What happens with no Wi-Fi
Read from [`boxes.md`](../../05-works/boxes.md), [`lights.md`](../../05-works/lights.md) and [`wiring.md`](../../05-works/wiring.md); not tried on real modules yet.

| Room | Plan today | With A |
|---|---|---|
| Living room | ❌ nothing: the buttons are set to "detached" (they only report) | ✅ sofa lamp, kitchen lamp |
| Hall, Corridor | ⚠️ 7 spots, from hall-switch-1 only; the setting is not written down | ✅ 7 spots, from hall-switch-1 only |
| Master bedroom | ✅ both bedside lights, from the bed. ❌ nothing from the door | the same |
| Both bathrooms | ❌ no light ("detached"); the fan works | ✅ ceiling lamp |
| Technical room | ⚠️ 6 spots; the setting is not written down | ✅ 6 spots |
| **Kid room** | ❌ **nothing, and no setting helps** | ✅ both ceiling lamps |
| **Guest room** | ❌ **nothing, and no setting helps** | ✅ ceiling lamp |
| **Terrace** | ❌ **nothing, and no setting helps** | ✅ both lamps, from the Living room |
| Balcony | ✅ lantern | the same |
| Shutters (10) | ✅ all work | the same |

- **Not working in any case:** LED strips, picture lights, mirrors, dining pendant, "all off", presence sensors, phones, wall display. What was on stays on: a strip or mirror goes off only at the breaker.
- **By the front door** (hall-switch-2) the buttons are dead. hall-switch-1 is 3.5 m further; the plug-in night light at hall-socket-1 needs no Wi-Fi.

| What fails | Result |
|---|---|
| Internet only | The lights work: buttons, Home Assistant and lamps talk inside the flat |
| Home Assistant (the hub) | The same as no Wi-Fi |
| The UniFi router | The same as no Wi-Fi: one device is the router and the Wi-Fi |
| Power cut, then back | Smart bulbs (KAJPLATS) come on at full brightness, [one review says](https://homekitnews.com/2026/02/02/ikea-kajplats-filament-globe-bulb-w-matter-over-thread-review/). A Shelly can be set to its last state |

## Options
### A: Fix the wiring in 3 places, and a script (Claude recommends)
1. **Script, all rooms, 0 €.** Each module with a button and a lamp asks every 30 s: "is Home Assistant there?" Two misses, about 1 minute: the button switches its own lamp. Home Assistant is back: normal again. Others [already do this](https://gist.github.com/athena15/d729664ebda43e10ff4e168292aaf4c7).
2. **kid-switch-1 and guest-switch-2:** a Shelly Dimmer Gen3 instead of the i4, and plain SOLHETTA E27 bulbs instead of the smart KAJPLATS. The same as the Living room ceiling lamps. The blue wire must come from the ceiling lamp's circuit (F2), **not from the socket below** as the plan says now.
3. **living-switch-2:** the Terrace dimmer goes here instead of the i4. The electrician checks that the Terrace lamp wire is in this box.

Cost: 2 more dimmers (60 €), cheaper bulbs (−12 €): about 48 €. Three i4 (already ordered) are left over. Lost: the ceiling lamps of these rooms no longer change from warm to cool white.

If the blue wire already comes from the socket: the Dimmer Gen3 also works [without a neutral](https://shelly-api-docs.shelly.cloud/gen2/Devices/Gen3/ShellyDimmerG3), with a small extra part at the lamp (bypass).

### B: Only the script, and IKEA battery remotes in the Kid room and Guest room
No wiring change. A remote talks to the smart bulbs through the DIRIGERA. It works [without internet](https://www.ikea.com/gb/en/customer-service/knowledge/articles/04d945ae-455c-4c6a-9d66-d50450e67f39.html); IKEA does not say what happens when the router is off. Batteries to change. The Terrace stays dark.

### C: Leave it
Kid room, Guest room, Terrace, Living room and both bathrooms have no light until the Wi-Fi is back.

## Test before the modules go into the walls
- [ ] One Dimmer Gen3 with a button and the script on the test cord ([HRN016](../HRN016-buy-and-try-one-sample-of-each.md)): switch the router off. Does the button work within about a minute? Switch it on: does it go back to normal?

## Sources
Shelly's documentation: what a button does on its own ([dimmer](https://shelly-api-docs.shelly.cloud/gen2/ComponentsAndServices/Light), [relay](https://shelly-api-docs.shelly.cloud/gen2/ComponentsAndServices/Switch), [shutter](https://shelly-api-docs.shelly.cloud/gen2/ComponentsAndServices/Cover)), and the [i4](https://shelly-api-docs.shelly.cloud/gen2/Devices/Gen4/ShellyI4G4): four inputs, no output.

## Thread
- 2026-12-26 Claude: resolved. A: dimmers in kid-switch-1, guest-switch-2 and living-switch-2, plus the no-Wi-Fi script (Zel). Now in 05-works/smart-home.md
- 2026-12-26 Claude: filed after Zel's talk with Zel's brother. The plan is not changed yet: after the pick, boxes.md, lights.md, wiring.md and the room pages follow.
