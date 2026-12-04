#!/usr/bin/env python3
# One-time file, converts the model (.sh3d) and 05-works/electrician-points.md into the Croatian electrician files: outlet list and schematic PDF, last modified by Fable 5.2 on 2026-12-04 16:35
"""Files for the electrician, in Croatian: the outlet list (Markdown + printable HTML for a PDF) and a schematic (plan with every
new outlet and a proposed cable route, plus one elevation per wall with new points).
Every point is an item CODE (AGENTS.md). Its position comes from the model, never from here: a new outlet or box is an invisible
marker "<code>: outlet" (group "ELECTRICIAN"), an existing box is the as-built item "<code> – as built: …". What to do at each code
(Croatian text, wall material, feeding socket, control, status, note) is in 05-works/electrician-points.md.
Distances along the wall are measured to the nearest room corner or opening edge, computed from the model.
Usage (repo root): <venv>/bin/python 05-works/scripts/electrician.py 04-model/Hrneticka.sh3d <version number, e.g. 27>
The version and date go inside the files ("v27 (2026-12-02)"), never in the file names.
Writes 05-works/Hrneticka-elektricar.md and ONE PDF 05-works/Hrneticka-elektricar.pdf (list, then the plan with routes, then the
wall elevations, then the front view of every box from 05-works/scripts/boxes.py). In-between files go to render/electrician/ (ignored). Needs headless Chrome and pdfunite (poppler)."""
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

# ---- rooms: walls for the distance references. Main rooms come from the model's room outlines; the hall is split into its
# parts (entrance, wardrobe niche, corridor, shelf niche) and the guest room's door wall and east wall are separate pieces.
HR = {'Living room': ('living', 'Living room (dnevni boravak i kuhinja)'), 'Master bedroom': ('masbed', 'Master bedroom (glavna spavaća soba)'),
      'Master bathroom': ('masbath', 'Master bathroom (glavna kupaonica)'), 'Guest bathroom': ('guesbath', 'Guest bathroom (kupaonica za goste)'),
      'Technical room': ('tech', 'Technical room (tehnička prostorija)'), 'Kid room': ('kid', 'Kid room (dječja soba)'), 'Guest room': ('guest', 'Guest room (gostinjska soba)')}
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

# ---- the data: 05-works/electrician-points.md (Zel 2026-12-04: data out of the code). Three Markdown tables, in order:
# Points, Feeding sockets, 24 V sources. Every row in the file's own order.
def tables(path):
    """{section heading: [row cells, ...]} for every '## ' section with a table; stops on a row with the wrong number of cells."""
    out, sec, n = {}, None, None
    for i, l in enumerate(open(path, encoding='utf-8').read().splitlines(), 1):
        if l.startswith('## '): sec, n = l[3:].strip(), None; continue
        if not l.startswith('|') or sec is None: continue
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        if n is None: n = len(cells); out[sec] = []; continue       # header row
        if set(''.join(cells)) <= set('-: '): continue               # separator row
        if len(cells) != n: sys.exit(f'{path} line {i}: {len(cells)} cells, the table has {n} (a "|" in the text?)')
        out[sec].append(cells)
    return out
DATA = tables(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'electrician-points.md'))
CIRC = {k: (c, d) for k, c, d in DATA['Feeding sockets']}   # socket code: (circuit, Croatian description)
SOCK = {k: POS[k] + v for k, v in CIRC.items()}   # code: (x, y, height, circuit, description)
V24 = dict(DATA['24 V sources'])
FEED = dict(SOCK, **{k: POS[k] + ('24 V', v) for k, v in V24.items()})
# code, old label, room part, type, wall (GK/AB/?), feed, control, status (ok/wait/exist), note; the frame column adds its words to the type
FRAME = {'2': '; Shelly okvir za 2 tipke', '1': '; Shelly okvir za 1 tipku', 'VIMAR': '; maska VIMAR od izvođača (isti broj modula)', '–': ''}
SRC_POINTS = [(c, o, r, t + FRAME[fr], mat, fd, ctl, st, note) for c, o, r, t, mat, fd, ctl, st, fr, note in DATA['Points']]
def side_of(room, x, y):
    _, x0, y0, x1, y1 = ROOMS[room]
    return min((abs(y - y0), 'N'), (abs(y - y1), 'S'), (abs(x - x0), 'W'), (abs(x - x1), 'E'))[1]
POINTS = []   # (code, room, side, pos along the wall, height, type, wall, feed, control, status, note, old label)
for c, old, room, typ, mat, fd, ctl, st, note in SRC_POINTS:
    x, y, h = POS[c]; sd = side_of(room, x, y)
    POINTS.append((c, room, sd, x if sd in 'NS' else y, h, typ, mat, fd, ctl, st, note, old))
ORDER = ['living', 'hall', 'niche', 'cniche', 'corridor', 'masbed', 'masbath', 'guesbath', 'tech', 'kid', 'guest', 'guestd', 'guestE']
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
def is_box(code): return re.search(r'-(switch|button|hub|display|presence)-', code) is not None or 'kutija' in code

# ---- Markdown + HTML list ----------------------------------------------------------------------------------------------------------
def status(p): return {'ok': '**BUŠITI**', 'wait': '**NE BUŠITI – čeka potvrdu**', 'exist': 'POSTOJEĆE (bez bušenja)'}[p[9]]
groups = {}
for p in POINTS: groups.setdefault(ROOMS[p[1]][0], []).append(p)
md = [f'# Popis izvoda – rasvjeta i pametna kuća, {VTXT}', '',
      '**Oznake:** svaka točka ima oznaku prostorija-što-broj, npr. `kid-wall-light-2` = dječja soba (kid), zidna svjetiljka (wall light), druga. Prostorije: living = dnevni boravak, hall = hodnik, corridor = hodnik prema sobama, masbed = glavna spavaća soba, masbath = glavna kupaonica, guesbath = kupaonica za goste, tech = tehnička prostorija, kid = dječja soba, guest = gostinjska soba. Strana zida je uvijek napisana riječima (sjeverni, južni, istočni, zapadni zid).', '',
      'Mjere u cm; visina = sredina '
      'izvoda od gotovog poda; udaljenost = vodoravno po zidu od najbližeg kuta sobe ili ruba otvora. Tolerancija ±5 cm dok se ne provjeri na licu mjesta.', '',
      '**Napajanje:** nove zidne svjetiljke napajaju se iz **najbliže postojeće utičnice** (njen strujni krug), ne iz razdjelnika: '
      '**bez novih kabela od razdjelnika i bez štemanja betonskog stropa.** Krugovi prema el. projektu (Mapa III, str. 56 i 62, razdjelnik +RS2): '
      'F1 rasvjeta dnevni boravak i kuhinja, F2 rasvjeta hodnik i sobe, F3 rasvjeta kupaonica, F14 utičnice radne ploče, F15 utičnice dnevnog boravka, '
      'F16 i F17 utičnice soba, F18 perilica rublja. **Svaki krug provjeriti ispitivačem prije spajanja.**', '',
      '**Prije bušenja provjeriti trasu detektorom kabela.** Trase u nacrtu su prijedlog.', '',
      'Shema s trasama i pogledima zidova: u istom PDF-u (`Hrneticka-elektricar.pdf`), iza popisa. Plavo = gips-karton (kabel kroz šupljinu zida), '
      'crveno = beton/zid (štemanje od utičnice), ljubičasto = materijal zida treba provjeriti.', '']
for name, ps in groups.items():
    md += [f'## {name}', '', '| status | oznaka | zid | udaljenost | visina | vrsta izvoda | zid: materijal | napajanje (krug) | upravljanje | napomena |', '|---|---|---|---|---|---|---|---|---|---|']
    for p in ps:
        d, t = reference(p[1], p[2], p[3])
        md.append(f'| {status(p)} | **{p[0]}** | {SIDE[p[2]]} | {d} {t} | {p[4]} | {p[5]} | {MAT[p[6]][0]} | {circuit(p)} | {p[8]} | {p[10]} |')
    md.append('')
nwait = sum(p[9] == 'wait' for p in POINTS)
md += ['## Pravila za sve točke', '',   # rules only; what goes where is in the tables (Zel 2026-12-02: no product lists, nothing twice)
       '- **Stalni napon:** prekidač i dimer ne smiju prekidati pametna svjetla (stropna svjetla soba, viseća lampa, LED). Ako postojeći prekidač prekida njihov krug, premostiti ga (npr. hall-switch-2).',
       '- **Nulvodič u svakoj kutiji prekidača** (plavi 1,5 mm²). Faza i nula modula uvijek iz istog kruga, inače može izbaciti FID: modul koji samo čita tipke – iz utičnice ispod; modul koji uključuje svjetlo, ventilator ili roletu – iz kruga tog trošila. Ako ispod nema utičnice: krug ostalih modula u kutiji, u kupaonicama F3.',
       '- **Kutije prekidača:** modul ide iza tipke; u dnevnom boravku su duboke 50–80 mm. Otvoriti po jednu u svakoj sobi; ako je plića ili tipke ne stanu, javiti. Kutiju living-switch-1 povećati. Shelly tipka (70×70 mm) treba svoj Shelly okvir; pogled sprijeda svake kutije je na kraju ovog PDF-a (narančasto = izmjeriti kutiju).',
       '- **Maske:** izvođač stavlja maske na sve kutije nakon 2. bojanja; Shelly okvire i maske dvostrukih utičnica kupuje Zel.',
       '- **Senzori prisutnosti:** USB-C kutija na 200 cm (kupaonice: na visini utičnice), faza i nula iz kutije ravno ispod; senzor se lijepi/vijči odmah iznad nje.',
       '- **Tipke uz krevet** (glavna spavaća soba): dvije žice do modula svoje svjetiljke; modul ide uz svjetiljku, ne u kutiju tipke.',
       '- **Zidne svjetiljke:** modul u kutiji uz svjetiljku ili iza utičnice koja je napaja.',
       '- **Rolete:** jedan modul po motoru, iza postojećeg prekidača; motori su na F1 (dnevni boravak) i F2 (sobe). Kupaonice: prekidači su samo izvana; bijeli poklopci unutra su utičnice za fen (ostaju).',
       '- **Kabel 24 V** (svjetiljke za slike): 2 × 1,5 mm² s izolacijom za 230 V; smije kroz kutiju rolete, dalje od rolete. Dvije svjetiljke nad istom slikom dijele jedan kabel. Izlaz iza nosača provjeriti na uzorku.',
       '- **Bez radova:** podna lampa i svjetlo u ormaru glavne spavaće sobe (postojeće utičnice).', '',
       f'## Ne bušiti još ({nwait})', '',
       '- living-picture-light-1, living-picture-light-3: potvrditi stvarnu veličinu slika (bicikl, Canadair).', '- living-picture-light-2, hall-picture-light-1: slike još nisu odabrane.', '- Kutije 24 V čekaju zajedno sa svojom svjetiljkom.',
       '- living-display-1: potvrditi vrstu i dubinu kutije za Shelly Wall Display X2i.', '- tech-cable-end-1: mjesto prema stolaru.', '- tech-hub-1: Home Assistant Green ide u tehničku prostoriju; točno mjesto i krug još potvrditi.',
       '- masbath-mirror-light-2: kako dovesti kabel (otvorena točka 14).', '',
       '## Materijal zidova', '',
       'Iz arhitektonskog nacrta 1:50: šrafirani zidovi su AB (pročelja, zid prema susjednom stanu u gostinjskoj sobi); zidovi s oznakom GK10/GK12 su gips-karton '
       '(glavna spavaća soba – kuhinja, glavna spavaća soba – hodnik (IMG_2538), tehnička prostorija – hodnik, tehnička prostorija – dječja soba, zapadni dio južnog zida dnevnog boravka). '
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
    off = {'masbath-mirror-light-1': (-4, -16), 'living-switch-2': (6, -14), 'living-picture-light-3': (-40, 8),
           'tech-cable-end-1': (-30, 8), 'tech-hub-1': (-40, 14)}.get(p[0], off)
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
for i, p in enumerate(POINTS):
    if y < 0.025: lg.text(0, y, f'… i još {len(POINTS) - i} točaka: popis na početku PDF-a', fontsize=6.5, va='top', style='italic'); break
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
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'boxes.py'), SRC, 'hr', f'{WK}/kutije-{TAG}.pdf', VTXT], check=True, stdout=subprocess.DEVNULL)
subprocess.run(['pdfunite', f'{WK}/list-{TAG}.pdf', f'{WK}/shema-{TAG}.pdf', f'{WK}/kutije-{TAG}.pdf', f'{DOC}.pdf'], check=True)
print('written:', f'{DOC}.md', f'{DOC}.pdf')
