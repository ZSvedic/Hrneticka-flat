#!/usr/bin/env python3
# One-time file, converts the model (.sh3d) into the Croatian electrician files: outlet list and schematic PDF, last modified by Opus 5.5 on 2026-12-02 12:49
"""Files for the electrician, in Croatian: the outlet list (Markdown + printable HTML for a PDF) and a schematic (plan with every
new outlet and a proposed cable route, plus one elevation per wall with new points).
Every point is an item CODE (AGENTS.md). Its position comes from the model, never from here: a new outlet or box is an invisible
marker "<code>: outlet" (group "ELECTRICIAN"), an existing box is the as-built item "<code> – as built: …". This file only says
what to do at each code: Croatian text, wall material, feeding socket, control, status, note.
Distances along the wall are measured to the nearest room corner or opening edge, computed from the model.
Usage (repo root): <venv>/bin/python 05-works/electrician.py 04-model/Hrneticka.sh3d <version number, e.g. 27>
The version and date go inside the files ("v27 (2026-12-02)"), never in the file names.
Writes 05-works/Hrneticka-elektricar.md and ONE PDF 05-works/Hrneticka-elektricar.pdf (list, then the plan with routes, then the
wall elevations). In-between files go to render/electrician/ (ignored). Needs headless Chrome and pdfunite (poppler)."""
import sys, os, math, datetime, html, subprocess, re, zipfile, xml.etree.ElementTree as ET
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle
from matplotlib.backends.backend_pdf import PdfPages

SRC, VER = sys.argv[1], int(sys.argv[2]); TAG = f'v{VER}'
WK = os.path.abspath('render/electrician'); os.makedirs(WK, exist_ok=True); DOC = '05-works/Hrneticka-elektricar'
root = ET.fromstring(zipfile.ZipFile(SRC).read('Home.xml')) if SRC.endswith('.sh3d') else ET.parse(SRC).getroot()  # read the .sh3d itself: never a stale copy
CEIL = 280
TODAY = datetime.date.today().isoformat(); VTXT = f'v{VER} ({TODAY})'
CHANGES = 'hall-switch-2 je uz ulazna vrata (strana kvake), a ne ispod razdjelnika; prekidač ispod razdjelnika je svjetlo kupaonice (hall-switch-3); tipke uz krevet u spavaćoj sobi idu u postojeće kutije utičnica; ukinute kid-button-1 i guest-button-1'

# ---- rooms: walls for the distance references. Main rooms come from the model's room outlines; the hall is split into its
# parts (entrance, wardrobe niche, corridor, shelf niche) and the guest room's door wall and east wall are separate pieces.
HR = {'Living room': ('living', 'Living room (dnevni boravak i kuhinja)'), 'Bedroom': ('bedroom', 'Bedroom (spavaća soba)'),
      'Bedroom bathroom': ('bedroom-bath', 'Bedroom bathroom (kupaonica uz spavaću sobu)'), 'Bathroom': ('bath', 'Bathroom (kupaonica)'),
      'Laundry': ('laundry', 'Laundry (praonica)'), 'Kid room': ('kid', 'Kid room (dječja soba)'), 'Guest room': ('guest', 'Guest room (gostinjska soba)')}
ROOMS = {}
for r in root.iter('room'):
    if r.get('name') in HR:
        xs = [float(p.get('x')) for p in r.findall('point')]; ys = [float(p.get('y')) for p in r.findall('point')]
        k, n = HR[r.get('name')]; ROOMS[k] = (n, min(xs), min(ys), max(xs), max(ys))
ROOMS.update({  # parts of a room outline (wall segments, not item positions)
    'hall': ('Hall (hodnik – ulaz)', 41, 660, 613, 766),
    'niche': ('Hall (hodnik – niša za garderobu)', 41, 605, 223, 661),
    'corridor': ('Corridor (hodnik prema sobama)', 435, 766, 537, 1061),
    'cniche': ('Corridor (niša s policama)', 410, 945, 435, 1000),
    'guestd': ('Guest room (gostinjska soba)', 225, 1071.45, 445, 1348),   # wall face west of the guest-room door
    'guestE': ('Guest room (gostinjska soba)', 445, 1070.7, 537, 1348)})  # east wall: it starts at the door wall
SIDE = {'N': 'sjeverni zid', 'S': 'južni zid', 'E': 'istočni zid', 'W': 'zapadni zid'}
CORNER = {('N', 0): 'SZ kuta', ('N', 1): 'SI kuta', ('S', 0): 'JZ kuta', ('S', 1): 'JI kuta',
          ('W', 0): 'SZ kuta', ('W', 1): 'JZ kuta', ('E', 0): 'SI kuta', ('E', 1): 'JI kuta'}
def wall_line(room, side):
    _, x0, y0, x1, y1 = ROOMS[room]
    return {'N': ('y', y0, x0, x1), 'S': ('y', y1, x0, x1), 'W': ('x', x0, y0, y1), 'E': ('x', x1, y0, y1)}[side]

# ---- item positions by code, from the model ----------------------------------------------------------------------------------
POS = {}   # code -> (x, y, height of the centre above floor)
for e in root.iter('pieceOfFurniture'):
    n = e.get('name', ''); m = re.match(r'([a-z]+(?:-[a-z]+)*-\d+)(: outlet|: 24 V box| – as built)', n)
    if m and m.group(2) == ': 24 V box':   # flush box next to the feeding socket: 24 V power supply + Shelly Plus RGBW PM
        POS[m.group(1) + ' (kutija 24 V)'] = (float(e.get('x')), float(e.get('y')), round(float(e.get('elevation') or 0) + float(e.get('height')) / 2))
    elif m and (m.group(2) == ': outlet' or m.group(1) not in POS):
        POS[m.group(1)] = (float(e.get('x')), float(e.get('y')), round(float(e.get('elevation') or 0) + float(e.get('height')) / 2))
JOINT = next(e for e in root.iter('pieceOfFurniture') if e.get('name', '').startswith('Wall joint'))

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

# ---- existing sockets that feed the new lights (Zel 2026-11-29: no new cables from the board, no cutting of the concrete
# ceiling; every new wall light is fed from the nearest socket circuit). Circuits from the electrical project (Mapa III p. 56
# numbers at each point, board +RS2 on p. 62). Check each with a tester. Positions: the as-built items in the model.
CIRC = {  # socket code: (circuit, Croatian description)
    'bedroom-socket-1': ('F17', 'utičnica uz krevet (sjever), istočni zid'), 'bedroom-socket-2': ('F17', 'utičnica uz krevet (jug), istočni zid'),
    'bedroom-socket-4': ('F17', 'dvostruka utičnica iza ormara, zapadni zid'), 'bedroom-socket-3': ('F17', 'utičnica uz vrata, južni zid spavaće sobe'),
    'living-socket-1': ('F15', 'utičnica uz vrata hodnika, južni zid'), 'living-socket-4': ('F15', 'utičnica iza TV elementa, sjeverni zid'),
    'living-socket-6': ('F15', 'utičnica ispod prekidača, istočni zid'), 'living-socket-7': ('F14', 'utičnica iznad radne ploče, zapadni zid kuhinje'),
    'kid-socket-2': ('F16', 'utičnica, sjeverni zid dječje sobe'), 'kid-socket-1': ('F16', 'utičnica uz vrata, zapadni zid dječje sobe'),
    'kid-socket-3': ('F16', 'dvostruka utičnica ispod stola, istočni zid dječje sobe'),
    'guest-socket-3': ('F16', 'utičnica, zapadni zid gostinjske sobe (sjeverni kraj)'), 'guest-socket-1': ('F16', 'dvostruka utičnica ispod stola, istočni zid gostinjske sobe'),
    'guest-socket-2': ('F16', 'utičnica uz vrata gostinjske sobe (zapadno od vrata)'), 'laundry-socket-1': ('F18', 'utičnica perilice/sušilice, sjeverni zid praonice (zapadna)'), 'laundry-socket-2': ('F18', 'utičnica perilice/sušilice, sjeverni zid praonice'),
    'hall-socket-1': ('F17', 'nova dvostruka utičnica hodnika (iz bedroom-socket-3)')}
SOCK = {k: POS[k] + v for k, v in CIRC.items()}   # code: (x, y, height, circuit, description)
# 24 V sources for the picture lights (Zel 2026-12-01): a flush box with the power supply and a Shelly Plus RGBW PM, or the TV shelf
V24 = {'living-picture-light-2 (kutija 24 V)': 'kutija uz living-socket-6', 'living-picture-light-3 (kutija 24 V)': 'kutija uz living-socket-1',
       'hall-picture-light-1 (kutija 24 V)': 'kutija uz hall-socket-1', 'living-led-strip-1': 'napajanje i Shelly iza TV police'}
FEED = dict(SOCK, **{k: POS[k] + ('24 V', v) for k, v in V24.items()})

# ---- the points ---------------------------------------------------------------------------------------------------------------
# code, old label (v25 and earlier), room part (for the wall references), type, wall (GK/AB/?), feed (socket code or circuit text),
# control, status (ok/wait/exist), note. Control: "otvorena točka N" = item N in OPEN-DECISIONS.md (same numbers in 05-works/smart-home.md).
SRC_POINTS = [
    ('bedroom-wall-light-1', '1', 'bedroom', 'izvod za zidnu svjetiljku (gore/dolje, 2× GU10)', 'GK', 'bedroom-socket-4', 'modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu', 'ok', 'sjeverno od vrata kupaonice uz spavaću sobu; kabel u šupljini GK zida, iznad vrata kupaonice, od utičnice iza ormara'),
    ('bedroom-wall-light-2', '2', 'bedroom', 'izvod za zidnu svjetiljku (uz krevet, Philips Wyatt: šipka 24 cm, 2 × GU10, jedna glava gore, jedna dolje)', 'GK', 'bedroom-socket-1', 'modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu; tipkalo bedroom-button-1', 'ok', 'sjeverna strana kreveta, ravno iznad utičnice'),
    ('bedroom-wall-light-3', '3', 'bedroom', 'izvod za zidnu svjetiljku (uz krevet, Philips Wyatt: šipka 24 cm, 2 × GU10, jedna glava gore, jedna dolje)', 'GK', 'bedroom-socket-2', 'modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu; tipkalo bedroom-button-2', 'ok', 'južna strana kreveta, ravno iznad utičnice'),
    ('bedroom-led-strip-1', '20', 'bedroom', 'napajanje LED trake i mjesto za driver (traka 160 cm na vrhu ormara, iza ruba)', '?', 'bedroom-socket-4', 'pametni LED driver (Wi-Fi/Matter)', 'ok', 'iznad ormara (vrh ormara 236); izvod skriven iza ruba'),
    ('living-picture-light-1', '5', 'living', 'izvod 24 V za svjetiljku za sliku Paulmann Xana 35 (nosač oko 25 cm), iznad slike bicikla', 'AB', 'living-led-strip-1', 'Shelly Plus RGBW PM iza TV police (izlaz 3)', 'wait', 'kabel 24 V od mjesta za napajanje iza TV police (living-led-strip-1); trasa na licu mjesta (smije kroz kutiju rolete, kabel pričvrstiti dalje od rolete); visina ovisi o stvarnoj veličini slike'),
    ('living-led-strip-1', '7a', 'living', 'mjesto za napajanje 24 V 60 W i Shelly Plus RGBW PM iza ruba TV police: LED traka, LED točke living-shelf-light-1 i -2 ispod police, kabel 24 V do living-picture-light-1', 'AB', 'living-socket-4', 'Shelly Plus RGBW PM (izlaz 1 traka, 2 LED točke, 3 living-picture-light-1)', 'ok', 'točna visina prema polici (vrh police 189); izvod skriven iza ruba police'),
    ('living-picture-light-2', '8', 'living', 'izvod 24 V za 2 svjetiljke za sliku Paulmann Xana jedna do druge (70 cm, nosači oko 25 cm)', 'AB', 'living-picture-light-2 (kutija 24 V)', 'Shelly Plus RGBW PM u kutiji 24 V', 'wait', 'slika još nije odabrana; od izvoda tanki kanal na zidu do oba nosača (±18 cm)'),
    ('living-picture-light-2 (kutija 24 V)', '–', 'living', 'podžbukna kutija s bijelim poklopcem oko 16×10×7 cm: napajanje 24 V 20 W (Mean Well LPV-20-24) + Shelly Plus RGBW PM', 'AB', 'living-socket-6', 'Shelly Plus RGBW PM (Wi-Fi)', 'wait', 'desno (južno) od utičnice, ista visina; iz kutije kabel 24 V (2 × 1,5 mm²) do living-picture-light-2'),
    ('living-picture-light-3', '9', 'living', 'izvod 24 V za 2 svjetiljke za sliku Paulmann Xana jedna do druge (70 cm); kratki kanal na zidu od izvoda do oba nosača', 'GK', 'living-picture-light-3 (kutija 24 V)', 'Shelly Plus RGBW PM u kutiji 24 V', 'wait', 'izvod u gips-kartonu, 17 cm zapadno od spoja s betonom (istočni nosač je na betonu, zato kanal); visina ovisi o stvarnoj veličini slike'),
    ('living-picture-light-3 (kutija 24 V)', '–', 'living', 'podžbukna kutija s bijelim poklopcem oko 16×10×7 cm: napajanje 24 V 20 W (Mean Well LPV-20-24) + Shelly Plus RGBW PM', 'GK', 'living-socket-1', 'Shelly Plus RGBW PM (Wi-Fi)', 'wait', 'istočno od utičnice (prema slici), ista visina; kabel 24 V kroz šupljinu GK zida do living-picture-light-3'),
    ('living-led-strip-2', 'K', 'living', 'napajanje LED letvi ispod gornjih kuhinjskih elemenata i mjesto za driver', 'GK', 'living-socket-7', 'pametni LED driver', 'ok', 'unutar gornjeg elementa (dno elementa 150), ravno iznad utičnice'),
    ('living-switch-1', 'DA', 'living', '2 para tipki gore/dolje (Shelly Wall Switch 2): dnevni boravak + hodnik, terasa; modul Shelly i4 Gen4; kutiju povećati', 'GK', 'F1 rasvjeta', 'grupa dnevni boravak/hodnik i grupa terasa (izlazi premošteni, stalni napon; otvorena točka 6)', 'ok', 'postojeća kutija uz vrata hodnika (VIMAR Neve Up, 4 modula) je premala za modul: zamijeniti većom kutijom za gips-karton; plava žica vidljiva (IMG_2540), nulvodič provjeriti ispitivačem'),
    ('living-display-1', '–', 'living', 'NOVA kutija u zidu za zaslon Shelly Wall Display X2i (178 mm širok, 87 mm visok, dubina s napajanjem 36 mm)', 'GK', 'living-socket-1', 'Shelly Wall Display X2i (Wi-Fi), faza i nula', 'wait', 'istočno od stupca portafon / termostat / prekidač / utičnica; kutija za prekidač, vrstu provjeriti u uputama uređaja prije bušenja; 230 V iz utičnice living-socket-1 ispod, kroz šupljinu GK zida (mimo kutije 24 V)'),
    ('living-socket-1', '–', 'living', 'zamjena: jednostruka utičnica → dvostruka (2 univerzalne utičnice, VIMAR Neve Up, kutija 4 modula)', 'GK', 'F15 utičnice dnevnog boravka', 'bez prekidača (noćno svjetlo IKEA MÖRKRÄDD sa senzorom svjetla)', 'ok', 'postojeća utičnica ispod portafona (IMG_2537); proširiti kutiju u gips-kartonu; ista utičnica napaja i kutiju 24 V za living-picture-light-3'),
    ('hall-switch-2', 'MS', 'niche', 'DVA prekidača: "sve ugasi" (Shelly Wall Switch 1) + tipke gore/dolje grupe dnevni boravak/hodnik (Shelly Wall Switch 2); modul Shelly i4 Gen4', '?', 'F2 rasvjeta', 'tipka šalje "sve ugasi" u Home Assistant; krug premostiti (otvorena točka 7)', 'exist', 'postojeća kutija uz ulazna vrata, strana kvake (izmjenični prekidač hodnika; ispod nje je utičnica hall-socket-2); mora primiti dva prekidača'),
    ('hall-switch-3', '–', 'hall', 'tipke gore/dolje kupaonice (Shelly Wall Switch 2) + tipka ventilatora (Shelly Wall Switch 1); modul Shelly i4 Gen4 ili Shelly 2PM Gen4 (prema tome gdje su žice svjetiljki; drugi je u bath-switch-1)', '?', 'F3 rasvjeta kupaonica (provjeriti)', 'grupa kupaonica; ventilator', 'exist', 'postojeći prekidač svjetla kupaonice (2 tipke, druga je vjerojatno ventilator – provjeriti), izvan kupaonice, ispod razdjelnika'),
    ('hall-switch-1', 'HB', 'hall', 'tipke gore/dolje grupe dnevni boravak/hodnik (Shelly Wall Switch 2) + Shelly Dimmer Gen4 za spotove (drugo mjesto izmjeničnog prekidača)', '?', 'F2 rasvjeta', 'stropni spotovi hodnika i hodnika prema sobama', 'exist', 'postojeća kutija istočno od vrata spavaće sobe'),
    ('hall-picture-light-1', '18', 'hall', 'izvod 24 V za svjetiljku za sliku Paulmann Xana 35 (nosač oko 25 cm)', 'GK', 'hall-picture-light-1 (kutija 24 V)', 'Shelly Plus RGBW PM u kutiji 24 V', 'wait', 'slika još nije odabrana; kabel 24 V kroz šupljinu GK zida; iza zida je instalacijsko okno'),
    ('hall-picture-light-1 (kutija 24 V)', '–', 'hall', 'podžbukna kutija s bijelim poklopcem oko 16×10×7 cm: napajanje 24 V 20 W (Mean Well LPV-20-24) + Shelly Plus RGBW PM', 'GK', 'hall-socket-1', 'Shelly Plus RGBW PM (Wi-Fi)', 'wait', 'zapadno od nove utičnice hall-socket-1 (prema slici), ista visina'),
    ('hall-socket-1', '–', 'hall', 'nova dvostruka utičnica (2 univerzalne utičnice, VIMAR Neve Up) za noćno svjetlo', 'GK', 'bedroom-socket-3', 'bez prekidača (noćno svjetlo IKEA MÖRKRÄDD sa senzorom svjetla)', 'ok', 'jedina druga utičnica hodnika je uz ulazna vrata (hall-socket-2); sjeverni zid na T-spoju, nasuprot hodnika prema sobama, ispod slike; kabel kroz šupljinu GK zida (IMG_2538) od utičnice u spavaćoj sobi; iza zida je instalacijsko okno; napaja i kutiju 24 V za hall-picture-light-1'),
    ('hall-led-strip-1', '19', 'niche', 'napajanje LED trake (140 cm) i driver u gornjem ormariću', '?', 'bedroom-socket-4', 'pametni LED driver', 'ok', 'unutar gornjeg ormarića (190 – strop); utičnica u spavaćoj sobi iza ormara – trasu provjeriti na licu mjesta'),
    ('corridor-led-strip-1', '11', 'cniche', 'napajanje LED profila (5 × 58 cm) i mjesto za driver 24 V', '?', 'guest-socket-2', 'pametni LED driver', 'ok', 'na vrhu niše, iznad gornje police; od utičnice u gostinjskoj sobi uz vrata, kroz zid na kraju hodnika (61 cm)'),
    ('laundry-wall-light-1', '10', 'laundry', 'izvod za zidnu svjetiljku (gore/dolje, 2× GU10)', 'GK', 'kid-socket-2', 'modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu; vlastite tipke laundry-switch-1', 'ok', 'utičnica dječje sobe je s druge strane GK zida'),
    ('laundry-switch-1', 'S10', 'laundry', 'tipke gore/dolje praonice (Shelly Wall Switch 2) + Shelly Dimmer Gen4 za spotove', '?', 'F1 rasvjeta', 'stropna svjetla praonice', 'exist', 'umjesto postojećeg prekidača'),
    ('laundry-hub-1', 'HUB', 'laundry', 'utičnica + mrežna utičnica RJ45 za Home Assistant Green (kabel CAT6 od HD ormara u hodniku)', 'GK', 'laundry-socket-1', '–', 'wait', 'prijedlog: iznad police nad strojevima; Zel potvrđuje točno mjesto i krug (F18 je krug perilice)'),
    ('laundry-cable-end-1', 'T', 'laundry', 'napajanje svjetla u ormaru (uključuje se otvaranjem vrata)', 'GK', 'laundry-socket-2', 'senzor vrata u svjetiljci', 'wait', 'točno mjesto prema stolaru; krug F18 je krug perilice (malo opterećenje, dopušteno)'),
    ('kid-wall-light-1', '15', 'kid', 'izvod za zidnu svjetiljku (za čitanje, zasjenjena)', '?', 'kid-socket-1', 'modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu', 'ok', 'iznad uzglavlja; kabel vodoravno u zoni 15–45 cm iznad poda od utičnice uz vrata'),
    ('kid-wall-light-2', '16', 'kid', 'izvod za zidnu svjetiljku (gore/dolje, 2× GU10)', 'AB', 'kid-socket-3', 'modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu', 'ok', 'lijevo (sjeverno) od stola, iznad prekidača rolete'),
    ('kid-wall-light-3', '17', 'kid', 'izvod za zidnu svjetiljku (gore/dolje, 2× GU10)', 'AB', 'kid-socket-3', 'modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu', 'ok', 'desno (južno) od stola; ravno iznad dvostruke utičnice'),
    ('kid-led-strip-1', '21', 'kid', 'napajanje LED trake i mjesto za driver (traka 150 cm na vrhu ormara, iza ruba)', 'GK', 'kid-socket-2', 'pametni LED driver', 'ok', 'iznad ormara (vrh ormara 236)'),
    ('kid-switch-1', 'DC', 'kid', 'tipke gore/dolje (Shelly Wall Switch 2) + modul Shelly i4 Gen4 (dječja soba)', '?', 'F2 rasvjeta', 'stropna svjetla dječje sobe (otvorena točka 6)', 'exist', 'postojeća kutija uz vrata'),
    ('guest-wall-light-1', '12', 'guest', 'izvod za zidnu svjetiljku (za čitanje, zasjenjena)', 'AB', 'guest-socket-3', 'modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu', 'ok', 'iznad kauča, točno nasuprot svjetiljke guest-wall-light-2'),
    ('guest-wall-light-2', '13', 'guestE', 'izvod za zidnu svjetiljku (gore/dolje, 2× GU10)', '?', 'guest-socket-1', 'modul za prigušivanje (Shelly Dimmer Gen4) uz svjetiljku ili utičnicu', 'ok', 'na sredini između otvorenog krila vrata i stola; stara točka 14 je ukinuta'),
    ('guest-switch-2', 'DD', 'guestd', 'tipke gore/dolje (Shelly Wall Switch 2) + modul Shelly i4 Gen4 (gostinjska soba)', '?', 'F2 rasvjeta', 'stropno svjetlo gostinjske sobe (otvorena točka 6)', 'exist', 'postojeća kutija uz vrata'),
    ('bedroom-button-1', 'TB1', 'bedroom', 'PAR tipki gore/dolje uz krevet (Shelly Wall Switch 2; žice do modula svjetiljke bedroom-wall-light-2)', 'GK', '–', 'oba ulaza modula svoje svjetiljke (Shelly Dimmer Gen4): dolje 1× svoja svjetiljka, 2× cijela soba', 'exist', 'u postojećoj kutiji bedroom-socket-1 (tipka + utičnica, IMG_2467)'),
    ('bedroom-button-2', 'TB2', 'bedroom', 'PAR tipki gore/dolje uz krevet (Shelly Wall Switch 2; žice do modula svjetiljke bedroom-wall-light-3)', 'GK', '–', 'oba ulaza modula svoje svjetiljke (Shelly Dimmer Gen4): dolje 1× svoja svjetiljka, 2× cijela soba', 'exist', 'u postojećoj kutiji bedroom-socket-2; na slici IMG_2467 u njoj je samo utičnica: provjeriti širinu kutije'),
    ('bedroom-switch-2', 'DB', 'bedroom', 'tipke gore/dolje (Shelly Wall Switch 2) + modul Shelly i4 Gen4 (spavaća soba)', '?', 'F2 rasvjeta', 'stropno svjetlo spavaće sobe (otvorena točka 6)', 'exist', 'postojeća kutija uz vrata'),
    ('bedroom-switch-3', 'KU1', 'bedroom', 'tipke gore/dolje kupaonice uz spavaću sobu (Shelly Wall Switch 2) + Shelly 2PM Gen4 (strop + ogledala)', 'GK', 'F3 rasvjeta kupaonica', 'modul uključuje obične svjetiljke', 'exist', 'postojeći prekidač južno od vrata kupaonice uz spavaću sobu'),
    ('bedroom-bath-mirror-light-1', 'M1', 'bedroom-bath', 'postojeći izvod za ogledalo sa svjetlom – bez radova', 'GK', 'F3 rasvjeta kupaonica', 'preko bedroom-switch-3', 'exist', 'zapadno ogledalo 70×70 ga pokriva; driver iza ogledala'),
    ('bedroom-bath-mirror-light-2', 'M1b', 'bedroom-bath', 'izvod za istočno ogledalo 70×70 (svjetlosni rub)', 'GK', 'F3 rasvjeta kupaonica', 'preko bedroom-switch-3', 'wait', 'kabel od bedroom-bath-mirror-light-1 – kroz pločice ili drukčije (otvorena točka 14)'),
    ('bedroom-bath-switch-1', '–', 'bedroom-bath', 'tipke gore/dolje (Shelly Wall Switch 2) + tipka ventilatora (Shelly Wall Switch 1); moduli Shelly i4 Gen4 i Shelly 1PM Mini Gen4 za ventilator (ovdje ili uz ventilator)', '?', 'F3 rasvjeta kupaonica', 'grupa kupaonica uz spavaću sobu; ventilator', 'exist', 'postojeći prekidač iznutra uz vrata; drugi prekidač u kutiji je ventilator (Zel)'),
    ('bath-switch-1', 'KU2', 'bath', 'tipke gore/dolje kupaonice (Shelly Wall Switch 2) + Shelly 2PM Gen4 (strop + ogledalo bath-mirror-light-1); ostaje uz umivaonik', '?', 'F3 rasvjeta kupaonica', 'modul uključuje obične svjetiljke', 'exist', 'postojeći prekidač sjeverno od umivaonika'),
    ('bath-mirror-light-1', 'M2', 'bath', 'izvod za ogledalo sa svjetlosnim rubom (driver iza ogledala)', '?', 'F3 rasvjeta kupaonica', 'preko bath-switch-1', 'ok', 'ogledalo 70×70 ga pokriva; provjeriti postoji li već izvod (el. projekt)'),
    ('living-switch-3', 'R1', 'living', 'tipke rolete (Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru (bez novih motora)', '?', 'F1 rasvjeta', 'roleta (gore/dolje/stop)', 'exist', 'postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta'),
    ('living-switch-4', 'R2', 'living', 'tipke rolete (Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru (bez novih motora)', '?', 'F1 rasvjeta', 'roleta (gore/dolje/stop)', 'exist', 'postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta'),
    ('living-switch-2', 'R3', 'living', 'tipke rolete + 2. par tipki za terasu (2 × Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru + Shelly i4 Gen4', '?', 'F1 rasvjeta', 'roleta (gore/dolje/stop); grupa terasa', 'exist', 'postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta'),
    ('bedroom-switch-1', 'R4', 'bedroom', 'tipke rolete + 2. par tipki za balkon (2 × Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru + Shelly i4 Gen4; svjetiljka balkona: Shelly 1PM Mini Gen4 ovdje ako joj dovod prolazi kroz kutiju', '?', 'F2 rasvjeta', 'roleta (gore/dolje/stop); grupa balkon (balcony-wall-light-1)', 'exist', 'postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta'),
    ('kid-switch-2', 'R5', 'kid', 'tipke rolete (Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru (bez novih motora)', '?', 'F2 rasvjeta', 'roleta (gore/dolje/stop)', 'exist', 'postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta'),
    ('kid-switch-3', 'R6', 'kid', 'tipke rolete (Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru (bez novih motora)', '?', 'F2 rasvjeta', 'roleta (gore/dolje/stop)', 'exist', 'postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta'),
    ('guest-switch-1', 'R7', 'guest', 'tipke rolete (Shelly Wall Switch 2) + Shelly 2PM Gen4 po motoru (bez novih motora)', '?', 'F2 rasvjeta', 'roleta (gore/dolje/stop)', 'exist', 'postojeći prekidač rolete prema el. projektu; provjeriti na licu mjesta'),
]
def side_of(room, x, y):
    _, x0, y0, x1, y1 = ROOMS[room]
    return min((abs(y - y0), 'N'), (abs(y - y1), 'S'), (abs(x - x0), 'W'), (abs(x - x1), 'E'))[1]
POINTS = []   # (code, room, side, pos along the wall, height, type, wall, feed, control, status, note, old label)
for c, old, room, typ, mat, fd, ctl, st, note in SRC_POINTS:
    x, y, h = POS[c]; sd = side_of(room, x, y)
    POINTS.append((c, room, sd, x if sd in 'NS' else y, h, typ, mat, fd, ctl, st, note, old))
ORDER = ['living', 'hall', 'niche', 'cniche', 'corridor', 'bedroom', 'bedroom-bath', 'bath', 'laundry', 'kid', 'guest', 'guestd', 'guestE']
JOINTS = {('living', 'S'): [(float(JOINT.get('x')), 'spoj: zapadno gips-karton | istočno beton')]}
MAT = {'GK': ('gips-karton', '#1f6fd1'), 'AB': ('beton', '#d12a1f'), '?': ('provjeriti', '#8a3fd1')}
def xy(p):
    ax, c, a, b = wall_line(p[1], p[2]); return (p[3], c) if ax == 'y' else (c, p[3])
def feed(p): return FEED.get(p[7])
def circuit(p):
    s = feed(p)
    if s and s[3] == '24 V': return f'24 V – {s[4]}' + (' (living-led-strip-1)' if p[7] == 'living-led-strip-1' else '')
    return f'{s[3]} – {s[4]} ({p[7]})' if s else p[7]
def routed(p): return feed(p) is not None and p[9] != 'exist'
def is_box(code): return re.search(r'-(switch|button|hub|display)-', code) is not None or 'kutija' in code

# ---- Markdown + HTML list ----------------------------------------------------------------------------------------------------------
def status(p): return {'ok': '**BUŠITI**', 'wait': '**NE BUŠITI – čeka potvrdu**', 'exist': 'POSTOJEĆE (bez bušenja)'}[p[9]]
groups = {}
for p in POINTS: groups.setdefault(ROOMS[p[1]][0], []).append(p)
md = [f'# Popis izvoda – rasvjeta i pametna kuća, {VTXT}', '',
      f'**{VTXT}** zamjenjuje sve ranije popise (zadnji: v{VER - 1}). Promjene: {CHANGES}.', '',
      '**Oznake:** svaka točka ima oznaku prostorija-što-broj, npr. `kid-wall-light-2` = dječja soba (kid), zidna svjetiljka (wall light), druga. Prostorije: living = dnevni boravak, hall = hodnik, corridor = hodnik prema sobama, bedroom = spavaća soba, bedroom-bath = kupaonica uz spavaću sobu, bath = kupaonica, laundry = praonica, kid = dječja soba, guest = gostinjska soba. Broj se nikad ne mijenja; ukinuta točka ostaje u tablici kao ukinuta. Strana zida je uvijek napisana riječima (sjeverni, južni, istočni, zapadni zid).', '',
      'Stan Hrnetička. Novi izvodi za zidnu i skrivenu rasvjetu, kutije za module pametne kuće (tipke scena, glavni prekidač, rolete), '
      'tipkala uz krevete i mjesto za Home Assistant Green. Strane svijeta prema tlocrtu (gore = sjever). Mjere u cm; visina = sredina '
      'izvoda od gotovog poda; udaljenost = vodoravno po zidu od najbližeg kuta sobe ili ruba otvora. Tolerancija ±5 cm dok se ne provjeri na licu mjesta.', '',
      '**Napajanje (v24):** nove zidne svjetiljke napajaju se iz **najbliže postojeće utičnice** (njen strujni krug), ne iz razdjelnika: '
      '**bez novih kabela od razdjelnika i bez štemanja betonskog stropa.** Krugovi prema el. projektu (Mapa III, str. 56 i 62, razdjelnik +RS2): '
      'F1 rasvjeta dnevni boravak i kuhinja, F2 rasvjeta hodnik i sobe, F3 rasvjeta kupaonica, F14 utičnice radne ploče, F15 utičnice dnevnog boravka, '
      'F16 i F17 utičnice soba, F18 perilica rublja. **Svaki krug provjeriti ispitivačem prije spajanja.**', '',
      '**Prije bušenja provjeriti trasu detektorom kabela.** Trase u nacrtu su prijedlog.', '',
      'Shema s trasama i pogledima zidova: u istom PDF-u (`Hrneticka-elektricar.pdf`), iza popisa. Plavo = gips-karton (kabel kroz šupljinu zida), '
      'crveno = beton/zid (štemanje od utičnice), ljubičasto = materijal zida treba provjeriti.', '']
for name, ps in groups.items():
    md += [f'## {name}', '', '| status | oznaka | stara br. | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |', '|---|---|---|---|---|---|---|---|---|---|---|']
    for p in ps:
        d, t = reference(p[1], p[2], p[3])
        md.append(f'| {status(p)} | **{p[0]}** | {p[11]} | {SIDE[p[2]]} | {d} {t} | {p[4]} | {p[5]} | {MAT[p[6]][0]} | {circuit(p)} | {p[8]} | {p[10]} |')
    md.append('')
nwait = sum(p[9] == 'wait' for p in POINTS)
md += ['## Pametna kuća: moduli, tipke i glavni prekidač', '',
       '- **Sva svjetla su pametna** (Matter ili Wi-Fi). Upravlja ih **Home Assistant Green** u praonici (laundry-hub-1; točno mjesto čeka potvrdu). Prednost imaju Matter i Wi-Fi, Zigbee je samo rezerva.',
       '- **Pametna svjetla trebaju stalni napon:** prekidač ne smije prekidati njihov krug i ispred njih ne smije biti dimer. Modul iza tipke tada samo javlja pritiske '
       '(odvojeni način rada), a izlaz modula ostaje stalno uključen ili premošten. Modul koji uključuje obično svjetlo (npr. kupaonice: bedroom-switch-3, bath-switch-1) radi kao relej.',
       '- **Tipke scena po grupi soba (Zel, 2026-12-01):** uz vrata svake grupe jedan par tipki: gore = sljedeća jača scena, dolje = sljedeća slabija, pa ugasi; držanje = prigušivanje. '
       'Grupe: dnevni boravak + hodnik (4 koraka), spavaća soba, kupaonica uz spavaću sobu, kupaonica, praonica, dječja soba, gostinjska soba (po 2 koraka), terasa, balkon. '
       'Postojeće kutije prekidača (status POSTOJEĆE) dobivaju tipke i module. Opis za konzultante pametne kuće: smart-home-brief.md (engleski).',
       '- **Redoslijed rješenja za tipke:** 1. Shelly modul iza postojeće tipke ako je kutija dovoljno duboka; 2. ako je kutija 40 mm: Shelly Mini (29×34×16 mm) ili drugi modul te dubine; '
       '3. ako ni to ne stane: bežični daljinski na **jednu AA bateriju** (ne CR2032). **Dubina izmjerena u dnevnom boravku: oko 50–80 mm**, dakle rješenje 1; kutiju living-switch-1 povećati. Pri otvaranju provjeriti jednu kutiju po sobi.',
       '- **Tipke su Shelly Wall Switch 2 (par gore/dolje) i Shelly Wall Switch 1 (jedna tipka)** (Zel, 2026-12-01), s modulom Shelly iza. Postojeće kutije su talijanske pravokutne (VIMAR Neve Up, IMG_2541): provjeriti stanu li Shelly tipke (adapter ili okvir). Dvostruke utičnice ostaju VIMAR Neve Up.',
       '- **Nulvodič u SVIM kutijama prekidača** (odluka 2026-12-01): svi zidni prekidači postaju tipke sa Shelly modulom, zato **svaka kutija prekidača mora imati nulvodič** (plavi 1,5 mm²). Faza i nula modula moraju biti iz istog strujnog kruga (inače može izbaciti FID sklopka). (a) Kutije gdje modul samo čita tipke (Shelly i4): fazu i nulu uzeti iz utičnice ispod: living-switch-1 (living-socket-1, ravno ispod), bedroom-switch-2 (bedroom-socket-3, ravno ispod), kid-switch-1 (kid-socket-1, ravno ispod), guest-switch-2 (guest-socket-2, ravno ispod), hall-switch-2 (hall-socket-2, ravno ispod). (b) Kutije gdje modul uključuje svjetla ili rolete: nulu uzeti iz istog kruga (razvodna kutija, izvod svjetiljke ili izvod rolete), ne iz utičnice: bedroom-switch-3, bath-switch-1 i hall-switch-3 (rasvjeta kupaonica), hall-switch-1 i laundry-switch-1 (Shelly Dimmer Gen4 za spotove), rolete living-switch-2, -3, -4, bedroom-switch-1, kid-switch-2, -3, guest-switch-1. bedroom-bath-switch-1 (tipke scena + ventilator) i ventilator kupaonice: nula iz kruga F3. living-switch-2 i bedroom-switch-1 imaju i Shelly i4 za terasu / balkon: faza i nula iz istog kruga kao modul rolete. living-display-1: faza i nula iz living-socket-1.',
       '- **Glavni prekidač hall-switch-2** (hodnik, izlaz; Zel, 2026-12-01): dva prekidača na tom mjestu: "sve ugasi" (gasi sva svjetla, ogledala, klimu, TV i ostale uređaje u Home Assistantu) i par gore/dolje za dnevni boravak/hodnik. Ako postojeći prekidač prekida krug rasvjete, '
       'pametna stropna svjetla gube napajanje; zato ga premostiti (otvorena točka 7, provjeriti na licu mjesta).',
       '- **Tipkala uz krevete:** u spavaćoj sobi par tipki gore/dolje (bedroom-button-1, -2; u postojećim kutijama utičnica, dvije žice do oba ulaza modula svoje svjetiljke); u dječjoj i gostinjskoj sobi nema tipki uz krevet (ukinute, Zel 2026-12-02). Žarulje su obične, a svaka svjetiljka ima svoj modul (odlučeno).',
       '- **Rolete** (postojeći prekidači roleta, u stupcu upravljanje piše "roleta"; plus praonica prema el. projektu): električne rolete postaju pametne: Shelly 2PM Gen4 iza tipke, jedan po motoru, bez novih motora (odluka 2026-12-01). '
       'Prema el. projektu motori su na krugovima rasvjete F1 (dnevni boravak) i F2 (sobe).',
       '- **Uklopne utičnice za living-floor-lamp-1, living-floor-lamp-2 i living-table-lamp-1 više nisu potrebne:** podne lampe PILSKOTT su pametne i trebaju stalni napon (postojeće utičnice bez radova). bedroom-socket-5 je ukinuta (v31): podne lampe u spavaćoj sobi više nema.',
       '- **Ventilatori kupaonica** (Zel, 2026-12-01): pametni, Shelly 1PM Mini Gen4 po ventilatoru; gase se nekoliko minuta nakon izlaska iz kupaonice (senzor prisutnosti). U kupaonici uz spavaću sobu tipka u bedroom-bath-switch-1; u kupaonici vjerojatno druga tipka u hall-switch-3 (provjeriti).',
       '- **Ormari:** svjetlo u ormaru spavaće sobe napaja se iz postojeće dvostruke utičnice iza ormara (bez novog izvoda); u praonici izvod laundry-cable-end-1 prema stolaru.',
       '- **Noćna svjetla:** IKEA MÖRKRÄDD (utične, sa senzorom svjetla) u dvostrukim utičnicama living-socket-1 i hall-socket-1; bez prekidača.',
       '- **Viseća lampa nad stolom** (living-pendant-1, postojeći stropni izvod) je IKEA PILSKOTT, pametna: stropni izvod treba stalni napon.', '',
       '## Rasvjetna tijela', '',
       '- **CRI (Ra) ≥ 90** za sve (svjetiljke za slike Paulmann Xana: > 90).',
       '- **Svjetiljke za slike: Paulmann Xana, 24 V** (living-picture-light-1, -2, -3, hall-picture-light-1). Lanac: utičnica 230 V → napajanje 24 V → Shelly Plus RGBW PM (prigušuje 24 V) → tanki kabel 24 V u zidu → svjetiljka. '
       'Napajanje i Shelly su u podžbukoj kutiji s bijelim poklopcem uz utičnicu ("kutija 24 V", oko 16×10×7 cm); za living-picture-light-1 iza TV police, zajedno s LED trakom (living-led-strip-1). '
       'Kabel 24 V: 2 × 1,5 mm² s izolacijom za 230 V (smije ići kroz kutiju rolete, dalje od rolete). Dvije svjetiljke nad istom slikom dijele jedan kabel. Kako kabel izlazi iza nosača svjetiljke, provjeriti na uzorku.',
       '- **Ambijent 2700 K**; stropna svjetla mogu biti 3000 K.',
       '- Žarulje GU10 u zidnim svjetiljkama: IKEA LEDARE 345 lm, 2700 K, 36° (i iznad stolova u dječjoj i gostinjskoj sobi), obične prigušive žarulje; svaka zidna svjetiljka ima svoj modul za prigušivanje Shelly Dimmer Gen4 (u kutiji uz svjetiljku ili iza utičnice koja je napaja).',
       '- LED trake i profili: pametni driveri (Wi-Fi/Matter), napajanje iz utičnice; living-led-strip-1 na Shelly Plus RGBW PM iza TV police.', '',
       f'## Ne bušiti još ({nwait})', '',
       '- living-picture-light-1, living-picture-light-3: potvrditi stvarnu veličinu slika (bicikl, Canadair).', '- living-picture-light-2, hall-picture-light-1: slike još nisu odabrane.', '- Kutije 24 V čekaju zajedno sa svojom svjetiljkom.',
       '- living-display-1: potvrditi vrstu i dubinu kutije za Shelly Wall Display X2i.', '- laundry-cable-end-1: mjesto prema stolaru.', '- laundry-hub-1: Home Assistant Green ide u praonicu; točno mjesto i krug još potvrditi.',
       '- bedroom-bath-mirror-light-2: kako dovesti kabel (otvorena točka 14).', '',
       '## Materijal zidova', '',
       'Iz arhitektonskog nacrta 1:50: šrafirani zidovi su AB (pročelja, zid prema susjednom stanu u gostinjskoj sobi); zidovi s oznakom GK10/GK12 su gips-karton '
       '(spavaća soba – kuhinja, spavaća soba – hodnik (IMG_2538), praonica – hodnik, praonica – dječja soba, zapadni dio južnog zida dnevnog boravka). '
       'Ostale pregrade (10 cm, bez oznake) označene su **provjeriti**.', '']
md += ['## Stare oznake → nove', '', 'Za stare popise (v22–v25). Ista mjesta, nove oznake.', '', '| stara br. | nova oznaka |', '|---|---|']
md += [f'| {p[11]} | {p[0]} |' for p in sorted(POINTS, key=lambda p: (len(p[11]), p[11])) if p[11] != '–']
md += ['| 6, 7 (LED točke ispod police) | living-shelf-light-1, living-shelf-light-2 |', '| D (viseća lampa) | living-pendant-1 |', '| L1, L2, L3 (lampe) | living-floor-lamp-1, living-floor-lamp-2, living-table-lamp-1 |', '| 14 | ukinuta (v25) |', '| L4 | bedroom-socket-5: ukinuta (v31, podna lampa u spavaćoj sobi uklonjena) |', '']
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
ASB = [(float(e.get('x')), float(e.get('y'))) for e in root.iter('pieceOfFurniture') if ' – as built:' in e.get('name', '') or e.get('name', '').startswith('As built:')]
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
    shape = 's' if is_box(p[0]) else 'o'
    ax.plot(x, y, shape, ms=11, mfc=fc, mec=col, mew=2)
    o = p[11]
    off = (-60, -14) if o.startswith('T') and o != 'T' else ((8, -14) if o in ('K', '3', '15') else
          ((-70, 4) if o in ('13', 'R1', 'R5', 'HB') else (6, 6)))
    off = {'bedroom-bath-mirror-light-1': (-4, -16), 'living-switch-2': (6, -14), 'living-picture-light-3': (-40, 8),
           'laundry-cable-end-1': (-30, 8), 'laundry-hub-1': (-40, 14)}.get(p[0], off)
    ax.annotate(p[0], (x, y), xytext=off, textcoords='offset points', fontsize=5.5, weight='bold', color='#111')
ax.set_xlim(20, 1490); ax.set_ylim(1380, 280); ax.set_aspect('equal'); ax.axis('off')
ax.plot([40, 140], [1370, 1370], color='k', lw=2); ax.text(90, 1362, '1 m', ha='center', fontsize=8)
ax.annotate('S', xy=(1440, 300), xytext=(1440, 360), ha='center', fontsize=12, weight='bold', arrowprops=dict(arrowstyle='-|>', color='k'))
lg = fig_plan.add_axes([0.73, 0.06, 0.26, 0.88]); lg.axis('off')
txt = [(f'Hrnetička – izvodi za rasvjetu i pametnu kuću', 11, 'bold'), (VTXT, 9, 'normal'), ('', 6, 'normal'),
       ('Trasa u zidu (pogledi zidova na sljedećim stranicama):', 9, 'bold')]
y = 0.98
for t, s, w in txt: lg.text(0, y, t, fontsize=s, weight=w, va='top'); y -= 0.028 if s > 6 else 0.012
for k, (n, c) in MAT.items():
    lg.plot([0, 0.08], [y - 0.008] * 2, color=c, lw=3); lg.text(0.11, y, {'GK': 'gips-karton: kabel kroz šupljinu zida, jedna rupa na izvodu', 'AB': 'beton / zid: štemanje', '?': 'materijal zida provjeriti'}[k], fontsize=8, va='top'); y -= 0.03
for t in ['- - -  (zeleno) od najbliže postojeće utičnice (prijedlog);', '         bez novih kabela od razdjelnika, bez štemanja stropa',
          '⊥  (zeleno) utičnica koja napaja novi izvod (krug F14–F18)', '▪  postojeći prekidač / utičnica (s fotografija)',
          '●  novi izvod (boja = materijal zida)', '■  modul / tipke scena / tipkalo / glavni prekidač / kutija 24 V',
          '○ □  postojeće mjesto (zamijeniti tipku, ugraditi modul)', 'ružičasto: NE BUŠITI – čeka potvrdu', '',
          'Pravila: od utičnice vodoravno u zoni 15–45 cm iznad', 'poda, zatim okomito do izvoda; okomito uz kutove', 'i otvore u zoni 10–30 cm (DIN 18015-3).',
          'Prije bušenja provjeriti trasu detektorom kabela.', 'Strane svijeta prema tlocrtu (gore = sjever).', '']:
    lg.text(0, y, t, fontsize=8, va='top'); y -= 0.024
for p in POINTS:
    if y < 0.01: break
    lg.text(0, y, f'{p[0]:<28} {p[5][:40]}', fontsize=5.6, va='top', family='DejaVu Sans Mono'); y -= 0.0165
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
        if not (' – as built:' in e.get('name', '') or e.get('name', '').startswith('As built:')): continue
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
        bx = 'kutija' in p[0]   # 24 V box: label to the left and lower, clear of its socket's label
        if p[0] == 'living-display-1':   # label above and left, clear of living-switch-1
            ax.annotate(f'{p[0]}\n{d} {t.replace("od ", "")}\nh {p[4]}', (uu, p[4]), xytext=(-7, 0), textcoords='offset points', fontsize=6.5, va='top', ha='right'); continue
        ax.annotate(f'{p[0]}\n{d} {t.replace("od ", "")}\nh {p[4]}', (uu, p[4]), xytext=(-6, -8) if bx else (5, -4), textcoords='offset points', fontsize=6.5, va='top', ha='right' if bx else 'left')
    ax.set_xlim(-10, L + 10); ax.set_ylim(-10, CEIL + 12); ax.set_aspect('equal'); ax.axis('off')
    ends = {'N': ('Z', 'I'), 'S': ('I', 'Z'), 'E': ('S', 'J'), 'W': ('J', 'S')}[side]
    ax.text(0, CEIL + 4, ends[0], fontsize=7, color='#666'); ax.text(L, CEIL + 4, ends[1], fontsize=7, color='#666', ha='right')
    mats = {MAT[p[6]][0] for p in ps}
    ax.set_title(f'{ROOMS[room][0]} – {SIDE[side]} (pogled iz sobe, dužina {L:.0f}, visina {CEIL}) – {", ".join(sorted(mats))}', fontsize=7.5, loc='left')
keys = sorted(walls, key=lambda k: (ORDER.index(k[0]), 'NESW'.index(k[1])))
figs = []
for i in range(0, len(keys), 6):
    f, axs = plt.subplots(3, 2, figsize=(16.5, 11.7)); f.subplots_adjust(left=0.02, right=0.98, top=0.94, bottom=0.03, hspace=0.25, wspace=0.05)
    f.suptitle(f'Hrnetička – pogledi zidova s novim izvodima {VTXT}; trasa od utičnice (⊥); plavo gips-karton, crveno beton, ljubičasto provjeriti; mjere u cm od gotovog poda', fontsize=10, x=0.02, ha='left')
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
