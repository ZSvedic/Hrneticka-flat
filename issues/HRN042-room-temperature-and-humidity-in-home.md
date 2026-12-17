---
type: decision
status: needs-human
priority: mid
created: 2026-12-12
---
# HRN042 Room temperature and humidity in Home Assistant

Zel's brother wants each room's temperature (and humidity) in Home Assistant, to see it over time. No batteries (Zel). Today each of the 6 rooms has a cheap wall thermostat that opens and closes its floor-heating loop: brand Idealterm, model still unknown ([HRN041](HRN041-photos-the-thermostats-their-back-the.md)). The manifold has a valve head on each of its 11 loops and a wiring centre. The presence sensor does not help: it reports only its own inside temperature.

## Options
### A: Smart thermostat in place of each old one
[LinkedGo ST1820](https://www.shelly.com/products/linkedgo-smart-floor-heating-thermostat), sold by Shelly: 68.90 € at Shelly (out of stock 2026-12-12), [81.99 € at shellyparts.de](https://shellyparts.de/en/products/linkedgo-smartes-thermostat-fur-fussbodenheizung). About 410–490 € for 6. Made for water floor heating: its output opens the valve heads directly (up to 2 A). Temperature and humidity, Wi-Fi, Shelly app and Home Assistant ([spec sheet](https://ergo-tel.gr/image/catalog/PDF/x-LinkedGo%20Starlight%20Floor%20Thermostat%20ST1820-110425-084703.pdf)). It needs 230 V (phase and neutral) and one output wire in the box: the photos of HRN041 tell. Not known yet: its size against the old one's plate. Claude recommends A.

### B: Keep the old thermostats, add a USB-C sensor
[Shelly H&T Gen3](https://www.shelly.com/products/shelly-h-t-gen3-matte-black), about 38 €, runs from USB-C with no batteries ([Shelly guide](https://kb.shelly.cloud/knowledge-base/shelly-h-t-gen3)). About 230 € for 6, plus a VIMAR [09292.CC](https://vimar.com/en/int/catalog/product/index/code/09292.CC) (two USB-C in one module, 15 W) in place of the blank cover of the presence box; seen only in white. A cable shows from the box to the sensor, and the sensor must sit beside or below the box, not in its warm air. Clashes with [HRN040](HRN040-presence-sensor-above-its-box-or.md) B (the presence sensor stuck on that blank cover). Heating stays as today.

### C: Wait
Keep the old thermostats. Decide when the photos of HRN041 show what is behind them.

## Looked at and not chosen
- **Shelly BLU H&T (Display):** batteries.
- **Sonoff SNZB-02 / -02WD, Tuya Zigbee sensors:** batteries.
- **Shelly Wall Display X2** in every room: temperature and humidity, but [about 204 €](https://www.shelly.com/products/shelly-wall-display-x2-silver-blu-h-t) each.
- **Apollo TEMP-1** (USB-C, ESPHome, [about 30 €](https://www.domadoo.fr/sv/smart-termometer/8303-apollo-automation-temp-1-temperaturgivare.html)): a bare board, needs a case.
- **A sensor on a Shelly module in a switch box** ([Plus Add-on](https://kb.shelly.cloud/knowledge-base/shelly-plus-add-on)): the warm module makes it read high, and it fits only some of our modules.

## Thread
- 2026-12-12 Claude: filed (Zel's brother's wish; Zel: no batteries).
