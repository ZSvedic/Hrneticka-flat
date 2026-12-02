# Popis izvoda – rasvjeta i pametna kuća, v36 (2026-12-02)

**v36 (2026-12-02)** zamjenjuje sve ranije popise (zadnji: v35). Promjene: hall-switch-2 je uz ulazna vrata (strana kvake), a ne ispod razdjelnika; prekidač ispod razdjelnika je svjetlo kupaonice (hall-switch-3); tipke uz krevet u spavaćoj sobi idu u postojeće kutije utičnica; ukinute kid-button-1 i guest-button-1.

**Oznake:** svaka točka ima oznaku prostorija-što-broj, npr. `kid-wall-light-2` = dječja soba (kid), zidna svjetiljka (wall light), druga. Prostorije: living = dnevni boravak, hall = hodnik, corridor = hodnik prema sobama, bedroom = spavaća soba, bedroom-bath = kupaonica uz spavaću sobu, bath = kupaonica, laundry = praonica, kid = dječja soba, guest = gostinjska soba. Broj se nikad ne mijenja; ukinuta točka ostaje u tablici kao ukinuta. Strana zida je uvijek napisana riječima (sjeverni, južni, istočni, zapadni zid).

Stan Hrnetička. Novi izvodi za zidnu i skrivenu rasvjetu, kutije za module pametne kuće (tipke scena, glavni prekidač, rolete), tipkala uz krevete i mjesto za Home Assistant Green. Strane svijeta prema tlocrtu (gore = sjever). Mjere u cm; visina = sredina izvoda od gotovog poda; udaljenost = vodoravno po zidu od najbližeg kuta sobe ili ruba otvora. Tolerancija ±5 cm dok se ne provjeri na licu mjesta.

**Napajanje (v24):** nove zidne svjetiljke napajaju se iz **najbliže postojeće utičnice** (njen strujni krug), ne iz razdjelnika: **bez novih kabela od razdjelnika i bez štemanja betonskog stropa.** Krugovi prema el. projektu (Mapa III, str. 56 i 62, razdjelnik +RS2): F1 rasvjeta dnevni boravak i kuhinja, F2 rasvjeta hodnik i sobe, F3 rasvjeta kupaonica, F14 utičnice radne ploče, F15 utičnice dnevnog boravka, F16 i F17 utičnice soba, F18 perilica rublja. **Svaki krug provjeriti ispitivačem prije spajanja.**

**Prije bušenja provjeriti trasu detektorom kabela.** Trase u nacrtu su prijedlog.

Shema s trasama i pogledima zidova: u istom PDF-u (`Hrneticka-elektricar.pdf`), iza popisa. Plavo = gips-karton (kabel kroz šupljinu zida), crveno = beton/zid (štemanje od utičnice), ljubičasto = materijal zida treba provjeriti.

## Bedroom (spavaća soba)

| status | oznaka | stara br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|---|
| **BUŠITI** | **bedroom-wall-light-1** | 1 | zapadni zid | 37 od ruba vrata | 205 | izvod za zidnu svjetiljku (gore/dolje, 2× GU10) | gips-karton | F17 – dvostruka utičnica iza ormara, zapadni zid (bedroom-socket-4) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu | sjeverno od vrata kupaonice uz spavaću sobu; kabel u šupljini GK zida, iznad vrata kupaonice, od utičnice iza ormara |
| **BUŠITI** | **bedroom-wall-light-2** | 2 | istočni zid | 48 od SI kuta | 158 | izvod za zidnu svjetiljku (uz krevet, Philips Wyatt: šipka 24 cm, 2 × GU10, jedna glava gore, jedna dolje) | gips-karton | F17 – utičnica uz krevet (sjever), istočni zid (bedroom-socket-1) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu; tipkalo bedroom-button-1 | sjeverna strana kreveta, ravno iznad utičnice |
| **BUŠITI** | **bedroom-wall-light-3** | 3 | istočni zid | 79 od JI kuta | 158 | izvod za zidnu svjetiljku (uz krevet, Philips Wyatt: šipka 24 cm, 2 × GU10, jedna glava gore, jedna dolje) | gips-karton | F17 – utičnica uz krevet (jug), istočni zid (bedroom-socket-2) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu; tipkalo bedroom-button-2 | južna strana kreveta, ravno iznad utičnice |
| **BUŠITI** | **bedroom-led-strip-1** | 20 | zapadni zid | 85 od JZ kuta | 255 | napajanje LED trake i mjesto za driver (traka 160 cm na vrhu ormara, iza ruba) | provjeriti | F17 – dvostruka utičnica iza ormara, zapadni zid (bedroom-socket-4) | pametni LED driver (Wi-Fi/Matter) | iznad ormara (vrh ormara 236); izvod skriven iza ruba |
| POSTOJEĆE (bez bušenja) | **bedroom-button-1** | TB1 | istočni zid | 46 od SI kuta | 62 | PAR tipki gore/dolje uz krevet (Shelly Wall Switch 2; žice do modula svjetiljke bedroom-wall-light-2) | gips-karton | – | oba ulaza modula svoje svjetiljke (Shelly Dimmer Gen4): dolje 1× svoja svjetiljka, 2× cijela soba | u postojećoj kutiji bedroom-socket-1 (tipka + utičnica, IMG_2467) |
| POSTOJEĆE (bez bušenja) | **bedroom-button-2** | TB2 | istočni zid | 81 od JI kuta | 60 | PAR tipki gore/dolje uz krevet (Shelly Wall Switch 2; žice do modula svjetiljke bedroom-wall-light-3) | gips-karton | – | oba ulaza modula svoje svjetiljke (Shelly Dimmer Gen4): dolje 1× svoja svjetiljka, 2× cijela soba | u postojećoj kutiji bedroom-socket-2; na slici IMG_2467 u njoj je samo utičnica: provjeriti širinu kutije |
| POSTOJEĆE (bez bušenja) | **bedroom-switch-2** | DB | južni zid | 18 od ruba vrata | 110 | tipke gore/dolje (Shelly Wall Switch 2) + modul Shelly i4 Gen4 (spavaća soba) | provjeriti | F2 rasvjeta | stropno svjetlo spavaće sobe (otvorena točka 6) | postojeća kutija uz vrata |
| POSTOJEĆE (bez bušenja) | **bedroom-switch-3** | KU1 | zapadni zid | 13 od ruba vrata | 110 | tipke gore/dolje kupaonice uz spavaću sobu (Shelly Wall Switch 2) + Shelly 2PM Gen4 (strop + ogledala) | gips-karton | F3 rasvjeta kupaonica | modul uključuje obične svjetiljke | postojeći prekidač južno od vrata kupaonice uz spavaću sobu |
| POSTOJEĆE (bez bušenja) | **bedroom-switch-1** | R4 | istočni zid | 14 od SI kuta | 109 | tipke rolete + 2. par tipki za balkon (2 × Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru + Shelly i4 Gen4; svjetiljka balkona: Shelly 1PM Mini Gen4 ovdje ako joj dovod prolazi kroz kutiju | provjeriti | F2 rasvjeta | roleta (gore/dolje/stop); grupa balkon (balcony-wall-light-1) | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |

## Living room (dnevni boravak i kuhinja)

| status | oznaka | stara br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|---|
| **NE BUŠITI – čeka potvrdu** | **living-picture-light-1** | 5 | sjeverni zid | 45 od ruba prozora | 241 | izvod 24 V za svjetiljku za sliku Paulmann Xana 35 (nosač oko 25 cm), iznad slike bicikla | beton | 24 V – napajanje i Shelly iza TV police (living-led-strip-1) | Shelly Plus RGBW PM iza TV police (izlaz 3) | kabel 24 V od mjesta za napajanje iza TV police (living-led-strip-1); trasa na licu mjesta (smije kroz kutiju rolete, kabel pričvrstiti dalje od rolete); visina ovisi o stvarnoj veličini slike |
| **BUŠITI** | **living-led-strip-1** | 7a | sjeverni zid | 60 od SI kuta | 192 | mjesto za napajanje 24 V 60 W i Shelly Plus RGBW PM iza ruba TV police: LED traka, LED točke living-shelf-light-1 i -2 ispod police, kabel 24 V do living-picture-light-1 | beton | F15 – utičnica iza TV elementa, sjeverni zid (living-socket-4) | Shelly Plus RGBW PM (izlaz 1 traka, 2 LED točke, 3 living-picture-light-1) | točna visina prema polici (vrh police 189); izvod skriven iza ruba police |
| **NE BUŠITI – čeka potvrdu** | **living-picture-light-2** | 8 | istočni zid | 95 od ruba prozora | 217 | izvod 24 V za 2 svjetiljke za sliku Paulmann Xana jedna do druge (70 cm, nosači oko 25 cm) | beton | 24 V – kutija uz living-socket-6 | Shelly Plus RGBW PM u kutiji 24 V | slika još nije odabrana; od izvoda tanki kanal na zidu do oba nosača (±18 cm) |
| **NE BUŠITI – čeka potvrdu** | **living-picture-light-2 (kutija 24 V)** | – | istočni zid | 45 od ruba prozora | 35 | podžbukna kutija s bijelim poklopcem oko 16×10×7 cm: napajanje 24 V 20 W (Mean Well LPV-20-24) + Shelly Plus RGBW PM | beton | F15 – utičnica ispod prekidača, istočni zid (living-socket-6) | Shelly Plus RGBW PM (Wi-Fi) | desno (južno) od utičnice, ista visina; iz kutije kabel 24 V (2 × 1,5 mm²) do living-picture-light-2 |
| **NE BUŠITI – čeka potvrdu** | **living-picture-light-3** | 9 | južni zid | 125 od ruba vrata | 213 | izvod 24 V za 2 svjetiljke za sliku Paulmann Xana jedna do druge (70 cm); kratki kanal na zidu od izvoda do oba nosača | gips-karton | 24 V – kutija uz living-socket-1 | Shelly Plus RGBW PM u kutiji 24 V | izvod u gips-kartonu, 17 cm zapadno od spoja s betonom (istočni nosač je na betonu, zato kanal); visina ovisi o stvarnoj veličini slike |
| **NE BUŠITI – čeka potvrdu** | **living-picture-light-3 (kutija 24 V)** | – | južni zid | 128 od JZ kuta | 42 | podžbukna kutija s bijelim poklopcem oko 16×10×7 cm: napajanje 24 V 20 W (Mean Well LPV-20-24) + Shelly Plus RGBW PM | gips-karton | F15 – utičnica uz vrata hodnika, južni zid (living-socket-1) | Shelly Plus RGBW PM (Wi-Fi) | istočno od utičnice (prema slici), ista visina; kabel 24 V kroz šupljinu GK zida do living-picture-light-3 |
| **BUŠITI** | **living-led-strip-2** | K | zapadni zid | 73 od SZ kuta | 160 | napajanje LED letvi ispod gornjih kuhinjskih elemenata i mjesto za driver | gips-karton | F14 – utičnica iznad radne ploče, zapadni zid kuhinje (living-socket-7) | pametni LED driver | unutar gornjeg elementa (dno elementa 150), ravno iznad utičnice |
| **BUŠITI** | **living-switch-1** | DA | južni zid | 111 od JZ kuta | 111 | 2 para tipki gore/dolje (Shelly Wall Switch 2): dnevni boravak + hodnik, terasa; modul Shelly i4 Gen4; kutiju povećati | gips-karton | F1 rasvjeta | grupa dnevni boravak/hodnik i grupa terasa (izlazi premošteni, stalni napon; otvorena točka 6) | postojeća kutija uz vrata hodnika (VIMAR Neve Up, 4 modula) je premala za modul: zamijeniti većom kutijom za gips-karton; plava žica vidljiva (IMG_2540), nulvodič provjeriti ispitivačem |
| **NE BUŠITI – čeka potvrdu** | **living-display-1** | – | južni zid | 135 od JZ kuta | 145 | NOVA kutija u zidu za zaslon Shelly Wall Display X2i (178 mm širok, 87 mm visok, dubina s napajanjem 36 mm) | gips-karton | F15 – utičnica uz vrata hodnika, južni zid (living-socket-1) | Shelly Wall Display X2i (Wi-Fi), faza i nula | istočno od stupca portafon / termostat / prekidač / utičnica; kutija za prekidač, vrstu provjeriti u uputama uređaja prije bušenja; 230 V iz utičnice living-socket-1 ispod, kroz šupljinu GK zida (mimo kutije 24 V) |
| **BUŠITI** | **living-socket-1** | – | južni zid | 111 od JZ kuta | 42 | zamjena: jednostruka utičnica → dvostruka (2 univerzalne utičnice, VIMAR Neve Up, kutija 4 modula) | gips-karton | F15 utičnice dnevnog boravka | bez prekidača (noćno svjetlo IKEA MÖRKRÄDD sa senzorom svjetla) | postojeća utičnica ispod portafona (IMG_2537); proširiti kutiju u gips-kartonu; ista utičnica napaja i kutiju 24 V za living-picture-light-3 |
| POSTOJEĆE (bez bušenja) | **living-switch-3** | R1 | sjeverni zid | 28 od ruba prozora | 110 | tipke rolete (Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru (bez novih motora) | provjeriti | F1 rasvjeta | roleta (gore/dolje/stop) | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |
| POSTOJEĆE (bez bušenja) | **living-switch-4** | R2 | istočni zid | 30 od ruba prozora | 109 | tipke rolete (Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru (bez novih motora) | provjeriti | F1 rasvjeta | roleta (gore/dolje/stop) | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |
| POSTOJEĆE (bez bušenja) | **living-switch-2** | R3 | južni zid | 29 od ruba vrata | 111 | tipke rolete + 2. par tipki za terasu (2 × Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru + Shelly i4 Gen4 | provjeriti | F1 rasvjeta | roleta (gore/dolje/stop); grupa terasa | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |

## Hall (hodnik – niša za garderobu)

| status | oznaka | stara br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|---|
| POSTOJEĆE (bez bušenja) | **hall-switch-2** | MS | zapadni zid | 12 od ruba vrata | 110 | DVA prekidača: "sve ugasi" (Shelly Wall Switch 1) + tipke gore/dolje grupe dnevni boravak/hodnik (Shelly Wall Switch 2); modul Shelly i4 Gen4 | provjeriti | F2 rasvjeta | tipka šalje "sve ugasi" u Home Assistant; krug premostiti (otvorena točka 7) | postojeća kutija uz ulazna vrata, strana kvake (izmjenični prekidač hodnika; ispod nje je utičnica hall-socket-2); mora primiti dva prekidača |
| **BUŠITI** | **hall-led-strip-1** | 19 | sjeverni zid | 77 od SI kuta | 200 | napajanje LED trake (140 cm) i driver u gornjem ormariću | provjeriti | F17 – dvostruka utičnica iza ormara, zapadni zid (bedroom-socket-4) | pametni LED driver | unutar gornjeg ormarića (190 – strop); utičnica u spavaćoj sobi iza ormara – trasu provjeriti na licu mjesta |

## Hall (hodnik – ulaz)

| status | oznaka | stara br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|---|
| POSTOJEĆE (bez bušenja) | **hall-switch-3** | – | južni zid | 45 od ruba vrata | 100 | tipke gore/dolje kupaonice (Shelly Wall Switch 2) + tipka ventilatora (Shelly Wall Switch 1); modul Shelly i4 Gen4 ili Shelly 2PM Gen4 (prema tome gdje su žice svjetiljki; drugi je u bath-switch-1) | provjeriti | F3 rasvjeta kupaonica (provjeriti) | grupa kupaonica; ventilator | postojeći prekidač svjetla kupaonice (2 tipke, druga je vjerojatno ventilator – provjeriti), izvan kupaonice, ispod razdjelnika |
| POSTOJEĆE (bez bušenja) | **hall-switch-1** | HB | sjeverni zid | 10 od ruba vrata | 110 | tipke gore/dolje grupe dnevni boravak/hodnik (Shelly Wall Switch 2) + Shelly Dimmer Gen4 za spotove (drugo mjesto izmjeničnog prekidača) | provjeriti | F2 rasvjeta | stropni spotovi hodnika i hodnika prema sobama | postojeća kutija istočno od vrata spavaće sobe |
| **NE BUŠITI – čeka potvrdu** | **hall-picture-light-1** | 18 | sjeverni zid | 77 od ruba vrata | 207 | izvod 24 V za svjetiljku za sliku Paulmann Xana 35 (nosač oko 25 cm) | gips-karton | 24 V – kutija uz hall-socket-1 | Shelly Plus RGBW PM u kutiji 24 V | slika još nije odabrana; kabel 24 V kroz šupljinu GK zida; iza zida je instalacijsko okno |
| **NE BUŠITI – čeka potvrdu** | **hall-picture-light-1 (kutija 24 V)** | – | sjeverni zid | 86 od ruba vrata | 30 | podžbukna kutija s bijelim poklopcem oko 16×10×7 cm: napajanje 24 V 20 W (Mean Well LPV-20-24) + Shelly Plus RGBW PM | gips-karton | F17 – nova dvostruka utičnica hodnika (iz bedroom-socket-3) (hall-socket-1) | Shelly Plus RGBW PM (Wi-Fi) | zapadno od nove utičnice hall-socket-1 (prema slici), ista visina |
| **BUŠITI** | **hall-socket-1** | – | sjeverni zid | 104 od ruba vrata | 30 | nova dvostruka utičnica (2 univerzalne utičnice, VIMAR Neve Up) za noćno svjetlo | gips-karton | F17 – utičnica uz vrata, južni zid spavaće sobe (bedroom-socket-3) | bez prekidača (noćno svjetlo IKEA MÖRKRÄDD sa senzorom svjetla) | jedina druga utičnica hodnika je uz ulazna vrata (hall-socket-2); sjeverni zid na T-spoju, nasuprot hodnika prema sobama, ispod slike; kabel kroz šupljinu GK zida (IMG_2538) od utičnice u spavaćoj sobi; iza zida je instalacijsko okno; napaja i kutiju 24 V za hall-picture-light-1 |

## Corridor (niša s policama)

| status | oznaka | stara br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|---|
| **BUŠITI** | **corridor-led-strip-1** | 11 | zapadni zid | 27 od SZ kuta | 265 | napajanje LED profila (5 × 58 cm) i mjesto za driver 24 V | provjeriti | F16 – utičnica uz vrata gostinjske sobe (zapadno od vrata) (guest-socket-2) | pametni LED driver | na vrhu niše, iznad gornje police; od utičnice u gostinjskoj sobi uz vrata, kroz zid na kraju hodnika (61 cm) |

## Laundry (praonica)

| status | oznaka | stara br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|---|
| **BUŠITI** | **laundry-wall-light-1** | 10 | južni zid | 120 od JZ kuta | 175 | izvod za zidnu svjetiljku (gore/dolje, 2× GU10) | gips-karton | F16 – utičnica, sjeverni zid dječje sobe (kid-socket-2) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu; vlastite tipke laundry-switch-1 | utičnica dječje sobe je s druge strane GK zida |
| POSTOJEĆE (bez bušenja) | **laundry-switch-1** | S10 | zapadni zid | 15 od ruba vrata | 110 | tipke gore/dolje praonice (Shelly Wall Switch 2) + Shelly Dimmer Gen4 za spotove | provjeriti | F1 rasvjeta | stropna svjetla praonice | umjesto postojećeg prekidača |
| **NE BUŠITI – čeka potvrdu** | **laundry-hub-1** | HUB | sjeverni zid | 132 od SI kuta | 165 | utičnica + mrežna utičnica RJ45 za Home Assistant Green (kabel CAT6 od HD ormara u hodniku) | gips-karton | F18 – utičnica perilice/sušilice, sjeverni zid praonice (zapadna) (laundry-socket-1) | – | prijedlog: iznad police nad strojevima; Zel potvrđuje točno mjesto i krug (F18 je krug perilice) |
| **NE BUŠITI – čeka potvrdu** | **laundry-cable-end-1** | T | sjeverni zid | 32 od SI kuta | 210 | napajanje svjetla u ormaru (uključuje se otvaranjem vrata) | gips-karton | F18 – utičnica perilice/sušilice, sjeverni zid praonice (laundry-socket-2) | senzor vrata u svjetiljci | točno mjesto prema stolaru; krug F18 je krug perilice (malo opterećenje, dopušteno) |

## Kid room (dječja soba)

| status | oznaka | stara br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|---|
| **BUŠITI** | **kid-wall-light-1** | 15 | zapadni zid | 98 od JZ kuta | 129 | izvod za zidnu svjetiljku (za čitanje, zasjenjena) | provjeriti | F16 – utičnica uz vrata, zapadni zid dječje sobe (kid-socket-1) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu | iznad uzglavlja; kabel vodoravno u zoni 15–45 cm iznad poda od utičnice uz vrata |
| **BUŠITI** | **kid-wall-light-2** | 16 | istočni zid | 24 od ruba vrata | 175 | izvod za zidnu svjetiljku (gore/dolje, 2× GU10) | beton | F16 – dvostruka utičnica ispod stola, istočni zid dječje sobe (kid-socket-3) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu | lijevo (sjeverno) od stola, iznad prekidača rolete |
| **BUŠITI** | **kid-wall-light-3** | 17 | istočni zid | 114 od ruba vrata | 175 | izvod za zidnu svjetiljku (gore/dolje, 2× GU10) | beton | F16 – dvostruka utičnica ispod stola, istočni zid dječje sobe (kid-socket-3) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu | desno (južno) od stola; ravno iznad dvostruke utičnice |
| **BUŠITI** | **kid-led-strip-1** | 21 | sjeverni zid | 75 od SI kuta | 255 | napajanje LED trake i mjesto za driver (traka 150 cm na vrhu ormara, iza ruba) | gips-karton | F16 – utičnica, sjeverni zid dječje sobe (kid-socket-2) | pametni LED driver | iznad ormara (vrh ormara 236) |
| POSTOJEĆE (bez bušenja) | **kid-switch-1** | DC | zapadni zid | 18 od ruba vrata | 110 | tipke gore/dolje (Shelly Wall Switch 2) + modul Shelly i4 Gen4 (dječja soba) | provjeriti | F2 rasvjeta | stropna svjetla dječje sobe (otvorena točka 6) | postojeća kutija uz vrata |
| POSTOJEĆE (bez bušenja) | **kid-switch-2** | R5 | istočni zid | 15 od ruba vrata | 100 | tipke rolete (Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru (bez novih motora) | provjeriti | F2 rasvjeta | roleta (gore/dolje/stop) | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |
| POSTOJEĆE (bez bušenja) | **kid-switch-3** | R6 | južni zid | 24 od ruba vrata | 110 | tipke rolete (Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru (bez novih motora) | provjeriti | F2 rasvjeta | roleta (gore/dolje/stop) | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |

## Guest room (gostinjska soba)

| status | oznaka | stara br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|---|
| **BUŠITI** | **guest-wall-light-1** | 12 | zapadni zid | 155 od SZ kuta | 175 | izvod za zidnu svjetiljku (za čitanje, zasjenjena) | beton | F16 – utičnica, zapadni zid gostinjske sobe (sjeverni kraj) (guest-socket-3) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu | iznad kauča, točno nasuprot svjetiljke guest-wall-light-2 |
| **BUŠITI** | **guest-wall-light-2** | 13 | istočni zid | 95 od SI kuta | 175 | izvod za zidnu svjetiljku (gore/dolje, 2× GU10) | provjeriti | F16 – dvostruka utičnica ispod stola, istočni zid gostinjske sobe (guest-socket-1) | modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu | na sredini između otvorenog krila vrata i stola; stara točka 14 je ukinuta |
| POSTOJEĆE (bez bušenja) | **guest-switch-2** | DD | sjeverni zid | 3 od ruba vrata | 110 | tipke gore/dolje (Shelly Wall Switch 2) + modul Shelly i4 Gen4 (gostinjska soba) | provjeriti | F2 rasvjeta | stropno svjetlo gostinjske sobe (otvorena točka 6) | postojeća kutija uz vrata |
| POSTOJEĆE (bez bušenja) | **guest-switch-1** | R7 | južni zid | 25 od ruba prozora | 105 | tipke rolete (Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru (bez novih motora) | provjeriti | F2 rasvjeta | roleta (gore/dolje/stop) | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |

## Bedroom bathroom (kupaonica uz spavaću sobu)

| status | oznaka | stara br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|---|
| POSTOJEĆE (bez bušenja) | **bedroom-bath-mirror-light-1** | M1 | sjeverni zid | 54 od SZ kuta | 200 | postojeći izvod za ogledalo sa svjetlom – bez radova | gips-karton | F3 rasvjeta kupaonica | preko bedroom-switch-3 | zapadno ogledalo 70×70 ga pokriva; driver iza ogledala |
| **NE BUŠITI – čeka potvrdu** | **bedroom-bath-mirror-light-2** | M1b | sjeverni zid | 51 od SI kuta | 200 | izvod za istočno ogledalo 70×70 (svjetlosni rub) | gips-karton | F3 rasvjeta kupaonica | preko bedroom-switch-3 | kabel od bedroom-bath-mirror-light-1 – kroz pločice ili drukčije (otvorena točka 14) |
| POSTOJEĆE (bez bušenja) | **bedroom-bath-switch-1** | – | istočni zid | 36 od ruba vrata | 130 | tipke gore/dolje (Shelly Wall Switch 2) + tipka ventilatora (Shelly Wall Switch 1); moduli Shelly i4 Gen4 i Shelly 1PM Mini Gen4 za ventilator (ovdje ili uz ventilator) | provjeriti | F3 rasvjeta kupaonica | grupa kupaonica uz spavaću sobu; ventilator | postojeći prekidač iznutra uz vrata; drugi prekidač u kutiji je ventilator (Zel) |

## Bathroom (kupaonica)

| status | oznaka | stara br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |
|---|---|---|---|---|---|---|---|---|---|---|
| POSTOJEĆE (bez bušenja) | **bath-switch-1** | KU2 | istočni zid | 71 od SI kuta | 130 | tipke gore/dolje kupaonice (Shelly Wall Switch 2) + Shelly 2PM Gen4 (strop + ogledalo bath-mirror-light-1); ostaje uz umivaonik | provjeriti | F3 rasvjeta kupaonica | modul uključuje obične svjetiljke | postojeći prekidač sjeverno od umivaonika |
| **BUŠITI** | **bath-mirror-light-1** | M2 | istočni zid | 107 od SI kuta | 200 | izvod za ogledalo sa svjetlosnim rubom (driver iza ogledala) | provjeriti | F3 rasvjeta kupaonica | preko bath-switch-1 | ogledalo 70×70 ga pokriva; provjeriti postoji li već izvod (el. projekt) |

## Pametna kuća: moduli, tipke i glavni prekidač

- **Sva svjetla su pametna** (Matter ili Wi-Fi). Upravlja ih **Home Assistant Green** u praonici (laundry-hub-1; točno mjesto čeka potvrdu). Prednost imaju Matter i Wi-Fi, Zigbee je samo rezerva.
- **Pametna svjetla trebaju stalni napon:** prekidač ne smije prekidati njihov krug i ispred njih ne smije biti dimer. Modul iza tipke tada samo javlja pritiske (odvojeni način rada), a izlaz modula ostaje stalno uključen ili premošten. Modul koji uključuje obično svjetlo (npr. kupaonice: bedroom-switch-3, bath-switch-1) radi kao relej.
- **Tipke scena po grupi soba (Zel, 2026-12-01):** uz vrata svake grupe jedan par tipki: gore = sljedeća jača scena, dolje = sljedeća slabija, pa ugasi; držanje = prigušivanje. Grupe: dnevni boravak + hodnik (4 koraka), spavaća soba, kupaonica uz spavaću sobu, kupaonica, praonica, dječja soba, gostinjska soba (po 2 koraka), terasa, balkon. Postojeće kutije prekidača (status POSTOJEĆE) dobivaju tipke i module. Opis za konzultante pametne kuće: smart-home-brief.md (engleski).
- **Redoslijed rješenja za tipke:** 1. Shelly modul iza postojeće tipke ako je kutija dovoljno duboka; 2. ako je kutija 40 mm: Shelly Mini (29×34×16 mm) ili drugi modul te dubine; 3. ako ni to ne stane: bežični daljinski na **jednu AA bateriju** (ne CR2032). **Dubina izmjerena u dnevnom boravku: oko 50–80 mm**, dakle rješenje 1; kutiju living-switch-1 povećati. Pri otvaranju provjeriti jednu kutiju po sobi.
- **Tipke su Shelly Wall Switch 2 (par gore/dolje) i Shelly Wall Switch 1 (jedna tipka)** (Zel, 2026-12-01), s modulom Shelly iza. Postojeće kutije su talijanske pravokutne (VIMAR Neve Up, IMG_2541): provjeriti stanu li Shelly tipke (adapter ili okvir). Dvostruke utičnice ostaju VIMAR Neve Up.
- **Nulvodič u SVIM kutijama prekidača** (odluka 2026-12-01): svi zidni prekidači postaju tipke sa Shelly modulom, zato **svaka kutija prekidača mora imati nulvodič** (plavi 1,5 mm²). Faza i nula modula moraju biti iz istog strujnog kruga (inače može izbaciti FID sklopka). (a) Kutije gdje modul samo čita tipke (Shelly i4): fazu i nulu uzeti iz utičnice ispod: living-switch-1 (living-socket-1, ravno ispod), bedroom-switch-2 (bedroom-socket-3, ravno ispod), kid-switch-1 (kid-socket-1, ravno ispod), guest-switch-2 (guest-socket-2, ravno ispod), hall-switch-2 (hall-socket-2, ravno ispod). (b) Kutije gdje modul uključuje svjetla ili rolete: nulu uzeti iz istog kruga (razvodna kutija, izvod svjetiljke ili izvod rolete), ne iz utičnice: bedroom-switch-3, bath-switch-1 i hall-switch-3 (rasvjeta kupaonica), hall-switch-1 i laundry-switch-1 (Shelly Dimmer Gen4 za spotove), rolete living-switch-2, -3, -4, bedroom-switch-1, kid-switch-2, -3, guest-switch-1. bedroom-bath-switch-1 (tipke scena + ventilator) i ventilator kupaonice: nula iz kruga F3. living-switch-2 i bedroom-switch-1 imaju i Shelly i4 za terasu / balkon: faza i nula iz istog kruga kao modul rolete. living-display-1: faza i nula iz living-socket-1.
- **Glavni prekidač hall-switch-2** (hodnik, izlaz; Zel, 2026-12-01): dva prekidača na tom mjestu: "sve ugasi" (gasi sva svjetla, ogledala, klimu, TV i ostale uređaje u Home Assistantu) i par gore/dolje za dnevni boravak/hodnik. Ako postojeći prekidač prekida krug rasvjete, pametna stropna svjetla gube napajanje; zato ga premostiti (otvorena točka 7, provjeriti na licu mjesta).
- **Tipkala uz krevete:** u spavaćoj sobi par tipki gore/dolje (bedroom-button-1, -2; u postojećim kutijama utičnica, dvije žice do oba ulaza modula svoje svjetiljke); u dječjoj i gostinjskoj sobi nema tipki uz krevet (ukinute, Zel 2026-12-02). Žarulje su obične, a svaka svjetiljka ima svoj modul (odlučeno).
- **Rolete** (postojeći prekidači roleta, u stupcu upravljanje piše "roleta"; plus praonica prema el. projektu): električne rolete postaju pametne: Shelly 2PM Gen4 iza tipke, jedan po motoru, bez novih motora (odluka 2026-12-01). Prema el. projektu motori su na krugovima rasvjete F1 (dnevni boravak) i F2 (sobe).
- **Uklopne utičnice za living-floor-lamp-1, living-floor-lamp-2 i living-table-lamp-1 više nisu potrebne:** podne lampe PILSKOTT su pametne i trebaju stalni napon (postojeće utičnice bez radova). bedroom-socket-5 je ukinuta (v31): podne lampe u spavaćoj sobi više nema.
- **Ventilatori kupaonica** (Zel, 2026-12-01): pametni, Shelly 1PM Mini Gen4 po ventilatoru; gase se nekoliko minuta nakon izlaska iz kupaonice (senzor prisutnosti). U kupaonici uz spavaću sobu tipka u bedroom-bath-switch-1; u kupaonici vjerojatno druga tipka u hall-switch-3 (provjeriti).
- **Ormari:** svjetlo u ormaru spavaće sobe napaja se iz postojeće dvostruke utičnice iza ormara (bez novog izvoda); u praonici izvod laundry-cable-end-1 prema stolaru.
- **Noćna svjetla:** IKEA MÖRKRÄDD (utične, sa senzorom svjetla) u dvostrukim utičnicama living-socket-1 i hall-socket-1; bez prekidača.
- **Viseća lampa nad stolom** (living-pendant-1, postojeći stropni izvod) je IKEA PILSKOTT, pametna: stropni izvod treba stalni napon.

## Rasvjetna tijela

- **CRI (Ra) ≥ 90** za sve (svjetiljke za slike Paulmann Xana: > 90).
- **Svjetiljke za slike: Paulmann Xana, 24 V** (living-picture-light-1, -2, -3, hall-picture-light-1). Lanac: utičnica 230 V → napajanje 24 V → Shelly Plus RGBW PM (prigušuje 24 V) → tanki kabel 24 V u zidu → svjetiljka. Napajanje i Shelly su u podžbukoj kutiji s bijelim poklopcem uz utičnicu ("kutija 24 V", oko 16×10×7 cm); za living-picture-light-1 iza TV police, zajedno s LED trakom (living-led-strip-1). Kabel 24 V: 2 × 1,5 mm² s izolacijom za 230 V (smije ići kroz kutiju rolete, dalje od rolete). Dvije svjetiljke nad istom slikom dijele jedan kabel. Kako kabel izlazi iza nosača svjetiljke, provjeriti na uzorku.
- **Ambijent 2700 K**; stropna svjetla mogu biti 3000 K.
- Žarulje GU10 u zidnim svjetiljkama: IKEA LEDARE 345 lm, 2700 K, 36° (i iznad stolova u dječjoj i gostinjskoj sobi), obične prigušive žarulje; svaka zidna svjetiljka ima svoj modul za prigušivanje Shelly Dimmer Gen4 (u kutiji uz svjetiljku ili iza utičnice koja je napaja).
- LED trake i profili: pametni driveri (Wi-Fi/Matter), napajanje iz utičnice; living-led-strip-1 na Shelly Plus RGBW PM iza TV police.

## Ne bušiti još (11)

- living-picture-light-1, living-picture-light-3: potvrditi stvarnu veličinu slika (bicikl, Canadair).
- living-picture-light-2, hall-picture-light-1: slike još nisu odabrane.
- Kutije 24 V čekaju zajedno sa svojom svjetiljkom.
- living-display-1: potvrditi vrstu i dubinu kutije za Shelly Wall Display X2i.
- laundry-cable-end-1: mjesto prema stolaru.
- laundry-hub-1: Home Assistant Green ide u praonicu; točno mjesto i krug još potvrditi.
- bedroom-bath-mirror-light-2: kako dovesti kabel (otvorena točka 14).

## Materijal zidova

Iz arhitektonskog nacrta 1:50: šrafirani zidovi su AB (pročelja, zid prema susjednom stanu u gostinjskoj sobi); zidovi s oznakom GK10/GK12 su gips-karton (spavaća soba – kuhinja, spavaća soba – hodnik (IMG_2538), praonica – hodnik, praonica – dječja soba, zapadni dio južnog zida dnevnog boravka). Ostale pregrade (10 cm, bez oznake) označene su **provjeriti**.

## Stare oznake → nove

Za stare popise (v22–v25). Ista mjesta, nove oznake.

| stara br. | nova oznaka |
|---|---|
| 1 | bedroom-wall-light-1 |
| 2 | bedroom-wall-light-2 |
| 3 | bedroom-wall-light-3 |
| 5 | living-picture-light-1 |
| 8 | living-picture-light-2 |
| 9 | living-picture-light-3 |
| K | living-led-strip-2 |
| T | laundry-cable-end-1 |
| 10 | laundry-wall-light-1 |
| 11 | corridor-led-strip-1 |
| 12 | guest-wall-light-1 |
| 13 | guest-wall-light-2 |
| 15 | kid-wall-light-1 |
| 16 | kid-wall-light-2 |
| 17 | kid-wall-light-3 |
| 18 | hall-picture-light-1 |
| 19 | hall-led-strip-1 |
| 20 | bedroom-led-strip-1 |
| 21 | kid-led-strip-1 |
| 7a | living-led-strip-1 |
| DA | living-switch-1 |
| DB | bedroom-switch-2 |
| DC | kid-switch-1 |
| DD | guest-switch-2 |
| HB | hall-switch-1 |
| M1 | bedroom-bath-mirror-light-1 |
| M2 | bath-mirror-light-1 |
| MS | hall-switch-2 |
| R1 | living-switch-3 |
| R2 | living-switch-4 |
| R3 | living-switch-2 |
| R4 | bedroom-switch-1 |
| R5 | kid-switch-2 |
| R6 | kid-switch-3 |
| R7 | guest-switch-1 |
| HUB | laundry-hub-1 |
| KU1 | bedroom-switch-3 |
| KU2 | bath-switch-1 |
| M1b | bedroom-bath-mirror-light-2 |
| S10 | laundry-switch-1 |
| TB1 | bedroom-button-1 |
| TB2 | bedroom-button-2 |
| 6, 7 (LED točke ispod police) | living-shelf-light-1, living-shelf-light-2 |
| D (viseća lampa) | living-pendant-1 |
| L1, L2, L3 (lampe) | living-floor-lamp-1, living-floor-lamp-2, living-table-lamp-1 |
| 14 | ukinuta (v25) |
| L4 | bedroom-socket-5: ukinuta (v31, podna lampa u spavaćoj sobi uklonjena) |
