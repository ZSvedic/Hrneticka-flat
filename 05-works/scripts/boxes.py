#!/usr/bin/env python3
# One-time file, converts the model (.sh3d) into front-view drawings of every switch, socket, USB-C and display box (PDF, Croatian or English), last modified by Fable 5.2 on 2026-12-04 16:35
"""Front view of every wall box: switch, socket, USB-C (presence sensor) and display (Zel, 2026-12-03).
Each card: the box (width in VIMAR modules of 22.5 mm, or a round box), the fronts on it (Shelly Wall Switch 70×70 mm), the
modules behind, the plate or frame, the height of the box centre above the floor and the distance to the nearest room corner or
door/window edge. Positions come from the model (as-built items "<code> – as built: …" and markers "<code>: outlet"), never
from here; this file only says what is in each box (table BOX).
Colour: green = fits; red = the fronts don't fit the box as known; orange "?" = box size or shape not known yet (site check,
OPEN-DECISIONS item 15). Box and plate outlines are approximate; the Shelly fronts are to scale (70×70 mm).
Usage (repo root): <venv>/bin/python 05-works/scripts/boxes.py 04-model/Hrneticka.sh3d hr|en <out.pdf> "<version text>"
Prints the codes marked "?" (the site checklist). Called by electrician.py (hr) and brief.py (en)."""
import sys, re, math, zipfile, textwrap, xml.etree.ElementTree as ET
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from matplotlib.backends.backend_pdf import PdfPages

SRC, LANG, OUT, VTXT = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
root = ET.fromstring(zipfile.ZipFile(SRC).read('Home.xml'))
MOD = 22.5   # VIMAR module width, mm
FRONT = 70   # Shelly Wall Switch front, mm

# ---- what is in each box. box: ('round',) Ø60 · ('rect', n modules) · ('oval', n) · ('?', n or None, text) ----------------------
# kind: shelly = Shelly fronts · vimar = VIMAR modules (sockets, bed buttons) · usb = new USB-C box · display
S2, S4, S1 = 'Wall Switch 2', 'Wall Switch 4', 'Wall Switch 1'
BOX = {
    'living-switch-1': ('shelly', ('oval', 4), [S2], 'i4 Gen4', '50–60', {'hr': 'kutiju ionako mijenjati (premala za modul)', 'en': 'box replaced anyway (too small for the module)'}),
    'living-switch-2': ('shelly', ('?', None), [S4, S2], '2 × 2PM Gen4 + i4 Gen4', '70', None),
    'living-switch-3': ('shelly', ('?', None), [S2], '2PM Gen4', '60', None),
    'living-switch-4': ('shelly', ('?', None), [S2], '2PM Gen4', None, None),
    'hall-switch-1': ('shelly', ('?', None), [S2], 'Dimmer Gen3', None, None),
    'hall-switch-2': ('shelly', ('?', None), [S1, S2], 'i4 Gen4', None, None),
    'hall-switch-3': ('shelly', ('?', 2), [S4], '2PM Gen4 + 1PM Mini Gen4', None, {'hr': 'kvadratna, izgleda kao 2 modula (IMG_2475)', 'en': 'square, looks like 2 modules (IMG_2475)'}),
    'masbed-switch-1': ('shelly', ('?', None), [S2, S2], '2PM Gen4 / motor + i4 Gen4', None, None),
    'masbed-switch-2': ('shelly', ('?', None), [S2], 'i4 Gen4', None, None),
    'masbed-switch-3': ('shelly', ('?', None), [S4], '2PM Gen4 + 1PM Mini Gen4', None, None),
    'tech-switch-1': ('shelly', ('?', None), [S2], 'Dimmer Gen3', None, None),
    'tech-switch-2': ('shelly', ('?', None), [S2], '2PM Gen4', None, None),
    'kid-switch-1': ('shelly', ('?', None), [S2], 'i4 Gen4', None, None),
    'kid-switch-2': ('shelly', ('?', None), [S4], '2PM Gen4 + i4 Gen4', None, None),
    'kid-switch-3': ('shelly', ('?', None), [S2], '2PM Gen4', None, None),
    'guest-switch-1': ('shelly', ('?', None), [S2], '2PM Gen4', None, None),
    'guest-switch-2': ('shelly', ('?', None), [S2], 'i4 Gen4', None, None),
    'living-display-1': ('display', ('?', None), ['Wall Display X2i'], '–', None, {'hr': 'vrsta kutije prema uputama zaslona (čeka)', 'en': "box type from the display's manual (waits)"}),
    'living-socket-1': ('vimar', ('rect', 4), ['2 × socket'], '–', None, {'hr': 'NOVA kutija 4 modula; maska VIMAR 4M (kupuje Zel)', 'en': 'NEW 4-module box; VIMAR 4M plate (Zel buys)'}),
    'hall-socket-1': ('vimar', ('rect', 4), ['2 × socket'], '–', None, {'hr': 'NOVA kutija 4 modula; maska VIMAR 4M (kupuje Zel)', 'en': 'NEW 4-module box; VIMAR 4M plate (Zel buys)'}),
    'living-socket-6': ('vimar', ('round',), ['socket'], '–', '80', None),
    'masbed-socket-1': ('vimar', ('rect', 3), ['Schuko', '09066'], '–', None, {'hr': '09066 umjesto postojeće tipke (masbed-button-1)', 'en': '09066 replaces the rocker (masbed-button-1)'}),
    'masbed-socket-2': ('vimar', ('?', 2), ['09203', '09066'], '–', None, {'hr': 'oko 2 modula: Schuko → 09203 + 09066 (masbed-button-2)', 'en': 'about 2 modules: Schuko → 09203 + 09066 (masbed-button-2)'}),
    'masbath-socket-1': ('vimar', ('?', None), ['socket + flap', '(09292.C?)'], '–', None, {'hr': 'ako ima slobodan modul: USB-C 09292.C ovdje, bez nove kutije', 'en': 'if a module is free: USB-C 09292.C here, no new box'}),
    'guesbath-socket-1': ('vimar', ('?', None), ['socket + flap', '(09292.C?)'], '–', None, {'hr': 'ako ima slobodan modul: USB-C 09292.C ovdje, bez nove kutije', 'en': 'if a module is free: USB-C 09292.C here, no new box'}),
}
for c in ['living', 'hall', 'masbed', 'kid', 'guest', 'tech', 'masbath', 'guesbath']:
    BOX[f'{c}-presence-1'] = ('usb', ('round',), ['09292.C', '09041'], '–', None,
                              {'hr': 'NOVA okrugla kutija Ø60, okvir 2M 09603.1; senzor Shelly Presence Gen4 odmah iznad' + (' na klinu 45°' if c == 'living' else '') + (' (ili u kutiji utičnice)' if 'bath' in c else ''),
                               'en': 'NEW round box Ø60, 2M frame 09603.1; Shelly Presence Gen4 sensor just above' + (' on a 45° wedge' if c == 'living' else '') + (" (or in the socket's box)" if 'bath' in c else '')})

T = {'hr': {'title': 'Kutije u zidu – pogled sprijeda', 'front': 'Prednje', 'behind': 'Iza', 'box': 'Kutija', 'plate': 'Maska / okvir',
            'h': 'visina sredine', 'from': 'od', 'corner': 'kuta', 'door': 'ruba vrata', 'window': 'ruba prozora',
            'ok': 'STANE', 'bad': 'NE STANE', 'unk': '? PROVJERITI', 'same': 'BEZ PROMJENE',  'depth': 'dubina', 'unknown': 'veličina i oblik nepoznati',
            'round': 'okrugla Ø60', 'same_txt': 'postojeća, bez radova (maska izvođača)', 'rect': '{n} modula, pravokutna', 'oval': '{n} modula, ovalna', 'about': 'oko {n} modula',
            'frame1': 'Shelly okvir 1×', 'frame2': 'Shelly okvir 2× (dvije prednje)', 'builder': 'maska VIMAR od izvođača', 'usbplate': 'maska VIMAR 2M 09662.01 (ako je izvođač nema)',
            'display': 'okvir zaslona', 'wall': {'N': 'sjeverni zid', 'S': 'južni zid', 'E': 'istočni zid', 'W': 'zapadni zid'},
            'why_rect': 'Shelly prednja 70×70 mm traži okruglu kutiju (vijci oko 60 mm); kutija s {n} modula je šira',
            'why_unk': 'izmjeriti kutiju: oblik, broj modula, dubina',
            'legend': 'Zeleno = stane · crveno = prednje ne stanu na poznatu kutiju · narančasto "?" = kutija još nije izmjerena (popis u OPEN-DECISIONS, točka 15). '
                      'Prednje Shelly 70×70 mm u mjerilu; kutije i maske približno. Modul VIMAR = 22,5 mm. Visina = sredina kutije od gotovog poda (cm); '
                      'udaljenost = vodoravno po zidu do najbližeg kuta ili ruba otvora (cm). Izvođač stavlja maske na sve kutije nakon 2. bojanja; '
                      'Shelly okvire kupuje Zel.'},
     'en': {'title': 'Wall boxes – front view', 'front': 'Front', 'behind': 'Behind', 'box': 'Box', 'plate': 'Plate / frame',
            'h': 'centre height', 'from': 'from the', 'corner': 'corner', 'door': 'door edge', 'window': 'window edge',
            'ok': 'FITS', 'bad': "DOESN'T FIT", 'unk': '? CHECK', 'same': 'NO CHANGE',  'depth': 'depth', 'unknown': 'size and shape unknown',
            'round': 'round Ø60', 'same_txt': "as built, no work (builder's plate)", 'rect': '{n} modules, rectangular', 'oval': '{n} modules, oval', 'about': 'about {n} modules',
            'frame1': 'Shelly frame 1-gang', 'frame2': 'Shelly frame 2-gang (two fronts)', 'builder': "builder's VIMAR plate", 'usbplate': "VIMAR 2M plate 09662.01 (if the builder has none)",
            'display': "display's own frame", 'wall': {'N': 'north wall', 'S': 'south wall', 'E': 'east wall', 'W': 'west wall'},
            'why_rect': 'a Shelly 70×70 mm front needs a round box (screws about 60 mm apart); a {n}-module box is wider',
            'why_unk': 'measure the box: shape, modules, depth',
            'legend': 'Green = fits · red = the fronts don\'t fit the box as known · orange "?" = box not measured yet (list in OPEN-DECISIONS item 15). '
                      'Shelly fronts 70×70 mm to scale; boxes and plates approximate. VIMAR module = 22.5 mm. Height = box centre above the finished floor (cm); '
                      'distance = along the wall to the nearest corner or opening edge (cm). The builder fits plates on all boxes after the second painting; '
                      'Zel buys the Shelly frames.'}}[LANG]

# ---- positions and walls from the model ------------------------------------------------------------------------------------------
POS = {}
for e in root.iter('pieceOfFurniture'):
    m = re.match(r'([a-z]+(?:-[a-z]+)*-\d+)(: outlet| – as built)', e.get('name', ''))
    if m and (m.group(2) == ': outlet' or m.group(1) not in POS):
        POS[m.group(1)] = (float(e.get('x')), float(e.get('y')), round(float(e.get('elevation') or 0) + float(e.get('height')) / 2))
ROOM = {'living': 'Living room', 'hall': 'Hall', 'corridor': 'Hall', 'masbed': 'Master bedroom', 'masbath': 'Master bathroom',
        'guesbath': 'Guest bathroom', 'tech': 'Technical room', 'kid': 'Kid room', 'guest': 'Guest room'}
POLY = {r.get('name'): [(float(p.get('x')), float(p.get('y'))) for p in r.findall('point')] for r in root.iter('room')}
OPEN = []
for e in root.iter('doorOrWindow'):
    a = e.attrib; n = a.get('name', '')
    if 'balustrade' in n or 'Shower' in n: continue
    ang = float(a.get('angle', 0)) % math.pi; w = float(a['width']); x, y = float(a['x']), float(a['y'])
    kind = 'window' if 'indow' in n else 'door'
    OPEN.append(('h', y, x - w / 2, x + w / 2, kind) if abs(ang) < 0.1 or abs(ang - math.pi) < 0.1 else ('v', x, y - w / 2, y + w / 2, kind))
def inside(poly, x, y):
    c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
    return c
def place(code):
    """(wall side, distance along the wall, reference text) from the room outline the box sits on."""
    x, y, _ = POS[code]; poly = POLY[ROOM[code.split('-')[0]]]; best = None
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if abs(y1 - y2) < 0.5 and min(x1, x2) - 2 <= x <= max(x1, x2) + 2: d, ax = abs(y - y1), 'h'
        elif abs(x1 - x2) < 0.5 and min(y1, y2) - 2 <= y <= max(y1, y2) + 2: d, ax = abs(x - x1), 'v'
        else: continue
        if best is None or d < best[0]: best = (d, ax, (x1, y1), (x2, y2))
    _, ax, p1, p2 = best
    if ax == 'h':
        side = 'N' if inside(poly, x, p1[1] + 5) else 'S'; pos, line, a, b = x, p1[1], min(p1[0], p2[0]), max(p1[0], p2[0])
    else:
        side = 'W' if inside(poly, p1[0] + 5, y) else 'E'; pos, line, a, b = y, p1[0], min(p1[1], p2[1]), max(p1[1], p2[1])
    cands = [(abs(pos - a), T['corner']), (abs(b - pos), T['corner'])]
    for o in OPEN:
        if o[0] == ax and abs(o[1] - line) < 25 and o[3] > a and o[2] < b and not (o[2] - 1 <= pos <= o[3] + 1):
            cands.append((min(abs(pos - o[2]), abs(pos - o[3])), T[o[4]]))
    d, t = min(cands); return side, round(d), t

# ---- fit -------------------------------------------------------------------------------------------------------------------------
def fit(code):
    kind, box = BOX[code][0], BOX[code][1]
    if kind == 'shelly':
        if box[0] == 'round' and len(BOX[code][2]) == 1: return 'ok', ''
        if box[0] in ('rect', 'oval'): return 'bad', T['why_rect'].format(n=box[1])
        return 'unk', T['why_unk']
    if kind == 'display': return 'unk', T['why_unk']
    if box[0] == 'same': return 'same', ''
    if box[0] == '?': return 'unk', T['why_unk']
    return 'ok', ''
def box_text(box):
    if box[0] == 'round': return T['round']
    if box[0] == 'same': return T['same_txt']
    if box[0] in ('rect', 'oval'): return T[box[0]].format(n=box[1])
    return T['about'].format(n=box[1]) + ' (?)' if box[1] else T['unknown']
def plate_text(code):
    kind, _, fr = BOX[code][:3]
    if kind == 'shelly': return T['frame2'] if len(fr) == 2 else T['frame1']
    if kind == 'usb': return T['usbplate']
    if kind == 'display': return T['display']
    return T['builder']
WORD = {'socket': 'utičnica', '2 × socket': '2 × utičnica', 'socket + flap': 'utičnica s poklopcem'} if LANG == 'hr' else {}
def w(t): return WORD.get(t, t)
COL = {'ok': '#1a9a3a', 'bad': '#d12a1f', 'unk': '#e08a00', 'same': '#8a8a8a'}

# ---- drawing ---------------------------------------------------------------------------------------------------------------------
def draw(ax, code):
    kind, box, fronts, behind, depth, note = BOX[code]
    st, why = fit(code); col = COL[st]
    ax.set_xlim(-95, 95); ax.set_ylim(-62, 62); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Rectangle((-95, -62), 190, 124, fc='#f4f1ea', ec='none'))          # wall
    n = box[1] if len(box) > 1 and box[1] else 3
    if kind == 'vimar' or kind == 'usb':                                                 # VIMAR plate (approximate)
        pw = (2 if box[0] in ('round', 'same') else n) * MOD + 34
        ax.add_patch(Rectangle((-pw / 2, -41), pw, 82, fc='white', ec='#999', lw=0.8))
    if box[0] == 'same': pass
    elif box[0] == 'round':
        ax.add_patch(Circle((0, 0), 30, fc='none', ec='#555', lw=1, ls='-'))
    elif box[0] in ('rect', 'oval'):
        bw = n * MOD + 20
        ax.add_patch(Rectangle((-bw / 2, -34), bw, 68, fc='none', ec='#555', lw=1))
    else:
        bw = (box[1] or 3) * MOD + 20
        ax.add_patch(Rectangle((-bw / 2, -34), bw, 68, fc='none', ec='#999', lw=1, ls='--'))
        ax.text(bw / 2 - 4, 28, '?', color=COL['unk'], fontsize=11, fontweight='bold', ha='right', va='top')
    if kind in ('vimar', 'usb'):                                                         # modules
        m = 2 if box[0] in ('round', 'same') else n
        for i in range(m):
            x0 = -m * MOD / 2 + i * MOD
            lab = (fronts[0] if i == 0 else '') if box[0] == 'same' else (fronts[i] if i < len(fronts) else '')
            ax.add_patch(Rectangle((x0 + 1, -22), MOD - 2, 44, fc='#fff', ec='#666', lw=0.6))
            ax.text(x0 + MOD / 2, 0, w(lab), fontsize=4.2, ha='center', va='center', rotation=90)
    elif kind == 'display':
        ax.add_patch(Rectangle((-89, -43.5), 178, 87, fc='#22262b', ec='#000', lw=0.8, alpha=0.85))
        ax.text(0, 0, 'Shelly Wall Display X2i\n178 × 87 mm', color='white', fontsize=5, ha='center', va='center')
    else:                                                                                # Shelly fronts 70×70, frame
        k = len(fronts); xs = [0] if k == 1 else [-35.5, 35.5]
        fw = 71 * k + 12
        ax.add_patch(Rectangle((-fw / 2, -41), fw, 82, fc='none', ec='#888', lw=0.8))
        for x, f in zip(xs, fronts):
            ax.add_patch(Rectangle((x - 35, -35), 70, 70, fc='white', ec='#333', lw=0.9, alpha=0.82))
            if f == S2: ax.plot([x - 35, x + 35], [0, 0], color='#999', lw=0.5); ax.text(x, 17, '▲', ha='center', va='center', fontsize=6); ax.text(x, -17, '▼', ha='center', va='center', fontsize=6)
            if f == S4: ax.plot([x - 35, x + 35], [0, 0], color='#999', lw=0.5); ax.plot([x, x], [-35, 35], color='#999', lw=0.5)
            ax.text(x, -31, f.replace('Wall Switch', 'WS'), ha='center', va='bottom', fontsize=4.5, color='#555')
    ax.add_patch(Rectangle((-95, -62), 190, 124, fc='none', ec=col, lw=2.2))

def card_text(code):
    kind, box, fronts, behind, depth, note = BOX[code]
    side, d, ref = place(code); h = POS[code][2]; st, why = fit(code)
    lines = [f"{T['wall'][side]} · {T['h']} {h} · {d} {T['from']} {ref}",
             f"{T['front']}: " + (' + '.join(fronts) if kind in ('shelly', 'display') else ' | '.join(w(f) for f in fronts)),
             f"{T['box']}: {box_text(box)}" + (f", {T['depth']} {depth} mm" if depth else ''),
             f"{T['plate']}: {plate_text(code)}"]
    if behind != '–': lines.insert(2, f"{T['behind']}: {behind}")
    if note: lines.append(note[LANG])
    if why: lines.append('→ ' + why)
    return st, lines

ORDER = ['living', 'hall', 'corridor', 'masbed', 'masbath', 'guesbath', 'tech', 'kid', 'guest']
KINDS = {'switch': 0, 'display': 1, 'presence': 2, 'socket': 3}
codes = sorted(BOX.keys() | {c for c in POS if re.match(r'[a-z]+-socket-\d+$', c)},
               key=lambda c: (ORDER.index(c.split('-')[0]), KINDS[c.split('-')[1]], int(c.split('-')[-1])))
for c in codes:
    BOX.setdefault(c, ('vimar', ('same',), ['socket'], '–', None, None))
    if c not in POS: sys.exit(f'{c}: not in the model')

PER = 12
with PdfPages(OUT) as pdf:
    for p0 in range(0, len(codes), PER):
        fig = plt.figure(figsize=(8.27, 11.69))
        fig.text(0.05, 0.975, f"{T['title']} · {VTXT} · {p0 // PER + 1}/{math.ceil(len(codes) / PER)}", fontsize=11, fontweight='bold', va='top')
        fig.text(0.05, 0.955, '\n'.join(textwrap.wrap(T['legend'], 150)), fontsize=5.8, va='top', color='#333')
        for i, c in enumerate(codes[p0:p0 + PER]):
            r, k = divmod(i, 3); x0 = 0.05 + k * 0.31; y0 = 0.905 - (r + 1) * 0.222
            ax = fig.add_axes([x0, y0 + 0.098, 0.29, 0.11]); draw(ax, c)
            st, lines = card_text(c)
            fig.text(x0, y0 + 0.093, c, fontsize=7.5, fontweight='bold', va='top')
            fig.text(x0 + 0.29, y0 + 0.093, T[st], fontsize=6.5, fontweight='bold', color=COL[st], va='top', ha='right')
            wrapped = [w for l in lines for w in textwrap.wrap(l, 64)]
            fig.text(x0, y0 + 0.078, '\n'.join(wrapped[:9]), fontsize=5.4, va='top', linespacing=1.25)
        pdf.savefig(fig); plt.close(fig)
for c in codes:
    if fit(c)[0] not in ('ok', 'same'): print(fit(c)[0], c, '|', box_text(BOX[c][1]))
