# Popis izvoda – rasvjeta i pametna kuća, v42 (2026-12-03)

**Oznake:** svaka točka ima oznaku prostorija-što-broj, npr. `kid-wall-light-2` = dječja soba (kid), zidna svjetiljka (wall light), druga. Prostorije: living = dnevni boravak, hall = hodnik, corridor = hodnik prema sobama, masbed = glavna spavaća soba, masbath = glavna kupaonica, guesbath = kupaonica za goste, tech = tehnička prostorija, kid = dječja soba, guest = gostinjska soba. Strana zida je uvijek napisana riječima (sjeverni, južni, istočni, zapadni zid).

Mjere u cm; visina = sredina izvoda od gotovog poda; udaljenost = vodoravno po zidu od najbližeg kuta sobe ili ruba otvora. Tolerancija ±5 cm dok se ne provjeri na licu mjesta.

**Napajanje:** nove zidne svjetiljke napajaju se iz **najbliže postojeće utičnice** (njen strujni krug), ne iz razdjelnika: **bez novih kabela od razdjelnika i bez štemanja betonskog stropa.** Krugovi prema el. projektu (Mapa III, str. 56 i 62, razdjelnik +RS2): F1 rasvjeta dnevni boravak i kuhinja, F2 rasvjeta hodnik i sobe, F3 rasvjeta kupaonica, F14 utičnice radne ploče, F15 utičnice dnevnog boravka, F16 i F17 utičnice soba, F18 perilica rublja. **Svaki krug provjeriti ispitivačem prije spajanja.**

**Prije bušenja provjeriti trasu detektorom kabela.** Trase u nacrtu su prijedlog.

Shema s trasama i pogledima zidova: u istom PDF-u (`Hrneticka-elektricar.pdf`), iza popisa. Plavo = gips-karton (kabel kroz šupljinu zida), crveno = beton/zid (štemanje od utičnice), ljubičasto = materijal zida treba provjeriti.

## Master bedroom (glavna spavaća soba)

| status | oznaka | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|
| **BUŠITI** | **masbed-wall-light-1** | zapadni zid | 37 od ruba vrata | 205 | izvod za zidnu svjetiljku (gore/dolje, 2× GU10) | gips-karton | F17 – dvostruka utičnica iza ormara, zapadni zid (masbed-socket-4) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu | sjeverno od vrata glavne kupaonice; kabel u šupljini GK zida, iznad vrata glavne kupaonice, od utičnice iza ormara |
| **BUŠITI** | **masbed-wall-light-2** | istočni zid | 48 od SI kuta | 158 | izvod za zidnu svjetiljku (uz krevet, Philips Wyatt: okomita šipka 24 cm, 2 × GU10, jedna glava gore, jedna dolje) | gips-karton | F17 – utičnica uz krevet (sjever), istočni zid (masbed-socket-1) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku; tipkalo masbed-button-1 | sjeverna strana kreveta, ravno iznad utičnice |
| **BUŠITI** | **masbed-wall-light-3** | istočni zid | 79 od JI kuta | 158 | izvod za zidnu svjetiljku (uz krevet, Philips Wyatt: okomita šipka 24 cm, 2 × GU10, jedna glava gore, jedna dolje) | gips-karton | F17 – utičnica uz krevet (jug), istočni zid (masbed-socket-2) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku; tipkalo masbed-button-2 | južna strana kreveta, ravno iznad utičnice |
| **BUŠITI** | **masbed-led-strip-1** | zapadni zid | 85 od JZ kuta | 255 | napajanje LED trake i mjesto za driver (traka 160 cm na vrhu ormara, iza ruba) | provjeriti | F17 – dvostruka utičnica iza ormara, zapadni zid (masbed-socket-4) | pametni LED driver (Wi-Fi/Matter) | iznad ormara (vrh ormara 236); izvod skriven iza ruba |
| POSTOJEĆE (bez bušenja) | **masbed-button-1** | istočni zid | 46 od SI kuta | 62 | PAR tipki gore/dolje uz krevet (VIMAR 09066, 1 modul; žice do modula svjetiljke masbed-wall-light-2) | gips-karton | – | oba ulaza modula svoje svjetiljke (Shelly Dimmer Gen4): dolje 1× svoja svjetiljka, 2× cijela soba | u postojećoj kutiji masbed-socket-1 (3 modula): umjesto postojeće tipke, Schuko ostaje |
| POSTOJEĆE (bez bušenja) | **masbed-button-2** | istočni zid | 81 od JI kuta | 60 | PAR tipki gore/dolje uz krevet (VIMAR 09066, 1 modul; žice do modula svjetiljke masbed-wall-light-3) | gips-karton | – | oba ulaza modula svoje svjetiljke (Shelly Dimmer Gen4): dolje 1× svoja svjetiljka, 2× cijela soba | u postojećoj kutiji masbed-socket-2 (oko 2 modula): Schuko zamijeniti uskom utičnicom VIMAR 09203 (P17/11, 1 modul) |
| POSTOJEĆE (bez bušenja) | **masbed-switch-2** | južni zid | 18 od ruba vrata | 110 | tipke gore/dolje (Shelly Wall Switch 2) + modul Shelly i4 Gen4 (glavna spavaća soba) | provjeriti | F2 rasvjeta | stropno svjetlo glavne spavaće sobe (otvorena točka 6) | postojeća kutija uz vrata |
| POSTOJEĆE (bez bušenja) | **masbed-switch-3** | zapadni zid | 13 od ruba vrata | 110 | tipke gore/dolje glavne kupaonice + tipka ventilatora (Shelly Wall Switch 4, četvrta tipka slobodna); moduli Shelly 2PM Gen4 (strop + ogledala) i Shelly 1PM Mini Gen4 (ventilator, ovdje ili uz ventilator) | gips-karton | F3 rasvjeta kupaonica | grupa glavne kupaonice; ventilator; modul uključuje obične svjetiljke | postojeći prekidač južno od vrata glavne kupaonice; 2 tipke: svjetlo i ventilator (Zel 2026-12-02); provjeriti dolazi li izvod ogledala kao zaseban vod |
| POSTOJEĆE (bez bušenja) | **masbed-switch-1** | istočni zid | 14 od SI kuta | 109 | tipke rolete + 2. par tipki za balkon (2 × Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru + Shelly i4 Gen4; svjetiljka balkona: Shelly 1PM Mini Gen4 ovdje ako joj dovod prolazi kroz kutiju | provjeriti | F2 rasvjeta | roleta (gore/dolje/stop); grupa balkon (balcony-wall-light-1) | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |

## Living room (dnevni boravak i kuhinja)

| status | oznaka | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|
| **NE BUŠITI – čeka potvrdu** | **living-picture-light-1** | sjeverni zid | 45 od ruba prozora | 241 | izvod 24 V za svjetiljku za sliku Paulmann Xana 35 (nosač oko 25 cm), iznad slike bicikla | beton | 24 V – napajanje i Shelly iza TV police (living-led-strip-1) | Shelly Plus RGBW PM iza TV police (izlaz 3) | kabel 24 V od mjesta za napajanje iza TV police (living-led-strip-1); trasa na licu mjesta (smije kroz kutiju rolete, kabel pričvrstiti dalje od rolete); visina ovisi o stvarnoj veličini slike |
| **BUŠITI** | **living-led-strip-1** | sjeverni zid | 60 od SI kuta | 192 | mjesto za napajanje 24 V 60 W i Shelly Plus RGBW PM iza ruba TV police: LED traka, LED točke living-shelf-light-1 i -2 ispod police, kabel 24 V do living-picture-light-1 | beton | F15 – utičnica iza TV elementa, sjeverni zid (living-socket-4) | Shelly Plus RGBW PM (izlaz 1 traka, 2 LED točke, 3 living-picture-light-1) | točna visina prema polici (vrh police 189); izvod skriven iza ruba police |
| **NE BUŠITI – čeka potvrdu** | **living-picture-light-2** | istočni zid | 95 od ruba prozora | 217 | izvod 24 V za 2 svjetiljke za sliku Paulmann Xana jedna do druge (70 cm, nosači oko 25 cm) | beton | 24 V – kutija uz living-socket-6 | Shelly Plus RGBW PM u kutiji 24 V | slika još nije odabrana; od izvoda tanki kanal na zidu do oba nosača (±18 cm) |
| **NE BUŠITI – čeka potvrdu** | **living-picture-light-2 (kutija 24 V)** | istočni zid | 45 od ruba prozora | 35 | podžbukna kutija s bijelim poklopcem oko 16×10×7 cm: napajanje 24 V 20 W (Mean Well LPV-20-24) + Shelly Plus RGBW PM | beton | F15 – utičnica ispod prekidača, istočni zid (living-socket-6) | Shelly Plus RGBW PM (Wi-Fi) | desno (južno) od utičnice, ista visina; iz kutije kabel 24 V (2 × 1,5 mm²) do living-picture-light-2 |
| **NE BUŠITI – čeka potvrdu** | **living-picture-light-3** | južni zid | 125 od ruba vrata | 213 | izvod 24 V za 2 svjetiljke za sliku Paulmann Xana jedna do druge (70 cm); kratki kanal na zidu od izvoda do oba nosača | gips-karton | 24 V – kutija uz living-socket-1 | Shelly Plus RGBW PM u kutiji 24 V | izvod u gips-kartonu, 17 cm zapadno od spoja s betonom (istočni nosač je na betonu, zato kanal); visina ovisi o stvarnoj veličini slike |
| **NE BUŠITI – čeka potvrdu** | **living-picture-light-3 (kutija 24 V)** | južni zid | 128 od JZ kuta | 42 | podžbukna kutija s bijelim poklopcem oko 16×10×7 cm: napajanje 24 V 20 W (Mean Well LPV-20-24) + Shelly Plus RGBW PM | gips-karton | F15 – utičnica uz vrata hodnika, južni zid (living-socket-1) | Shelly Plus RGBW PM (Wi-Fi) | istočno od utičnice (prema slici), ista visina; kabel 24 V kroz šupljinu GK zida do living-picture-light-3 |
| **BUŠITI** | **living-led-strip-2** | zapadni zid | 73 od SZ kuta | 160 | napajanje LED letvi ispod gornjih kuhinjskih elemenata i mjesto za driver | gips-karton | F14 – utičnica iznad radne ploče, zapadni zid kuhinje (living-socket-7) | pametni LED driver | unutar gornjeg elementa (dno elementa 150), ravno iznad utičnice |
| **BUŠITI** | **living-switch-1** | južni zid | 111 od JZ kuta | 111 | tipke gore/dolje (Shelly Wall Switch 2): dnevni boravak + hodnik; modul Shelly i4 Gen4; kutiju povećati | gips-karton | F1 rasvjeta | grupa dnevni boravak/hodnik (izlazi premošteni, stalni napon; otvorena točka 6) | postojeća kutija uz vrata hodnika (VIMAR Neve Up, 4 modula) je premala za modul: zamijeniti većom kutijom za gips-karton; plava žica vidljiva (IMG_2540), nulvodič provjeriti ispitivačem |
| **NE BUŠITI – čeka potvrdu** | **living-display-1** | južni zid | 135 od JZ kuta | 145 | NOVA kutija u zidu za zaslon Shelly Wall Display X2i (178 mm širok, 87 mm visok, dubina s napajanjem 36 mm) | gips-karton | F15 – utičnica uz vrata hodnika, južni zid (living-socket-1) | Shelly Wall Display X2i (Wi-Fi), faza i nula | istočno od stupca portafon / termostat / prekidač / utičnica; kutija za prekidač, vrstu provjeriti u uputama uređaja prije bušenja; 230 V iz utičnice living-socket-1 ispod, kroz šupljinu GK zida (mimo kutije 24 V) |
| **BUŠITI** | **living-socket-1** | južni zid | 111 od JZ kuta | 42 | zamjena: jednostruka utičnica → dvostruka (2 univerzalne utičnice, VIMAR Neve Up, kutija 4 modula) | gips-karton | F15 utičnice dnevnog boravka | bez prekidača (noćno svjetlo IKEA MÖRKRÄDD sa senzorom svjetla) | postojeća utičnica ispod portafona (IMG_2537); proširiti kutiju u gips-kartonu; ista utičnica napaja i kutiju 24 V za living-picture-light-3 |
| POSTOJEĆE (bez bušenja) | **living-switch-3** | sjeverni zid | 28 od ruba prozora | 110 | tipke rolete (Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru (bez novih motora) | provjeriti | F1 rasvjeta | roleta (gore/dolje/stop) | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |
| POSTOJEĆE (bez bušenja) | **living-switch-4** | istočni zid | 30 od ruba prozora | 109 | tipke rolete (Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru (bez novih motora) | provjeriti | F1 rasvjeta | roleta (gore/dolje/stop) | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |
| POSTOJEĆE (bez bušenja) | **living-switch-2** | južni zid | 29 od ruba vrata | 111 | 2 para tipki roleta, istočna i zapadna zasebno (Shelly Wall Switch 4) + par tipki terase (Shelly Wall Switch 2); 2 × Shelly 2PM Gen4 (jedan po motoru) + Shelly i4 Gen4 | provjeriti | F1 rasvjeta | 2 rolete terasnih vrata, svaka zasebno (gore/dolje/stop); grupa terasa | postojeći prekidač: 2 rolete, 2 prekidača (Zel 2026-12-02); dvije tipke 70×70 i tri modula: ako ne stanu u kutiju, javiti |

## Hall (hodnik – niša za garderobu)

| status | oznaka | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|
| POSTOJEĆE (bez bušenja) | **hall-switch-2** | zapadni zid | 12 od ruba vrata | 110 | DVA prekidača: "sve ugasi" (Shelly Wall Switch 1) + tipke gore/dolje grupe dnevni boravak/hodnik (Shelly Wall Switch 2); modul Shelly i4 Gen4 | provjeriti | F2 rasvjeta | tipka šalje "sve ugasi" u Home Assistant; krug premostiti (otvorena točka 7) | postojeća kutija uz ulazna vrata, strana kvake (izmjenični prekidač hodnika; ispod nje je utičnica hall-socket-2); mora primiti dva prekidača |
| **BUŠITI** | **hall-led-strip-1** | sjeverni zid | 77 od SI kuta | 200 | napajanje LED trake (140 cm) i driver u gornjem ormariću | provjeriti | F17 – dvostruka utičnica iza ormara, zapadni zid (masbed-socket-4) | pametni LED driver | unutar gornjeg ormarića (190 – strop); utičnica u glavnoj spavaćoj sobi iza ormara – trasu provjeriti na licu mjesta |

## Hall (hodnik – ulaz)

| status | oznaka | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|
| POSTOJEĆE (bez bušenja) | **hall-switch-3** | južni zid | 45 od ruba vrata | 100 | tipke gore/dolje kupaonice za goste + tipka ventilatora (Shelly Wall Switch 4, četvrta tipka slobodna); moduli Shelly 2PM Gen4 (strop + ogledalo) i Shelly 1PM Mini Gen4 (ventilator, ovdje ili uz ventilator) | provjeriti | F3 rasvjeta kupaonica (provjeriti) | grupa kupaonice za goste; ventilator; modul uključuje obične svjetiljke | postojeći prekidač izvan kupaonice za goste, ispod razdjelnika; 2 tipke: svjetlo i ventilator (Zel 2026-12-02); provjeriti dolazi li izvod ogledala kao zaseban vod |
| POSTOJEĆE (bez bušenja) | **hall-switch-1** | sjeverni zid | 10 od ruba vrata | 110 | tipke gore/dolje grupe dnevni boravak/hodnik (Shelly Wall Switch 2) + Shelly Dimmer Gen4 za spotove (drugo mjesto izmjeničnog prekidača) | provjeriti | F2 rasvjeta | stropni spotovi hodnika i hodnika prema sobama | postojeća kutija istočno od vrata glavne spavaće sobe |
| **NE BUŠITI – čeka potvrdu** | **hall-picture-light-1** | sjeverni zid | 77 od ruba vrata | 207 | izvod 24 V za svjetiljku za sliku Paulmann Xana 35 (nosač oko 25 cm) | gips-karton | 24 V – kutija uz hall-socket-1 | Shelly Plus RGBW PM u kutiji 24 V | slika još nije odabrana; kabel 24 V kroz šupljinu GK zida; iza zida je instalacijsko okno |
| **NE BUŠITI – čeka potvrdu** | **hall-picture-light-1 (kutija 24 V)** | sjeverni zid | 86 od ruba vrata | 30 | podžbukna kutija s bijelim poklopcem oko 16×10×7 cm: napajanje 24 V 20 W (Mean Well LPV-20-24) + Shelly Plus RGBW PM | gips-karton | F17 – nova dvostruka utičnica hodnika (iz masbed-socket-3) (hall-socket-1) | Shelly Plus RGBW PM (Wi-Fi) | zapadno od nove utičnice hall-socket-1 (prema slici), ista visina |
| **BUŠITI** | **hall-socket-1** | sjeverni zid | 104 od ruba vrata | 30 | nova dvostruka utičnica (2 univerzalne utičnice, VIMAR Neve Up) za noćno svjetlo | gips-karton | F17 – utičnica uz vrata, južni zid glavne spavaće sobe (masbed-socket-3) | bez prekidača (noćno svjetlo IKEA MÖRKRÄDD sa senzorom svjetla) | jedina druga utičnica hodnika je uz ulazna vrata (hall-socket-2); sjeverni zid na T-spoju, nasuprot hodnika prema sobama, ispod slike; kabel kroz šupljinu GK zida (IMG_2538) od utičnice u glavnoj spavaćoj sobi; iza zida je instalacijsko okno; napaja i kutiju 24 V za hall-picture-light-1 |

## Corridor (niša s policama)

| status | oznaka | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|
| **BUŠITI** | **corridor-led-strip-1** | zapadni zid | 27 od SZ kuta | 265 | napajanje LED profila (5 × 58 cm) i mjesto za driver 24 V | provjeriti | F16 – utičnica uz vrata gostinjske sobe (zapadno od vrata) (guest-socket-2) | pametni LED driver | na vrhu niše, iznad gornje police; od utičnice u gostinjskoj sobi uz vrata, kroz zid na kraju hodnika (61 cm) |

## Technical room (tehnička prostorija)

| status | oznaka | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|
| **BUŠITI** | **tech-wall-light-1** | južni zid | 120 od JZ kuta | 175 | izvod za zidnu svjetiljku (gore/dolje, 2× GU10) | gips-karton | F16 – utičnica, sjeverni zid dječje sobe (kid-socket-2) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu; vlastite tipke tech-switch-1 | utičnica dječje sobe je s druge strane GK zida |
| POSTOJEĆE (bez bušenja) | **tech-switch-1** | zapadni zid | 15 od ruba vrata | 110 | tipke gore/dolje tehničke prostorije (Shelly Wall Switch 2) + Shelly Dimmer Gen4 za spotove | provjeriti | F1 rasvjeta | stropna svjetla tehničke prostorije | umjesto postojećeg prekidača |
| **NE BUŠITI – čeka potvrdu** | **tech-hub-1** | sjeverni zid | 132 od SI kuta | 165 | utičnica + mrežna utičnica RJ45 za Home Assistant Green (kabel CAT6 od HD ormara u hodniku) | gips-karton | F18 – utičnica perilice/sušilice, sjeverni zid tehničke prostorije (zapadna) (tech-socket-1) | – | prijedlog: iznad police nad strojevima; Zel potvrđuje točno mjesto i krug (F18 je krug perilice) |
| **NE BUŠITI – čeka potvrdu** | **tech-cable-end-1** | sjeverni zid | 32 od SI kuta | 210 | napajanje svjetla u ormaru (uključuje se otvaranjem vrata) | gips-karton | F18 – utičnica perilice/sušilice, sjeverni zid tehničke prostorije (tech-socket-2) | senzor vrata u svjetiljci | točno mjesto prema stolaru; krug F18 je krug perilice (malo opterećenje, dopušteno) |
| POSTOJEĆE (bez bušenja) | **tech-switch-2** | južni zid | 16 od JI kuta | 105 | tipke rolete (Shelly Wall Switch 2) + Shelly 2PM Gen4 (bez novih motora) | gips-karton | F2 rasvjeta | roleta (gore/dolje/stop) | postojeći prekidač uz vrata terase (IMG_2031, Zel 2026-12-02); položaj s fotografije ±15 cm |

## Kid room (dječja soba)

| status | oznaka | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|
| **BUŠITI** | **kid-wall-light-1** | zapadni zid | 98 od JZ kuta | 129 | izvod za zidnu svjetiljku (za čitanje, zasjenjena) | provjeriti | F16 – utičnica uz vrata, zapadni zid dječje sobe (kid-socket-1) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu | iznad uzglavlja; kabel vodoravno u zoni 15–45 cm iznad poda od utičnice uz vrata |
| **BUŠITI** | **kid-wall-light-2** | istočni zid | 24 od ruba vrata | 175 | izvod za zidnu svjetiljku (gore/dolje, 2× GU10) | beton | F16 – dvostruka utičnica ispod stola, istočni zid dječje sobe (kid-socket-3) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu | lijevo (sjeverno) od stola, iznad prekidača rolete |
| **BUŠITI** | **kid-wall-light-3** | istočni zid | 114 od ruba vrata | 175 | izvod za zidnu svjetiljku (gore/dolje, 2× GU10) | beton | F16 – dvostruka utičnica ispod stola, istočni zid dječje sobe (kid-socket-3) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu | desno (južno) od stola; ravno iznad dvostruke utičnice |
| **BUŠITI** | **kid-led-strip-1** | sjeverni zid | 75 od SI kuta | 255 | napajanje LED trake i mjesto za driver (traka 150 cm na vrhu ormara, iza ruba) | gips-karton | F16 – utičnica, sjeverni zid dječje sobe (kid-socket-2) | pametni LED driver | iznad ormara (vrh ormara 236) |
| POSTOJEĆE (bez bušenja) | **kid-switch-1** | zapadni zid | 18 od ruba vrata | 110 | tipke gore/dolje (Shelly Wall Switch 2) + modul Shelly i4 Gen4 (dječja soba) | provjeriti | F2 rasvjeta | stropna svjetla dječje sobe (otvorena točka 6) | postojeća kutija uz vrata |
| POSTOJEĆE (bez bušenja) | **kid-switch-2** | istočni zid | 15 od ruba vrata | 100 | tipke rolete + tipke terase (Shelly Wall Switch 4) + Shelly 2PM Gen4 (motor) + Shelly i4 Gen4 (tipke terase) | provjeriti | F2 rasvjeta (roleta); svjetlo terase F1 (el. projekt) – provjeriti | roleta (gore/dolje/stop); grupa terasa | postojeće dvije uske tipke: roleta gore/dolje i svjetlo terase (Zel 2026-12-02); u kutiji mogu biti dva kruga: ne spajati nule, fazu i nulu modula uzeti iz istog kruga |
| POSTOJEĆE (bez bušenja) | **kid-switch-3** | južni zid | 24 od ruba vrata | 110 | tipke rolete (Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru (bez novih motora) | provjeriti | F2 rasvjeta | roleta (gore/dolje/stop) | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |

## Guest room (gostinjska soba)

| status | oznaka | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|
| **BUŠITI** | **guest-wall-light-1** | zapadni zid | 155 od SZ kuta | 175 | izvod za zidnu svjetiljku (za čitanje, zasjenjena) | beton | F16 – utičnica, zapadni zid gostinjske sobe (sjeverni kraj) (guest-socket-3) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu | iznad kauča, točno nasuprot svjetiljke guest-wall-light-2 |
| **BUŠITI** | **guest-wall-light-2** | istočni zid | 95 od SI kuta | 175 | izvod za zidnu svjetiljku (gore/dolje, 2× GU10) | provjeriti | F16 – dvostruka utičnica ispod stola, istočni zid gostinjske sobe (guest-socket-1) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu | na sredini između otvorenog krila vrata i stola |
| POSTOJEĆE (bez bušenja) | **guest-switch-2** | sjeverni zid | 3 od ruba vrata | 110 | tipke gore/dolje (Shelly Wall Switch 2) + modul Shelly i4 Gen4 (gostinjska soba) | provjeriti | F2 rasvjeta | stropno svjetlo gostinjske sobe (otvorena točka 6) | postojeća kutija uz vrata |
| POSTOJEĆE (bez bušenja) | **guest-switch-1** | južni zid | 27 od ruba prozora | 105 | tipke rolete (Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru (bez novih motora) | provjeriti | F2 rasvjeta | roleta (gore/dolje/stop) | postojeći prekidač zapadno od prozora (IMG_2460, Zel 2026-12-02) |

## Master bathroom (glavna kupaonica)

| status | oznaka | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|
| POSTOJEĆE (bez bušenja) | **masbath-mirror-light-1** | sjeverni zid | 54 od SZ kuta | 200 | postojeći izvod za ogledalo sa svjetlom – bez radova | gips-karton | F3 rasvjeta kupaonica | preko masbed-switch-3 | zapadno ogledalo 70×70 ga pokriva; driver iza ogledala |
| **NE BUŠITI – čeka potvrdu** | **masbath-mirror-light-2** | sjeverni zid | 51 od SI kuta | 200 | izvod za istočno ogledalo 70×70 (svjetlosni rub) | gips-karton | F3 rasvjeta kupaonica | preko masbed-switch-3 | kabel od masbath-mirror-light-1 – kroz pločice ili drukčije (otvorena točka 14) |

## Guest bathroom (kupaonica za goste)

| status | oznaka | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|
| POSTOJEĆE (bez bušenja) | **guesbath-mirror-light-1** | istočni zid | 107 od SI kuta | 200 | postojeći izvod za ogledalo sa svjetlosnim rubom (bijeli okrugli poklopac iznad umivaonika, IMG_2477) – provjeriti da je izvod za ogledalo | provjeriti | F3 rasvjeta kupaonica | preko hall-switch-3 | ogledalo 70×70 ga pokriva; driver iza ogledala |

## Pravila za sve točke

- **Stalni napon:** prekidač i dimer ne smiju prekidati pametna svjetla (stropna svjetla soba, viseća lampa, LED). Ako postojeći prekidač prekida njihov krug, premostiti ga (npr. hall-switch-2).
- **Nulvodič u svakoj kutiji prekidača** (plavi 1,5 mm²). Faza i nula modula uvijek iz istog kruga, inače može izbaciti FID: modul koji samo čita tipke – iz utičnice ispod; modul koji uključuje svjetlo, ventilator ili roletu – iz kruga tog trošila. Ako ispod nema utičnice: krug ostalih modula u kutiji, u kupaonicama F3.
- **Kutije prekidača:** modul ide iza tipke; u dnevnom boravku su duboke 50–80 mm. Otvoriti po jednu u svakoj sobi; ako je plića ili tipke ne stanu, javiti. Kutiju living-switch-1 povećati.
- **Tipke uz krevet** (glavna spavaća soba): dvije žice do modula svoje svjetiljke; modul ide uz svjetiljku, ne u kutiju tipke.
- **Zidne svjetiljke:** modul u kutiji uz svjetiljku ili iza utičnice koja je napaja.
- **Rolete:** jedan modul po motoru, iza postojećeg prekidača; motori su na F1 (dnevni boravak) i F2 (sobe). Kupaonice: prekidači su samo izvana; bijeli poklopci unutra su utičnice za fen (ostaju).
- **Kabel 24 V** (svjetiljke za slike): 2 × 1,5 mm² s izolacijom za 230 V; smije kroz kutiju rolete, dalje od rolete. Dvije svjetiljke nad istom slikom dijele jedan kabel. Izlaz iza nosača provjeriti na uzorku.
- **Bez radova:** podna lampa i svjetlo u ormaru glavne spavaće sobe (postojeće utičnice).

## Ne bušiti još (11)

- living-picture-light-1, living-picture-light-3: potvrditi stvarnu veličinu slika (bicikl, Canadair).
- living-picture-light-2, hall-picture-light-1: slike još nisu odabrane.
- Kutije 24 V čekaju zajedno sa svojom svjetiljkom.
- living-display-1: potvrditi vrstu i dubinu kutije za Shelly Wall Display X2i.
- tech-cable-end-1: mjesto prema stolaru.
- tech-hub-1: Home Assistant Green ide u tehničku prostoriju; točno mjesto i krug još potvrditi.
- masbath-mirror-light-2: kako dovesti kabel (otvorena točka 14).

## Materijal zidova

Iz arhitektonskog nacrta 1:50: šrafirani zidovi su AB (pročelja, zid prema susjednom stanu u gostinjskoj sobi); zidovi s oznakom GK10/GK12 su gips-karton (glavna spavaća soba – kuhinja, glavna spavaća soba – hodnik (IMG_2538), tehnička prostorija – hodnik, tehnička prostorija – dječja soba, zapadni dio južnog zida dnevnog boravka). Ostale pregrade (10 cm, bez oznake) označene su **provjeriti**.
