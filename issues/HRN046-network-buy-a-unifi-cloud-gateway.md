---
type: decision
status: needs-human
priority: low
created: 2026-12-17
---
# HRN046 Network: buy a UniFi Cloud Gateway Ultra for the Hall cabinet, or not?

Not urgent: the internet comes much later. The fiber and the patch panel (6 room cables) are in the Hall cabinet, but Wi-Fi is needed in the middle of the flat. The [UniFi Express 7](https://techspecs.ui.com/unifi/cloud-gateways/ux7?s=eu) has only 1 port in and 1 out. Who is the router, and where? Related: [HRN033](HRN033-wi-fi-router-does-it-serve-about-55.md) (about 55 Shelly devices on Wi-Fi).

**Today** (Zel, 2026-12-17, [03-design](../03-design/README.md#technical-room)): Wi-Fi for now; the Express 7 routes on the Technical room shelf, and the 6 room cables stay unplugged. This issue is for later, if Wi-Fi is weak or a room needs its cable.

Only one device ever routes. The operator's optical box ("ONT") alone is enough; ask Iskon/HT for the login details (username, password or VLAN), or for bridge mode if they only give a combined router.

## Options

### A: Cloud Gateway Ultra in the Hall cabinet
[UCG-Ultra](https://techspecs.ui.com/unifi/cloud-gateways/ucg-ultra?s=eu): 1 WAN in, 4 LAN out, USB-C power. About 119 € with VAT (Ubiquiti EU store, 2026-12-17). It routes and feeds the room cables; the Express 7 sits in the middle room as Wi-Fi only (access point mode). 4 ports for 6 cables: plug in only the used rooms, or add a small switch.

### B: Express 7 is the router, no new gateway
Only if the middle room has **two** cables to the patch panel: one brings internet in, the other sends it back to a small 5-port switch (15–20 €) in the cabinet for the other rooms. Ask the electrician.

### C: The operator's router routes, Express 7 is Wi-Fi only
No new device. Not recommended: it must hand out addresses for 55+ devices, and its remote firmware updates reset the settings (Zel's experience with Iskon).

## Thread
- 2026-12-17 Claude: filed from the Wi-Fi talk (Zel, voice). Recommendation: A, unless the middle room has two cables (then B).
