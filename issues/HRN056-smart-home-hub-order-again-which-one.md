---
type: decision
status: needs-human
priority: mid
picked: B
created: 2026-12-29
---
# HRN056 Smart-home hub: order again, which one

Domadoo could not deliver the Home Assistant Green and the ZBT-2 stick; the order is refunded in full (2026-12-29). Prices and stock below: the shops' pages, 2026-12-29, with VAT. **Zel's choice: B, the used Dell. Backup: D, the new Lenovo.** Why: English voice commands without the cloud. **Waits for:** Zel's brother; then Zel orders. The [shopping list](../06-shopping/shopping-list.gen.md) has the Dell.

## Options
### A: Home Assistant Green from nettop.gr (Greece)
[195 €, "In Stock"](https://nettop.gr/index.php/en/smart-home/home-assistant/home-assistant-green.html). The [ZBT-2 stick](https://nettop.gr/index.php/en/smart-home-en/home-assistant-connect-zbt-2.html) is there too: 47 €, "In Stock". [Delivery to Croatia](https://nettop.gr/index.php/en/shipping-cost): 18 € up to 1 kg, 1–6 days. Both: about 260 €. Home Assistant's [own page](https://www.home-assistant.io/green/) lists this shop as a seller. Plug in and use; about 2 W.

### B: Used mini PC, Dell OptiPlex 3080 Micro, from Infoshop (Croatia)
[250 €, in stock](https://www.infoshop.hr/shop/rabljena-racunala/mini-pc/dell-optiplex-3080-mini-pc-intel-core-i3-10100t-8gb-ddr4-128gb-ssd-nvme/), up to 2 working days, free delivery, 24 months warranty. i3-10100T, 8 GB, 128 GB SSD: much faster than the Green. But we [install Home Assistant](https://www.home-assistant.io/installation/generic-x86-64/) ourselves (once, with a screen and keyboard), it has a fan, and it takes about 10–15 W (estimate from similar Dells).

### C: Used mini PC, HP EliteDesk 800 G3 Mini, from Infoshop
[200 €, in stock](https://www.infoshop.hr/shop/rabljena-racunala/hp-elitedesk/hp-elitedesk-800-g3-mini-pc-intel-core-i5-6500-8gb-ddr4-128gb-sata-ssd/) (sale until 2026-12-31, then 225 €). As B, but older: i5-6500T, 8 GB, 128 GB SSD. Fast enough.

### D: New mini PC, Lenovo V100q Tiny
[From 400 €](https://www.nabava.net/pc-gotova-racunala/lenovo-stolno-racunalo-13ge001bcr-cijena-intel-n100-8gb-ram-512gb-ssd-967099171). Intel N100, 8 GB, 512 GB SSD. About 5–9 W ([other N100 PCs](https://minilabhq.com/posts/n100-mini-pc-power-consumption/)): saves under 10 € of power a year against B, costs 150 € more.

With B, C or D the Zigbee stick is bought separately, like now.

## Setting up a mini PC (B, C, D)
- **After a power cut:** in the start-up menu (BIOS) set "AC Recovery" to "Power On"; on the Dell it is [off by default](https://www.dell.com/support/manuals/en-us/optiplex-3080-micro/optiplex3080_micro_specs/power-management?guid=guid-ead7b30e-2bf2-4cfd-8a1a-0afe8edf3884&lang=en-us). Test: pull the plug.
- **Sleep:** none; Home Assistant's own system replaces Windows and stays awake.
- **Network:** the Dell has a [1 Gbit port](https://cdn.shopify.com/s/files/1/0079/1317/7151/files/optiplex-3080-spec-sheet.pdf). Bluetooth and Wi-Fi are extras on it, not needed: the Shelly modules can [pass Bluetooth on](https://www.home-assistant.io/integrations/bluetooth/).
- **Voice:** English is fast in the [speech app](https://github.com/home-assistant/addons/blob/master/whisper/DOCS.md) (0.35 s a command on a Raspberry Pi 5). Croatian is not: it needs a much stronger computer.

## Thread
- 2026-12-29 Zel: B, backup D. I will ask my brother what he thinks.
- 2026-12-29 Zel: leans to a mini PC: low power, no sleep problems, strong enough for English voice. Claude: D and the set-up list added, recommendation now B.
- 2026-12-29 Claude: filed. Domadoo refund checked; shops searched ([what was not chosen](../06-shopping/journal.md#looked-at-and-not-chosen)).
