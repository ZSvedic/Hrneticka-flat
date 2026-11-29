#!/usr/bin/env python3
"""Files for the electrician, in Croatian (v22 on): the outlet list (Markdown + printable HTML for a PDF) and a schematic
(plan with every new outlet and a proposed cable route, plus one elevation per wall with new points).
v24 (smart home, Zel 2026-11-29): new wall lights are fed from the nearest existing socket (its circuit), not from the board or
a ceiling point; module boxes (scene buttons, master switch MS, shutters R1-R7), bed buttons and the hub (HUB) are listed.
The point table POINTS below is the single source; positions are model coordinates (cm, y south) from the vNN model and
the light points in 05-works/light-points.md.
v25 (Zel 2026-11-29): guest room (was room 5) lights 12 and 13 at y 1166, 175; bathroom mirrors 70x70 in the ambient group (M1b new).
Distances along the wall are measured to the nearest room
corner or opening edge, computed from the model.
Usage (repo root): <venv>/bin/python 05-works/electrician.py <Home.xml of vNN> vNN
Writes 05-works/Hrneticka-elektricar-vNN.md and ONE PDF 05-works/Hrneticka-elektricar-vNN.pdf (list, then the plan with
routes, then the wall elevations). In-between files (list .html/.pdf, schematic .pdf/.svg) go to render/electrician/ (ignored).
Needs headless Chrome and pdfunite (poppler)."""
import sys, os, math, datetime, html, subprocess, xml.etree.ElementTree as ET
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle
from matplotlib.backends.backend_pdf import PdfPages

SRC, TAG = sys.argv[1], sys.argv[2]
WK = os.path.abspath('render/electrician'); os.makedirs(WK, exist_ok=True); DOC = f'05-works/Hrneticka-elektricar-{TAG}'
root = ET.parse(SRC).getroot()
CEIL = 280
TODAY = datetime.date.today().strftime('%d. %m. %Y.')

# ---- rooms (inner faces) and their Croatian names ---------------------------------------------------------------------------
ROOMS = {  # key: (name, x0, y0, x1, y1)
    'living': ('Dnevni boravak i kuhinja', 613, 306, 1465, 774),
    'bedroom': ('Spavaća soba 1 (glavna)', 233, 306, 603, 650),
    'ensuite': ('Kupaonica 1 (uz spavaću sobu)', 41, 306, 223, 595),
    'hall': ('Hodnik – ulaz', 41, 660, 613, 766),
    'niche': ('Hodnik – niša za garderobu', 41, 605, 223, 660),
    'corridor': ('Hodnik – prema sobama', 435, 766, 537, 1061),
    'cniche': ('Hodnik – niša s policama', 410, 945, 435, 1000),
    'bathroom': ('Kupaonica 2', 225, 778, 425, 1001),
    'laundry': ('Praonica', 547, 784, 822, 950),
    'sara': ('Spavaća soba 3', 547, 962, 822, 1348),
    'guest': ('Gostinjska soba', 225, 1011, 537, 1348),
    'guestd': ('Gostinjska soba', 225, 1071.45, 445, 1348),   # wall face west of the guest-room door
    'guestE': ('Gostinjska soba', 445, 1070.7, 537, 1348),    # east wall: it starts at the door wall (y 1071), not at y 1011 (v25)
}
SIDE = {'N': 'sjeverni zid', 'S': 'južni zid', 'E': 'istočni zid', 'W': 'zapadni zid'}
CORNER = {('N', 0): 'SZ kuta', ('N', 1): 'SI kuta', ('S', 0): 'JZ kuta', ('S', 1): 'JI kuta',
          ('W', 0): 'SZ kuta', ('W', 1): 'JZ kuta', ('E', 0): 'SI kuta', ('E', 1): 'JI kuta'}
def wall_line(room, side):
    _, x0, y0, x1, y1 = ROOMS[room]
    return {'N': ('y', y0, x0, x1), 'S': ('y', y1, x0, x1), 'W': ('x', x0, y0, y1), 'E': ('x', x1, y0, y1)}[side]

# ---- openings from the model -------------------------------------------------------------------------------------------------
OPEN = []
for e in root.iter('doorOrWindow'):
    a = e.attrib; n = a.get('name', '')
    if 'balustrade' in n or 'Shower' in n: continue
    ang = float(a.get('angle', 0)) % math.pi; w = float(a['width']); x, y = float(a['x']), float(a['y'])
    kind = 'prozora' if ('Window' in n or 'window' in n) else 'vrata'
    el = float(a.get('elevation') or 0); h = float(a['height'])
    if abs(ang) < 0.1 or abs(ang - math.pi) < 0.1: OPEN.append(('y', y, x - w / 2, x + w / 2, kind, el, h))
    else: OPEN.append(('x', x, y - w / 2, y + w / 2, kind, el, h))
def openings_on(room, side):
    ax, c, a, b = wall_line(room, side)
    return [o for o in OPEN if o[0] == ax and abs(o[1] - c) < 25 and o[3] > a and o[2] < b]
def reference(room, side, pos):
    """Nearest corner or opening edge along the wall: (distance, text)."""
    ax, c, a, b = wall_line(room, side)
    cands = [(abs(pos - a), 'od ' + CORNER[(side, 0)]), (abs(b - pos), 'od ' + CORNER[(side, 1)])]
    for o in openings_on(room, side):
        if o[2] - 1 <= pos <= o[3] + 1: continue
        cands += [(abs(pos - o[3]), 'od ruba ' + o[4]) if pos > o[3] else (abs(o[2] - pos), 'od ruba ' + o[4])]
    d, t = min(cands); return round(d), t

# ---- existing sockets that feed the new lights (v24, Zel 2026-11-29: no new cables from the board, no cutting of the concrete
# ceiling; every new wall light is fed from the nearest socket circuit). Positions from the as-built markers (site photos);
# circuits from the electrical project (Mapa III p. 56 numbers at each point, board +RS2 on p. 62): F14 kitchen worktop,
# F15 living room, F16 rooms (Sara, guest room), F17 rooms (master bedroom), F18 washing machine. Check each with a tester.
SOCK = {  # key: (x, y, height, circuit, Croatian description)
    'B-N': (602.6, 356, 62, 'F17', 'utičnica uz krevet (sjever), istočni zid'),
    'B-S': (602.6, 569, 60, 'F17', 'utičnica uz krevet (jug), istočni zid'),
    'B-W': (233.7, 517, 39, 'F17', 'dvostruka utičnica iza ormara, zapadni zid'),
    'B-D': (400, 649, 30, 'F17', 'utičnica uz vrata, južni zid spavaće sobe 1'),
    'L-S': (724, 773.4, 42, 'F15', 'utičnica uz vrata hodnika, južni zid'),
    'L-N': (1347, 307.2, 43, 'F15', 'utičnica iza TV elementa, sjeverni zid'),
    'L-E': (1464, 607, 35, 'F15', 'utičnica ispod prekidača, istočni zid'),
    'K-W': (614.2, 379, 119, 'F14', 'utičnica iznad radne ploče, zapadni zid kuhinje'),
    'S-N': (657, 962.8, 30, 'F16', 'utičnica, sjeverni zid sobe 3'),
    'S-W': (547.8, 1065, 39, 'F16', 'utičnica uz vrata, zapadni zid sobe 3'),
    'S-E': (821.1, 1215, 40, 'F16', 'dvostruka utičnica ispod stola, istočni zid sobe 3'),
    'R-W': (225.7, 1080, 30, 'F16', 'utičnica, zapadni zid gostinjske sobe (sjeverni kraj)'),
    'R-E': (536.2, 1286, 40, 'F16', 'dvostruka utičnica ispod stola, istočni zid gostinjske sobe'),
    'R-D': (442, 1071.5, 30, 'F16', 'utičnica uz vrata gostinjske sobe (zapadno od vrata)'),
    'P-N': (734, 784.6, 100, 'F18', 'utičnica perilice/sušilice, sjeverni zid praonice'),
}

# ---- the points -----------------------------------------------------------------------------------------------------------------
# no, room, side, pos (x for N/S walls, y for E/W), height, type, wall (GK/AB/?), feed (SOCK key or circuit text), control,
# status (ok/wait/exist), note. Control: what drives the point; "ovisi o točki 8" = smart bulb vs plain lamp + module (open point 8).
WL = 'izvod za zidnu svjetiljku'
C8 = 'pametna žarulja ili modul uz svjetiljku (otvorena točka 8)'
POINTS = [
    ('1', 'bedroom', 'W', 343, 205, WL + ' (gore/dolje, 2× GU10)', 'GK', 'B-W', C8, 'ok', 'sjeverno od vrata kupaonice 1; kabel u šupljini GK zida, iznad vrata kupaonice, od utičnice iza ormara'),
    ('2', 'bedroom', 'E', 353.8, 158, WL + ' (uz krevet, zasjenjena)', 'GK', 'B-N', C8 + '; tipkalo TB1', 'ok', 'sjeverna strana kreveta, ravno iznad utičnice'),
    ('3', 'bedroom', 'E', 571.2, 158, WL + ' (uz krevet, zasjenjena)', 'GK', 'B-S', C8 + '; tipkalo TB2', 'ok', 'južna strana kreveta, ravno iznad utičnice'),
    ('20', 'bedroom', 'W', 565, 255, 'napajanje LED trake i mjesto za driver (traka 160 cm na vrhu ormara, iza ruba)', '?', 'B-W', 'pametni LED driver (Zigbee/Matter)', 'ok', 'iznad ormara (vrh ormara 236); izvod skriven iza ruba'),
    ('L4', 'bedroom', 'S', 592, 30, 'nova utičnica (podna lampa PILSKOTT, pametna)', '?', 'B-S', 'bez prekidača (lampa je pametna)', 'ok', 'uz JI kut; od utičnice uz krevet (jug), oko kuta'),
    ('5', 'living', 'N', 1121.6, 241, WL + ' za sliku (nosač 18 cm), iznad slike bicikla', 'AB', 'L-N', 'pametni driver ili modul', 'wait', 'visina ovisi o stvarnoj veličini slike'),
    ('7a', 'living', 'N', 1405, 192, 'napajanje LED trake i mjesto za driver (traka iza ruba TV police + LED točke 6, 7 ispod police)', 'AB', 'L-N', 'pametni LED driver', 'ok', 'točna visina prema polici (vrh police 189); izvod skriven iza ruba police'),
    ('8', 'living', 'E', 672, 217, WL + ' za sliku (nosač 18 cm)', 'AB', 'L-E', 'pametni driver ili modul', 'wait', 'slika još nije odabrana'),
    ('9', 'living', 'S', 871, 213, WL + ' za sliku 100 cm (kabel ide vodoravnom zidnom letvicom)', 'GK', 'L-S', 'pametni driver ili modul', 'wait', 'izvod u gips-kartonu, 17 cm zapadno od spoja s betonom; visina ovisi o stvarnoj veličini slike'),
    ('K', 'living', 'W', 379, 160, 'napajanje LED letvi ispod gornjih kuhinjskih elemenata i mjesto za driver', 'GK', 'K-W', 'pametni LED driver', 'ok', 'unutar gornjeg elementa (dno elementa 150), ravno iznad utičnice'),
    ('DA', 'living', 'S', 724, 111, 'tipke scena gore/dolje + modul (dnevni boravak i kuhinja)', 'GK', 'F1 rasvjeta', 'stropna svjetla dnevnog boravka (otvorena točka 2)', 'exist', 'postojeća kutija prekidača uz vrata hodnika; dubina kutije (točka 1), nulvodič (točka 4)'),
    ('MS', 'hall', 'S', 250, 100, 'glavni prekidač "sve ugasi" + tipke scena hodnika', '?', 'F2 rasvjeta', 'tipka šalje "sve ugasi" ili prekida krug (otvorena točka 3)', 'exist', 'postojeća kutija ispod razdjelnika, 220 cm od ulaznih vrata (izmjenični prekidač hodnika)'),
    ('HB', 'hall', 'N', 392, 110, 'tipke scena hodnika (drugo mjesto izmjeničnog prekidača)', '?', 'F2 rasvjeta', 'stropni spotovi hodnika i hodnika prema sobama', 'exist', 'postojeća kutija istočno od vrata spavaće sobe 1'),
    ('18', 'hall', 'N', 459, 207, WL + ' za sliku 45 cm (nosač 18 cm)', '?', 'B-D', 'pametni driver ili modul', 'wait', 'slika još nije odabrana; utičnica je s druge strane zida (spavaća soba 1); iza zida je instalacijsko okno'),
    ('19', 'niche', 'N', 146, 200, 'napajanje LED trake (140 cm) i driver u gornjem ormariću', '?', 'B-W', 'pametni LED driver', 'ok', 'unutar gornjeg ormarića (190 – strop); utičnica u spavaćoj sobi 1 iza ormara – trasu provjeriti na licu mjesta'),
    ('11', 'cniche', 'W', 972, 265, 'napajanje LED profila (5 × 58 cm) i mjesto za driver 24 V', '?', 'R-D', 'pametni LED driver', 'ok', 'na vrhu niše, iznad gornje police; od utičnice u sobi 2 uz vrata, kroz zid na kraju hodnika (61 cm)'),
    ('HUB', 'cniche', 'W', 985, 245, 'utičnica + mrežna utičnica RJ45 za Home Assistant Green (kabel CAT6 od HD ormara)', '?', 'R-D', '–', 'wait', 'prijedlog A za otvorenu točku 7: u niši iznad gornje police (232), sredina stana; isti dovod kao 11'),
    ('10', 'laundry', 'S', 667, 175, WL + ' (gore/dolje, 2× GU10)', 'GK', 'S-N', C8 + '; vlastite tipke S10', 'ok', 'utičnica sobe 3 je s druge strane GK zida'),
    ('S10', 'laundry', 'W', 858, 110, 'tipke praonice (strop + svjetiljka 10) + modul', '?', 'F1 rasvjeta', 'stropna svjetla praonice', 'exist', 'umjesto postojećeg prekidača'),
    ('T', 'laundry', 'N', 790, 210, 'napajanje svjetla u ormaru (uključuje se otvaranjem vrata)', 'GK', 'P-N', 'senzor vrata u svjetiljci', 'wait', 'točno mjesto prema stolaru; krug F18 je krug perilice (malo opterećenje, dopušteno)'),
    ('15', 'sara', 'W', 1250, 129, WL + ' (za čitanje, zasjenjena)', '?', 'S-W', C8 + '; tipkalo TC', 'ok', 'iznad uzglavlja, 98 cm od južnog zida; kabel vodoravno u zoni 15–45 cm iznad poda od utičnice uz vrata'),
    ('16', 'sara', 'E', 1128.74, 175, WL + ' (gore/dolje, 2× GU10)', 'AB', 'S-E', C8, 'ok', 'lijevo (sjeverno) od stola, 45 od sredine stola; 75 iznad prekidača rolete (100)'),
    ('17', 'sara', 'E', 1218.74, 175, WL + ' (gore/dolje, 2× GU10)', 'AB', 'S-E', C8, 'ok', 'desno (južno) od stola, 45 od sredine stola; ravno iznad dvostruke utičnice'),
    ('21', 'sara', 'N', 747, 255, 'napajanje LED trake i mjesto za driver (traka 150 cm na vrhu ormara, iza ruba)', 'GK', 'S-N', 'pametni LED driver', 'ok', 'iznad ormara (vrh ormara 236)'),
    ('DC', 'sara', 'W', 1068, 110, 'tipke scena gore/dolje + modul (soba 3)', '?', 'F2 rasvjeta', 'stropna svjetla sobe 3 (otvorena točka 2)', 'exist', 'postojeća kutija uz vrata'),
    ('TC', 'sara', 'W', 1228, 80, 'tipkalo uz krevet (kutija, žica do modula svjetiljke 15)', '?', '–', 'ovisi o točki 8', 'ok', 'ispod svjetiljke 15'),
    ('12', 'guest', 'W', 1166, 175, WL + ' (za čitanje, zasjenjena)', 'AB', 'R-W', C8 + '; tipkalo TD', 'ok', 'iznad kauča, točno nasuprot svjetiljke 13 (v25)'),
    ('13', 'guestE', 'E', 1166, 175, WL + ' (gore/dolje, 2× GU10)', '?', 'R-E', C8, 'ok', 'na sredini između otvorenog krila vrata i stola (v25); južna točka 14 se ne izvodi'),
    ('TD', 'guest', 'W', 1186, 80, 'tipkalo uz krevet (kutija, žica do modula svjetiljke 12)', 'AB', '–', 'ovisi o točki 8', 'ok', 'ispod svjetiljke 12'),
    ('DD', 'guestd', 'N', 442, 110, 'tipke scena gore/dolje + modul (gostinjska soba)', '?', 'F2 rasvjeta', 'stropno svjetlo gostinjske sobe (otvorena točka 2)', 'exist', 'postojeća kutija uz vrata'),
    ('TB1', 'bedroom', 'E', 356, 80, 'tipkalo uz krevet (kutija, žica do modula svjetiljke 2)', 'GK', '–', 'ovisi o točki 8', 'ok', 'iznad postojeće utičnice uz krevet'),
    ('TB2', 'bedroom', 'E', 569, 80, 'tipkalo uz krevet (kutija, žica do modula svjetiljke 3)', 'GK', '–', 'ovisi o točki 8', 'ok', 'iznad postojeće utičnice uz krevet'),
    ('DB', 'bedroom', 'S', 400, 110, 'tipke scena gore/dolje + modul (spavaća soba 1)', '?', 'F2 rasvjeta', 'stropno svjetlo spavaće sobe 1 (otvorena točka 2)', 'exist', 'postojeća kutija uz vrata'),
    ('KU1', 'bedroom', 'W', 473, 110, 'tipke kupaonice 1 + modul (strop + ogledalo M1)', 'GK', 'F3 rasvjeta kupaonica', 'modul uključuje obične svjetiljke', 'exist', 'postojeći prekidač južno od vrata kupaonice 1'),
    ('M1', 'ensuite', 'N', 95, 200, 'postojeći izvod za ogledalo sa svjetlom – bez radova', 'GK', 'F3 rasvjeta kupaonica', 'preko KU1', 'exist', 'zapadno ogledalo 70×70 (135–205) ga pokriva; driver iza ogledala (v25)'),
    ('M1b', 'ensuite', 'N', 172, 200, 'izvod za istočno ogledalo 70×70 (svjetlosni rub)', 'GK', 'F3 rasvjeta kupaonica', 'preko KU1', 'wait', 'v25: kabel od M1 – kroz pločice ili drukčije (otvorena točka 10)'),
    ('KU2', 'bathroom', 'E', 849, 130, 'tipke kupaonice 2 + modul (strop + ogledalo M2)', '?', 'F3 rasvjeta kupaonica', 'modul uključuje obične svjetiljke', 'exist', 'postojeći prekidač sjeverno od umivaonika'),
    ('M2', 'bathroom', 'E', 885, 200, 'izvod za ogledalo sa svjetlosnim rubom (driver iza ogledala)', '?', 'F3 rasvjeta kupaonica', 'preko KU2', 'ok', 'ogledalo 70×70 (135–205, y 860–930) ga pokriva (v25); provjeriti postoji li već izvod (el. projekt)'),
]
# Shutter switch boxes (existing): the electrical plan (p. 56) draws an up/down shutter switch at these as-built switch positions.
SHUT = [('R1', 'living', 'N', 1105, 110), ('R2', 'living', 'E', 607, 109), ('R3', 'living', 'S', 967, 111), ('R4', 'bedroom', 'E', 320, 109),
        ('R5', 'sara', 'E', 1120, 100), ('R6', 'sara', 'S', 630, 110), ('R7', 'guest', 'S', 483, 105)]
for r in SHUT:
    POINTS.append((r[0], r[1], r[2], r[3], r[4], 'tipke rolete + modul za roletu (ili novi motor, otvorena točka 5)', '?', 'F1 rasvjeta' if r[1] == 'living' else 'F2 rasvjeta',
                   'roleta (gore/dolje/stop)', 'exist', 'postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta'))
ORDER = ['living', 'hall', 'niche', 'cniche', 'bedroom', 'ensuite', 'bathroom', 'laundry', 'sara', 'guest', 'guestd', 'guestE']
JOINTS = {('living', 'S'): [(888, 'spoj: zapadno gips-karton | istočno beton (275 od JZ kuta)')]}   # from the draft (row 9) and the architect plan
MAT = {'GK': ('gips-karton', '#1f6fd1'), 'AB': ('beton', '#d12a1f'), '?': ('provjeriti', '#8a3fd1')}
def xy(p):
    ax, c, a, b = wall_line(p[1], p[2]); return (p[3], c) if ax == 'y' else (c, p[3])
def feed(p): return SOCK.get(p[7])
def circuit(p):
    s = feed(p); return f'{s[3]} – {s[4]}' if s else p[7]
def routed(p): return feed(p) is not None and p[9] != 'exist'

# ---- Markdown + HTML list ----------------------------------------------------------------------------------------------------------
def status(p): return {'ok': 'izvesti', 'wait': '**NE BUŠITI – čeka potvrdu**', 'exist': 'postojeće mjesto'}[p[9]]
groups = {}
for p in POINTS: groups.setdefault(ROOMS[p[1]][0], []).append(p)
md = [f'# Popis izvoda – rasvjeta i pametna kuća (model {TAG}, {TODAY})', '',
      'Stan Hrnetička. Novi izvodi za zidnu i skrivenu rasvjetu, kutije za module pametne kuće (tipke scena, glavni prekidač, rolete), '
      'tipkala uz krevete i mjesto za Home Assistant Green. Strane svijeta prema tlocrtu (gore = sjever). Mjere u cm; visina = sredina '
      'izvoda od gotovog poda; udaljenost = vodoravno po zidu od najbližeg kuta sobe ili ruba otvora. Tolerancija ±5 cm dok se ne provjeri na licu mjesta.', '',
      '**Napajanje (v24):** nove zidne svjetiljke napajaju se iz **najbliže postojeće utičnice** (njen strujni krug), ne iz razdjelnika: '
      '**bez novih kabela od razdjelnika i bez štemanja betonskog stropa.** Krugovi prema el. projektu (Mapa III, str. 56 i 62, razdjelnik +RS2): '
      'F1 rasvjeta dnevni boravak i kuhinja, F2 rasvjeta hodnik i sobe, F3 rasvjeta kupaonica, F14 utičnice radne ploče, F15 utičnice dnevnog boravka, '
      'F16 i F17 utičnice soba, F18 perilica rublja. **Svaki krug provjeriti ispitivačem prije spajanja.**', '',
      '**Prije bušenja provjeriti trasu detektorom kabela.** Trase u nacrtu su prijedlog.', '',
      'Shema s trasama i pogledima zidova: u istom PDF-u (`Hrneticka-elektricar-' + TAG + '.pdf`), iza popisa. Plavo = gips-karton (kabel kroz šupljinu zida), '
      'crveno = beton/zid (štemanje od utičnice), ljubičasto = materijal zida treba provjeriti.', '']
for name, ps in groups.items():
    md += [f'## {name}', '', '| br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | status | napomena |', '|---|---|---|---|---|---|---|---|---|---|']
    for p in ps:
        d, t = reference(p[1], p[2], p[3])
        md.append(f'| {p[0]} | {SIDE[p[2]]} | {d} {t} | {p[4]} | {p[5]} | {MAT[p[6]][0]} | {circuit(p)} | {p[8]} | {status(p)} | {p[10]} |')
    md.append('')
nwait = sum(p[9] == 'wait' for p in POINTS)
md += ['## Pametna kuća: moduli, tipke i glavni prekidač', '',
       '- **Sva svjetla su pametna** (Zigbee, Matter ili Wi-Fi). Upravlja ih **Home Assistant Green** u hodniku prema sobama (HUB; mjesto još otvoreno).',
       '- **Pametna svjetla trebaju stalni napon:** prekidač ne smije prekidati njihov krug i ispred njih ne smije biti dimer. Modul iza tipke tada samo javlja pritiske '
       '(odvojeni način rada), a izlaz modula ostaje stalno uključen ili premošten. Modul koji uključuje obično svjetlo (npr. kupaonice KU1, KU2) radi kao relej.',
       '- **Tipke scena u svakoj sobi:** jedna tipka gore, jedna dolje (ugasi → ambijent → više svjetla → sve na maksimum; držanje = prigušivanje). '
       'Mjesta DA, DB, DC, DD, HB, S10, KU1, KU2 i MS su postojeće kutije prekidača.',
       '- **Redoslijed rješenja za tipke:** 1. Shelly modul iza postojeće tipke ako je kutija dovoljno duboka; 2. ako je kutija 40 mm: Shelly Mini (29×34×16 mm) ili drugi modul te dubine; '
       '3. ako ni to ne stane: bežični daljinski na **jednu AA bateriju** (ne CR2032). **Dubinu kutije izmjeriti** (otvorena točka 1).',
       '- **Nulvodič u kutiji prekidača nije poznat** (otvorena točka 4). Većina modula ga treba; može se provući kroz postojeće cijevi.',
       '- **Glavni prekidač MS** (hodnik, izlaz): gasi sva svjetla u stanu, uključujući kuhinjsku letvu i svjetla ormara. Ako prekida krug rasvjete, '
       'pametna stropna svjetla gube napajanje; zato se predlaže premostiti ga i postaviti tipku koja šalje "sve ugasi" (otvorena točka 3, provjeriti na licu mjesta).',
       '- **Tipkala uz krevete** (TB1, TB2, TC, TD): žica do modula svoje svjetiljke ako se svjetiljka napaja preko modula; ako su žarulje pametne, tipkalo ide na mali ulazni modul ili postaje bežični daljinski (otvorena točka 8).',
       '- **Rolete** (R1–R7, plus praonica prema el. projektu): električne rolete postaju pametne: modul iza svake tipke rolete ili novi motori (otvorena točka 5). '
       'Prema el. projektu motori su na krugovima rasvjete F1 (dnevni boravak) i F2 (sobe).',
       '- **Uklopne utičnice L1–L3 više nisu potrebne:** podne lampe PILSKOTT su pametne i trebaju stalni napon (postojeće utičnice bez radova). L4 je nova obična utičnica.',
       '- **Ormari:** svjetlo u ormaru spavaće sobe 1 napaja se iz postojeće dvostruke utičnice iza ormara (bez novog izvoda); u praonici izvod T prema stolaru.',
       '- **Viseća lampa nad stolom** (D, postojeći stropni izvod) je IKEA PILSKOTT, pametna: stropni izvod treba stalni napon.', '',
       '## Rasvjetna tijela', '',
       '- **CRI (Ra) ≥ 90** za sve, **≥ 95** za svjetiljke za slike (5, 8, 9, 18).',
       '- **Ambijent 2700 K**; stropna svjetla mogu biti 3000 K.',
       '- Žarulje GU10 u zidnim svjetiljkama: IKEA LEDARE 345 lm, 2700 K, 36° (i iznad stolova u Sarinoj i gostinjskoj sobi), ili pametne GU10 (otvorena točka 8).',
       '- LED trake i profili: pametni driveri (Zigbee/Matter), napajanje iz utičnice.', '',
       f'## Ne bušiti još ({nwait})', '',
       '- 5, 9: potvrditi stvarnu veličinu slika (bicikl, Canadair).', '- 8, 18: slike još nisu odabrane.', '- T: mjesto prema stolaru.',
       '- HUB: mjesto Home Assistant Green još nije odlučeno (otvorena točka 7).', '',
       '## Materijal zidova', '',
       'Iz arhitektonskog nacrta 1:50: šrafirani zidovi su AB (pročelja, zid prema susjednom stanu u spavaćoj sobi 2); zidovi s oznakom GK10/GK12 su gips-karton '
       '(spavaća soba 1 – kuhinja, praonica – hodnik, praonica – spavaća soba 3, zapadni dio južnog zida dnevnog boravka). '
       'Ostale pregrade (10 cm, bez oznake) označene su **provjeriti**.', '']
open(f'{DOC}.md', 'w').write('\n'.join(md))


def md_inline(s): return html.escape(s).replace('**', '\x00').replace('`', '')
def to_html(lines):
    out, intable = [], False
    for l in lines:
        if l.startswith('|---'): continue
        if l.startswith('|'):
            cells = [c.strip() for c in l.strip('|').split('|')]
            if not intable: out.append('<table><tr>' + ''.join(f'<th>{html.escape(c)}</th>' for c in cells) + '</tr>'); intable = True; continue
            cls = ' class="wait"' if 'NE BUŠITI' in l else ''
            out.append(f'<tr{cls}>' + ''.join(f'<td>{c}</td>' for c in cells) + '</tr>'); continue
        if intable: out.append('</table>'); intable = False
        if l.startswith('# '): out.append(f'<h1>{html.escape(l[2:])}</h1>')
        elif l.startswith('## '): out.append(f'<h2>{html.escape(l[3:])}</h2>')
        elif l.startswith('- '): out.append(f'<li>{l[2:]}</li>')
        elif l: out.append(f'<p>{l}</p>')
    if intable: out.append('</table>')
    s = '\n'.join(out)
    import re
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s); s = re.sub(r'`(.+?)`', r'<code>\1</code>', s)
    return s
page = f'''<!DOCTYPE html><html lang="hr"><head><meta charset="utf-8"><title>Popis izvoda – Hrnetička {TAG}</title><style>
@page{{size:A4 landscape;margin:12mm}} body{{font:10pt/1.35 system-ui,-apple-system,"Segoe UI",sans-serif;color:#111}}
h1{{font-size:16pt;margin:0 0 6px}} h2{{font-size:12pt;margin:14px 0 4px;break-after:avoid}} p,li{{margin:3px 0}}
table{{border-collapse:collapse;width:100%;font-size:8.5pt;break-inside:auto}} th,td{{border:1px solid #999;padding:3px 5px;vertical-align:top;text-align:left}}
th{{background:#eee}} tr{{break-inside:avoid}} tr.wait td{{background:#fde2e0}} code{{font-size:9pt}}
</style></head><body>{to_html(md)}</body></html>'''
open(f'{WK}/list-{TAG}.html', 'w').write(page)

# ---- schematic: plan ---------------------------------------------------------------------------------------------------------------
def wall_polys():
    for w in root.iter('wall'):
        a = w.attrib; x1, y1, x2, y2, t = [float(a[k]) for k in ('xStart', 'yStart', 'xEnd', 'yEnd', 'thickness')]
        L = math.hypot(x2 - x1, y2 - y1) or 1; nx, ny = -(y2 - y1) / L * t / 2, (x2 - x1) / L * t / 2
        yield [(x1 + nx, y1 + ny), (x2 + nx, y2 + ny), (x2 - nx, y2 - ny), (x1 - nx, y1 - ny)]
ASB = [(float(e.get('x')), float(e.get('y'))) for e in root.iter('pieceOfFurniture') if e.get('name', '').startswith('As built:')]
fig_plan = plt.figure(figsize=(16.5, 11.7)); ax = fig_plan.add_axes([0.02, 0.06, 0.70, 0.88])
for poly in wall_polys(): ax.add_patch(Polygon(poly, closed=True, fc='#777', ec='#555', lw=0.3))
for o in OPEN:
    if o[0] == 'y': ax.plot([o[2], o[3]], [o[1], o[1]], color='#9ad', lw=3)
    else: ax.plot([o[1], o[1]], [o[2], o[3]], color='#9ad', lw=3)
for k, (n, x0, y0, x1, y1) in ROOMS.items():
    if k in ('niche', 'cniche', 'guestd', 'guestE'): continue
    ax.text((x0 + x1) / 2, (y0 + y1) / 2, n, ha='center', va='center', fontsize=8, color='#888', style='italic', wrap=True)
for x, y in ASB: ax.plot(x, y, 's', ms=2.5, color='#bbb')
for k, s in SOCK.items(): ax.plot(s[0], s[1], marker='$\\perp$', ms=10, color='#2a8a3a')
for p in POINTS:
    x, y = xy(p); col = MAT[p[6]][1]
    if routed(p):
        s = feed(p); ax.plot([s[0], x], [s[1], y], ls=(0, (4, 3)), color='#2a8a3a', lw=1.1)   # from the feeding socket (proposed)
    fc = '#fff' if p[9] == 'exist' else ('#fde2e0' if p[9] == 'wait' else col)
    shape = 's' if (p[0][0] in 'DTSKMRH' and p[0] not in ('T', 'K', 'M1', 'M2')) else 'o'
    ax.plot(x, y, shape, ms=11, mfc=fc, mec=col, mew=2)
    off = (-26, -14) if p[0].startswith('T') and p[0] != 'T' else ((8, -14) if p[0] in ('K', '3', '15') else
          ((-24, 4) if p[0] in ('13', 'R1', 'R5', 'HB') else (6, 6)))
    ax.annotate(p[0], (x, y), xytext=off, textcoords='offset points', fontsize=8.5, weight='bold', color='#111')
ax.set_xlim(20, 1490); ax.set_ylim(1380, 280); ax.set_aspect('equal'); ax.axis('off')
ax.plot([40, 140], [1370, 1370], color='k', lw=2); ax.text(90, 1362, '1 m', ha='center', fontsize=8)
ax.annotate('S', xy=(1440, 300), xytext=(1440, 360), ha='center', fontsize=12, weight='bold', arrowprops=dict(arrowstyle='-|>', color='k'))
lg = fig_plan.add_axes([0.73, 0.06, 0.26, 0.88]); lg.axis('off')
txt = [(f'Hrnetička – izvodi za rasvjetu i pametnu kuću', 11, 'bold'), (f'model {TAG}, {TODAY}', 9, 'normal'), ('', 6, 'normal'),
       ('Trasa u zidu (pogledi zidova na sljedećim stranicama):', 9, 'bold')]
y = 0.98
for t, s, w in txt: lg.text(0, y, t, fontsize=s, weight=w, va='top'); y -= 0.028 if s > 6 else 0.012
for k, (n, c) in MAT.items():
    lg.plot([0, 0.08], [y - 0.008] * 2, color=c, lw=3); lg.text(0.11, y, {'GK': 'gips-karton: kabel kroz šupljinu zida, jedna rupa na izvodu', 'AB': 'beton / zid: štemanje', '?': 'materijal zida provjeriti'}[k], fontsize=8, va='top'); y -= 0.03
for t in ['- - -  (zeleno) od najbliže postojeće utičnice (prijedlog);', '         bez novih kabela od razdjelnika, bez štemanja stropa',
          '⊥  (zeleno) utičnica koja napaja novi izvod (krug F14–F18)', '▪  postojeći prekidač / utičnica (s fotografija)',
          '●  novi izvod (boja = materijal zida)', '■  modul / tipke scena / tipkalo / glavni prekidač',
          '○ □  postojeće mjesto (zamijeniti tipku, ugraditi modul)', 'ružičasto: NE BUŠITI – čeka potvrdu', '',
          'Pravila: od utičnice vodoravno u zoni 15–45 cm iznad', 'poda, zatim okomito do izvoda; okomito uz kutove', 'i otvore u zoni 10–30 cm (DIN 18015-3).',
          'Prije bušenja provjeriti trasu detektorom kabela.', 'Strane svijeta prema tlocrtu (gore = sjever).', '']:
    lg.text(0, y, t, fontsize=8, va='top'); y -= 0.024
for p in POINTS:
    if y < 0.01: break
    lg.text(0, y, f'{p[0]:>4}  {p[5][:62]}', fontsize=6.3, va='top', family='DejaVu Sans Mono'); y -= 0.0165
lg.set_xlim(0, 1); lg.set_ylim(0, 1)
fig_plan.savefig(f'{WK}/shema-{TAG}.svg')

# ---- schematic: wall elevations ----------------------------------------------------------------------------------------------------
walls = {}
for p in POINTS: walls.setdefault((p[1], p[2]), []).append(p)
def elevation(ax, room, side, ps):
    axn, c, a, b = wall_line(room, side); L = b - a
    # seen from inside the room: N wall west->east, S wall east->west, E wall north->south, W wall south->north
    flip = side in ('S', 'W')
    def u(pos): return (b - pos) if flip else (pos - a)
    ax.add_patch(Rectangle((0, 0), L, CEIL, fc='#f6f6f6', ec='#444', lw=1))
    for o in openings_on(room, side):
        u0, u1 = sorted((u(max(o[2], a)), u(min(o[3], b)))); ax.add_patch(Rectangle((u0, o[5]), u1 - u0, min(o[6], CEIL - o[5]), fc='#dbe9f5', ec='#7a9cc0', lw=0.8))
        ax.text((u0 + u1) / 2, o[5] + 8, o[4].replace('prozora', 'prozor'), ha='center', fontsize=6, color='#557')
    for jp, jt in JOINTS.get((room, side), []):
        ax.plot([u(jp)] * 2, [0, CEIL], color='#555', ls=':', lw=1); ax.text(u(jp), CEIL / 2, jt, rotation=90, fontsize=6.5, ha='right', va='center', color='#555')
    for e in root.iter('pieceOfFurniture'):
        if not e.get('name', '').startswith('As built:'): continue
        ex, ey = float(e.get('x')), float(e.get('y')); el = float(e.get('elevation') or 0) + float(e.get('height')) / 2
        on = abs((ey if axn == 'y' else ex) - c) < 4 and a <= (ex if axn == 'y' else ey) <= b
        if on: ax.plot(u(ex if axn == 'y' else ey), el, 's', ms=4, color='#aaa')
    for p in ps:
        uu = u(p[3]); col = MAT[p[6]][1]
        ls = '-' if p[6] != '?' else (0, (3, 2))
        if routed(p):
            s = feed(p); sx, sy, sh = s[0], s[1], s[2]
            same = abs((sy if axn == 'y' else sx) - c) < 6 and a - 1 <= (sx if axn == 'y' else sy) <= b + 1
            if same:                                                        # socket on this wall: along the lower zone, then up
                us = u(sx if axn == "y" else sy); zone = sh
                ax.plot([us, us, uu, uu], [sh, zone, zone, p[4]], color=col, lw=2.2, ls=ls)
                ax.plot(us, sh, marker='$\\perp$', ms=9, color='#2a8a3a')
            else:                                                           # socket in another wall or room
                ax.plot([uu, uu], [30, p[4]], color=col, lw=2.2, ls=ls)
                ax.text(uu, 22, f'iz utičnice {s[3]}\n(drugi zid)', fontsize=5.8, ha='center', va='top', color='#2a8a3a')
        fc = '#fff' if p[9] == 'exist' else ('#fde2e0' if p[9] == 'wait' else col)
        ax.plot(uu, p[4], 'o', ms=8, mfc=fc, mec=col, mew=2)
        d, t = reference(room, side, p[3])
        ax.annotate(f'{p[0]}\n{d} {t.replace("od ", "")}\nh {p[4]}', (uu, p[4]), xytext=(5, -4), textcoords='offset points', fontsize=6.5, va='top')
    ax.set_xlim(-10, L + 10); ax.set_ylim(-10, CEIL + 12); ax.set_aspect('equal'); ax.axis('off')
    ends = {'N': ('Z', 'I'), 'S': ('I', 'Z'), 'E': ('S', 'J'), 'W': ('J', 'S')}[side]
    ax.text(0, CEIL + 4, ends[0], fontsize=7, color='#666'); ax.text(L, CEIL + 4, ends[1], fontsize=7, color='#666', ha='right')
    mats = {MAT[p[6]][0] for p in ps}
    ax.set_title(f'{ROOMS[room][0]} – {SIDE[side]} (pogled iz sobe, dužina {L:.0f}, visina {CEIL}) – {", ".join(sorted(mats))}', fontsize=7.5, loc='left')
keys = sorted(walls, key=lambda k: (ORDER.index(k[0]), 'NESW'.index(k[1])))
figs = []
for i in range(0, len(keys), 6):
    f, axs = plt.subplots(3, 2, figsize=(16.5, 11.7)); f.subplots_adjust(left=0.02, right=0.98, top=0.94, bottom=0.03, hspace=0.25, wspace=0.05)
    f.suptitle(f'Hrnetička – pogledi zidova s novim izvodima (model {TAG}, {TODAY}); trasa od utičnice (⊥); plavo gips-karton, crveno beton, ljubičasto provjeriti; mjere u cm od gotovog poda', fontsize=10, x=0.02, ha='left')
    for j, axx in enumerate(axs.flat):
        if i + j < len(keys): elevation(axx, keys[i + j][0], keys[i + j][1], walls[keys[i + j]])
        else: axx.axis('off')
    figs.append(f)
with PdfPages(f'{WK}/shema-{TAG}.pdf') as pdf:
    pdf.savefig(fig_plan)
    for f in figs: pdf.savefig(f)
def run(p): s = feed(p); return abs(p[4] - s[2]) + math.hypot(s[0] - xy(p)[0], s[1] - xy(p)[1])
chase = sum(run(p) for p in POINTS if p[6] == 'AB' and p[9] == 'ok' and routed(p)); unk = sum(run(p) for p in POINTS if p[6] == '?' and p[9] == 'ok' and routed(p))
print(f'{len(POINTS)} points ({nwait} wait), {len(keys)} walls, {len(figs)} elevation pages; vertical chase in concrete about {chase / 100:.1f} m, in walls to check {unk / 100:.1f} m')
# one PDF for the electrician: the list (printed by headless Chrome) + the schematic pages
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless=new', '--no-pdf-header-footer',
                f'--print-to-pdf={WK}/list-{TAG}.pdf', f'file://{WK}/list-{TAG}.html'], check=True, capture_output=True)
subprocess.run(['pdfunite', f'{WK}/list-{TAG}.pdf', f'{WK}/shema-{TAG}.pdf', f'{DOC}.pdf'], check=True)
print('written:', f'{DOC}.md', f'{DOC}.pdf')
