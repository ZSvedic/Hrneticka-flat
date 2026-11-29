# Popis izvoda – rasvjeta i pametna kuća (model v25, 29. 11. 2026.)

Stan Hrnetička. Novi izvodi za zidnu i skrivenu rasvjetu, kutije za module pametne kuće (tipke scena, glavni prekidač, rolete), tipkala uz krevete i mjesto za Home Assistant Green. Strane svijeta prema tlocrtu (gore = sjever). Mjere u cm; visina = sredina izvoda od gotovog poda; udaljenost = vodoravno po zidu od najbližeg kuta sobe ili ruba otvora. Tolerancija ±5 cm dok se ne provjeri na licu mjesta.

**Napajanje (v24):** nove zidne svjetiljke napajaju se iz **najbliže postojeće utičnice** (njen strujni krug), ne iz razdjelnika: **bez novih kabela od razdjelnika i bez štemanja betonskog stropa.** Krugovi prema el. projektu (Mapa III, str. 56 i 62, razdjelnik +RS2): F1 rasvjeta dnevni boravak i kuhinja, F2 rasvjeta hodnik i sobe, F3 rasvjeta kupaonica, F14 utičnice radne ploče, F15 utičnice dnevnog boravka, F16 i F17 utičnice soba, F18 perilica rublja. **Svaki krug provjeriti ispitivačem prije spajanja.**

**Prije bušenja provjeriti trasu detektorom kabela.** Trase u nacrtu su prijedlog.

Shema s trasama i pogledima zidova: u istom PDF-u (`Hrneticka-elektricar-v25.pdf`), iza popisa. Plavo = gips-karton (kabel kroz šupljinu zida), crveno = beton/zid (štemanje od utičnice), ljubičasto = materijal zida treba provjeriti.

## Spavaća soba 1 (glavna)

| br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | status | napomena |
|---|---|---|---|---|---|---|---|---|---|
| 1 | zapadni zid | 37 od ruba vrata | 205 | izvod za zidnu svjetiljku (gore/dolje, 2× GU10) | gips-karton | F17 – dvostruka utičnica iza ormara, zapadni zid | pametna žarulja ili modul uz svjetiljku (otvorena točka 8) | izvesti | sjeverno od vrata kupaonice 1; kabel u šupljini GK zida, iznad vrata kupaonice, od utičnice iza ormara |
| 2 | istočni zid | 48 od SI kuta | 158 | izvod za zidnu svjetiljku (uz krevet, zasjenjena) | gips-karton | F17 – utičnica uz krevet (sjever), istočni zid | pametna žarulja ili modul uz svjetiljku (otvorena točka 8); tipkalo TB1 | izvesti | sjeverna strana kreveta, ravno iznad utičnice |
| 3 | istočni zid | 79 od JI kuta | 158 | izvod za zidnu svjetiljku (uz krevet, zasjenjena) | gips-karton | F17 – utičnica uz krevet (jug), istočni zid | pametna žarulja ili modul uz svjetiljku (otvorena točka 8); tipkalo TB2 | izvesti | južna strana kreveta, ravno iznad utičnice |
| 20 | zapadni zid | 85 od JZ kuta | 255 | napajanje LED trake i mjesto za driver (traka 160 cm na vrhu ormara, iza ruba) | provjeriti | F17 – dvostruka utičnica iza ormara, zapadni zid | pametni LED driver (Zigbee/Matter) | izvesti | iznad ormara (vrh ormara 236); izvod skriven iza ruba |
| L4 | južni zid | 11 od JI kuta | 30 | nova utičnica (podna lampa PILSKOTT, pametna) | provjeriti | F17 – utičnica uz krevet (jug), istočni zid | bez prekidača (lampa je pametna) | izvesti | uz JI kut; od utičnice uz krevet (jug), oko kuta |
| TB1 | istočni zid | 50 od SI kuta | 80 | tipkalo uz krevet (kutija, žica do modula svjetiljke 2) | gips-karton | – | ovisi o točki 8 | izvesti | iznad postojeće utičnice uz krevet |
| TB2 | istočni zid | 81 od JI kuta | 80 | tipkalo uz krevet (kutija, žica do modula svjetiljke 3) | gips-karton | – | ovisi o točki 8 | izvesti | iznad postojeće utičnice uz krevet |
| DB | južni zid | 18 od ruba vrata | 110 | tipke scena gore/dolje + modul (spavaća soba 1) | provjeriti | F2 rasvjeta | stropno svjetlo spavaće sobe 1 (otvorena točka 2) | postojeće mjesto | postojeća kutija uz vrata |
| KU1 | zapadni zid | 13 od ruba vrata | 110 | tipke kupaonice 1 + modul (strop + ogledalo M1) | gips-karton | F3 rasvjeta kupaonica | modul uključuje obične svjetiljke | postojeće mjesto | postojeći prekidač južno od vrata kupaonice 1 |
| R4 | istočni zid | 14 od SI kuta | 109 | tipke rolete + modul za roletu (ili novi motor, otvorena točka 5) | provjeriti | F2 rasvjeta | roleta (gore/dolje/stop) | postojeće mjesto | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |

## Dnevni boravak i kuhinja

| br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | status | napomena |
|---|---|---|---|---|---|---|---|---|---|
| 5 | sjeverni zid | 45 od ruba prozora | 241 | izvod za zidnu svjetiljku za sliku (nosač 18 cm), iznad slike bicikla | beton | F15 – utičnica iza TV elementa, sjeverni zid | pametni driver ili modul | **NE BUŠITI – čeka potvrdu** | visina ovisi o stvarnoj veličini slike |
| 7a | sjeverni zid | 60 od SI kuta | 192 | napajanje LED trake i mjesto za driver (traka iza ruba TV police + LED točke 6, 7 ispod police) | beton | F15 – utičnica iza TV elementa, sjeverni zid | pametni LED driver | izvesti | točna visina prema polici (vrh police 189); izvod skriven iza ruba police |
| 8 | istočni zid | 95 od ruba prozora | 217 | izvod za zidnu svjetiljku za sliku (nosač 18 cm) | beton | F15 – utičnica ispod prekidača, istočni zid | pametni driver ili modul | **NE BUŠITI – čeka potvrdu** | slika još nije odabrana |
| 9 | južni zid | 125 od ruba vrata | 213 | izvod za zidnu svjetiljku za sliku 100 cm (kabel ide vodoravnom zidnom letvicom) | gips-karton | F15 – utičnica uz vrata hodnika, južni zid | pametni driver ili modul | **NE BUŠITI – čeka potvrdu** | izvod u gips-kartonu, 17 cm zapadno od spoja s betonom; visina ovisi o stvarnoj veličini slike |
| K | zapadni zid | 73 od SZ kuta | 160 | napajanje LED letvi ispod gornjih kuhinjskih elemenata i mjesto za driver | gips-karton | F14 – utičnica iznad radne ploče, zapadni zid kuhinje | pametni LED driver | izvesti | unutar gornjeg elementa (dno elementa 150), ravno iznad utičnice |
| DA | južni zid | 111 od JZ kuta | 111 | tipke scena gore/dolje + modul (dnevni boravak i kuhinja) | gips-karton | F1 rasvjeta | stropna svjetla dnevnog boravka (otvorena točka 2) | postojeće mjesto | postojeća kutija prekidača uz vrata hodnika; dubina kutije (točka 1), nulvodič (točka 4) |
| R1 | sjeverni zid | 28 od ruba prozora | 110 | tipke rolete + modul za roletu (ili novi motor, otvorena točka 5) | provjeriti | F1 rasvjeta | roleta (gore/dolje/stop) | postojeće mjesto | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |
| R2 | istočni zid | 30 od ruba prozora | 109 | tipke rolete + modul za roletu (ili novi motor, otvorena točka 5) | provjeriti | F1 rasvjeta | roleta (gore/dolje/stop) | postojeće mjesto | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |
| R3 | južni zid | 29 od ruba vrata | 111 | tipke rolete + modul za roletu (ili novi motor, otvorena točka 5) | provjeriti | F1 rasvjeta | roleta (gore/dolje/stop) | postojeće mjesto | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |

## Hodnik – ulaz

| br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | status | napomena |
|---|---|---|---|---|---|---|---|---|---|
| MS | južni zid | 45 od ruba vrata | 100 | glavni prekidač "sve ugasi" + tipke scena hodnika | provjeriti | F2 rasvjeta | tipka šalje "sve ugasi" ili prekida krug (otvorena točka 3) | postojeće mjesto | postojeća kutija ispod razdjelnika, 220 cm od ulaznih vrata (izmjenični prekidač hodnika) |
| HB | sjeverni zid | 10 od ruba vrata | 110 | tipke scena hodnika (drugo mjesto izmjeničnog prekidača) | provjeriti | F2 rasvjeta | stropni spotovi hodnika i hodnika prema sobama | postojeće mjesto | postojeća kutija istočno od vrata spavaće sobe 1 |
| 18 | sjeverni zid | 77 od ruba vrata | 207 | izvod za zidnu svjetiljku za sliku 45 cm (nosač 18 cm) | provjeriti | F17 – utičnica uz vrata, južni zid spavaće sobe 1 | pametni driver ili modul | **NE BUŠITI – čeka potvrdu** | slika još nije odabrana; utičnica je s druge strane zida (spavaća soba 1); iza zida je instalacijsko okno |

## Hodnik – niša za garderobu

| br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | status | napomena |
|---|---|---|---|---|---|---|---|---|---|
| 19 | sjeverni zid | 77 od SI kuta | 200 | napajanje LED trake (140 cm) i driver u gornjem ormariću | provjeriti | F17 – dvostruka utičnica iza ormara, zapadni zid | pametni LED driver | izvesti | unutar gornjeg ormarića (190 – strop); utičnica u spavaćoj sobi 1 iza ormara – trasu provjeriti na licu mjesta |

## Hodnik – niša s policama

| br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | status | napomena |
|---|---|---|---|---|---|---|---|---|---|
| 11 | zapadni zid | 27 od SZ kuta | 265 | napajanje LED profila (5 × 58 cm) i mjesto za driver 24 V | provjeriti | F16 – utičnica uz vrata gostinjske sobe (zapadno od vrata) | pametni LED driver | izvesti | na vrhu niše, iznad gornje police; od utičnice u sobi 2 uz vrata, kroz zid na kraju hodnika (61 cm) |
| HUB | zapadni zid | 15 od JZ kuta | 245 | utičnica + mrežna utičnica RJ45 za Home Assistant Green (kabel CAT6 od HD ormara) | provjeriti | F16 – utičnica uz vrata gostinjske sobe (zapadno od vrata) | – | **NE BUŠITI – čeka potvrdu** | prijedlog A za otvorenu točku 7: u niši iznad gornje police (232), sredina stana; isti dovod kao 11 |

## Praonica

| br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | status | napomena |
|---|---|---|---|---|---|---|---|---|---|
| 10 | južni zid | 120 od JZ kuta | 175 | izvod za zidnu svjetiljku (gore/dolje, 2× GU10) | gips-karton | F16 – utičnica, sjeverni zid sobe 3 | pametna žarulja ili modul uz svjetiljku (otvorena točka 8); vlastite tipke S10 | izvesti | utičnica sobe 3 je s druge strane GK zida |
| S10 | zapadni zid | 15 od ruba vrata | 110 | tipke praonice (strop + svjetiljka 10) + modul | provjeriti | F1 rasvjeta | stropna svjetla praonice | postojeće mjesto | umjesto postojećeg prekidača |
| T | sjeverni zid | 32 od SI kuta | 210 | napajanje svjetla u ormaru (uključuje se otvaranjem vrata) | gips-karton | F18 – utičnica perilice/sušilice, sjeverni zid praonice | senzor vrata u svjetiljci | **NE BUŠITI – čeka potvrdu** | točno mjesto prema stolaru; krug F18 je krug perilice (malo opterećenje, dopušteno) |

## Spavaća soba 3

| br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | status | napomena |
|---|---|---|---|---|---|---|---|---|---|
| 15 | zapadni zid | 98 od JZ kuta | 129 | izvod za zidnu svjetiljku (za čitanje, zasjenjena) | provjeriti | F16 – utičnica uz vrata, zapadni zid sobe 3 | pametna žarulja ili modul uz svjetiljku (otvorena točka 8); tipkalo TC | izvesti | iznad uzglavlja, 98 cm od južnog zida; kabel vodoravno u zoni 15–45 cm iznad poda od utičnice uz vrata |
| 16 | istočni zid | 24 od ruba vrata | 175 | izvod za zidnu svjetiljku (gore/dolje, 2× GU10) | beton | F16 – dvostruka utičnica ispod stola, istočni zid sobe 3 | pametna žarulja ili modul uz svjetiljku (otvorena točka 8) | izvesti | lijevo (sjeverno) od stola, 45 od sredine stola; 75 iznad prekidača rolete (100) |
| 17 | istočni zid | 114 od ruba vrata | 175 | izvod za zidnu svjetiljku (gore/dolje, 2× GU10) | beton | F16 – dvostruka utičnica ispod stola, istočni zid sobe 3 | pametna žarulja ili modul uz svjetiljku (otvorena točka 8) | izvesti | desno (južno) od stola, 45 od sredine stola; ravno iznad dvostruke utičnice |
| 21 | sjeverni zid | 75 od SI kuta | 255 | napajanje LED trake i mjesto za driver (traka 150 cm na vrhu ormara, iza ruba) | gips-karton | F16 – utičnica, sjeverni zid sobe 3 | pametni LED driver | izvesti | iznad ormara (vrh ormara 236) |
| DC | zapadni zid | 18 od ruba vrata | 110 | tipke scena gore/dolje + modul (soba 3) | provjeriti | F2 rasvjeta | stropna svjetla sobe 3 (otvorena točka 2) | postojeće mjesto | postojeća kutija uz vrata |
| TC | zapadni zid | 120 od JZ kuta | 80 | tipkalo uz krevet (kutija, žica do modula svjetiljke 15) | provjeriti | – | ovisi o točki 8 | izvesti | ispod svjetiljke 15 |
| R5 | istočni zid | 15 od ruba vrata | 100 | tipke rolete + modul za roletu (ili novi motor, otvorena točka 5) | provjeriti | F2 rasvjeta | roleta (gore/dolje/stop) | postojeće mjesto | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |
| R6 | južni zid | 24 od ruba vrata | 110 | tipke rolete + modul za roletu (ili novi motor, otvorena točka 5) | provjeriti | F2 rasvjeta | roleta (gore/dolje/stop) | postojeće mjesto | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |

## Gostinjska soba

| br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | status | napomena |
|---|---|---|---|---|---|---|---|---|---|
| 12 | zapadni zid | 155 od SZ kuta | 175 | izvod za zidnu svjetiljku (za čitanje, zasjenjena) | beton | F16 – utičnica, zapadni zid gostinjske sobe (sjeverni kraj) | pametna žarulja ili modul uz svjetiljku (otvorena točka 8); tipkalo TD | izvesti | iznad kauča, točno nasuprot svjetiljke 13 (v25) |
| 13 | istočni zid | 95 od SI kuta | 175 | izvod za zidnu svjetiljku (gore/dolje, 2× GU10) | provjeriti | F16 – dvostruka utičnica ispod stola, istočni zid gostinjske sobe | pametna žarulja ili modul uz svjetiljku (otvorena točka 8) | izvesti | na sredini između otvorenog krila vrata i stola (v25); južna točka 14 se ne izvodi |
| TD | zapadni zid | 162 od JZ kuta | 80 | tipkalo uz krevet (kutija, žica do modula svjetiljke 12) | beton | – | ovisi o točki 8 | izvesti | ispod svjetiljke 12 |
| DD | sjeverni zid | 3 od ruba vrata | 110 | tipke scena gore/dolje + modul (gostinjska soba) | provjeriti | F2 rasvjeta | stropno svjetlo gostinjske sobe (otvorena točka 2) | postojeće mjesto | postojeća kutija uz vrata |
| R7 | južni zid | 25 od ruba prozora | 105 | tipke rolete + modul za roletu (ili novi motor, otvorena točka 5) | provjeriti | F2 rasvjeta | roleta (gore/dolje/stop) | postojeće mjesto | postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta |

## Kupaonica 1 (uz spavaću sobu)

| br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | status | napomena |
|---|---|---|---|---|---|---|---|---|---|
| M1 | sjeverni zid | 54 od SZ kuta | 200 | postojeći izvod za ogledalo sa svjetlom – bez radova | gips-karton | F3 rasvjeta kupaonica | preko KU1 | postojeće mjesto | zapadno ogledalo 70×70 (135–205) ga pokriva; driver iza ogledala (v25) |
| M1b | sjeverni zid | 51 od SI kuta | 200 | izvod za istočno ogledalo 70×70 (svjetlosni rub) | gips-karton | F3 rasvjeta kupaonica | preko KU1 | **NE BUŠITI – čeka potvrdu** | v25: kabel od M1 – kroz pločice ili drukčije (otvorena točka 10) |

## Kupaonica 2

| br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | status | napomena |
|---|---|---|---|---|---|---|---|---|---|
| KU2 | istočni zid | 71 od SI kuta | 130 | tipke kupaonice 2 + modul (strop + ogledalo M2) | provjeriti | F3 rasvjeta kupaonica | modul uključuje obične svjetiljke | postojeće mjesto | postojeći prekidač sjeverno od umivaonika |
| M2 | istočni zid | 107 od SI kuta | 200 | izvod za ogledalo sa svjetlosnim rubom (driver iza ogledala) | provjeriti | F3 rasvjeta kupaonica | preko KU2 | izvesti | ogledalo 70×70 (135–205, y 860–930) ga pokriva (v25); provjeriti postoji li već izvod (el. projekt) |

## Pametna kuća: moduli, tipke i glavni prekidač

- **Sva svjetla su pametna** (Zigbee, Matter ili Wi-Fi). Upravlja ih **Home Assistant Green** u hodniku prema sobama (HUB; mjesto još otvoreno).
- **Pametna svjetla trebaju stalni napon:** prekidač ne smije prekidati njihov krug i ispred njih ne smije biti dimer. Modul iza tipke tada samo javlja pritiske (odvojeni način rada), a izlaz modula ostaje stalno uključen ili premošten. Modul koji uključuje obično svjetlo (npr. kupaonice KU1, KU2) radi kao relej.
- **Tipke scena u svakoj sobi:** jedna tipka gore, jedna dolje (ugasi → ambijent → više svjetla → sve na maksimum; držanje = prigušivanje). Mjesta DA, DB, DC, DD, HB, S10, KU1, KU2 i MS su postojeće kutije prekidača.
- **Redoslijed rješenja za tipke:** 1. Shelly modul iza postojeće tipke ako je kutija dovoljno duboka; 2. ako je kutija 40 mm: Shelly Mini (29×34×16 mm) ili drugi modul te dubine; 3. ako ni to ne stane: bežični daljinski na **jednu AA bateriju** (ne CR2032). **Dubinu kutije izmjeriti** (otvorena točka 1).
- **Nulvodič u kutiji prekidača nije poznat** (otvorena točka 4). Većina modula ga treba; može se provući kroz postojeće cijevi.
- **Glavni prekidač MS** (hodnik, izlaz): gasi sva svjetla u stanu, uključujući kuhinjsku letvu i svjetla ormara. Ako prekida krug rasvjete, pametna stropna svjetla gube napajanje; zato se predlaže premostiti ga i postaviti tipku koja šalje "sve ugasi" (otvorena točka 3, provjeriti na licu mjesta).
- **Tipkala uz krevete** (TB1, TB2, TC, TD): žica do modula svoje svjetiljke ako se svjetiljka napaja preko modula; ako su žarulje pametne, tipkalo ide na mali ulazni modul ili postaje bežični daljinski (otvorena točka 8).
- **Rolete** (R1–R7, plus praonica prema el. projektu): električne rolete postaju pametne: modul iza svake tipke rolete ili novi motori (otvorena točka 5). Prema el. projektu motori su na krugovima rasvjete F1 (dnevni boravak) i F2 (sobe).
- **Uklopne utičnice L1–L3 više nisu potrebne:** podne lampe PILSKOTT su pametne i trebaju stalni napon (postojeće utičnice bez radova). L4 je nova obična utičnica.
- **Ormari:** svjetlo u ormaru spavaće sobe 1 napaja se iz postojeće dvostruke utičnice iza ormara (bez novog izvoda); u praonici izvod T prema stolaru.
- **Viseća lampa nad stolom** (D, postojeći stropni izvod) je IKEA PILSKOTT, pametna: stropni izvod treba stalni napon.

## Rasvjetna tijela

- **CRI (Ra) ≥ 90** za sve, **≥ 95** za svjetiljke za slike (5, 8, 9, 18).
- **Ambijent 2700 K**; stropna svjetla mogu biti 3000 K.
- Žarulje GU10 u zidnim svjetiljkama: IKEA LEDARE 345 lm, 2700 K, 36° (i iznad stolova u Sarinoj i gostinjskoj sobi), ili pametne GU10 (otvorena točka 8).
- LED trake i profili: pametni driveri (Zigbee/Matter), napajanje iz utičnice.

## Ne bušiti još (7)

- 5, 9: potvrditi stvarnu veličinu slika (bicikl, Canadair).
- 8, 18: slike još nisu odabrane.
- T: mjesto prema stolaru.
- HUB: mjesto Home Assistant Green još nije odlučeno (otvorena točka 7).

## Materijal zidova

Iz arhitektonskog nacrta 1:50: šrafirani zidovi su AB (pročelja, zid prema susjednom stanu u spavaćoj sobi 2); zidovi s oznakom GK10/GK12 su gips-karton (spavaća soba 1 – kuhinja, praonica – hodnik, praonica – spavaća soba 3, zapadni dio južnog zida dnevnog boravka). Ostale pregrade (10 cm, bez oznake) označene su **provjeriti**.
