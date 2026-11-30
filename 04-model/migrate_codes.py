# One-time file, converts the v25 Home.xml to canonical room names and item codes (plan v3.1), last modified by Opus 5.5 on 2026-11-30 17:40
"""Usage (repo root): python3 04-model/migrate_codes.py <v25 Home.xml> <out Home.xml> <out codes.json>
1. Rooms get the canonical English names.
2. Lights and electrical items get codes room-what-number; their names lose positions (the model geometry holds them).
   Pieces: "<code> – <what>"; light sources: "<code>: <part>" (part = up/down, bar axis and index, aim, lamp data).
3. The electrician's points (05-works/electrician.py v25) become invisible markers "<code>: outlet" (new outlets) or point to
   the as-built box they replace (existing boxes).
4. Other names: Sara -> kid room, ensuite -> bedroom bathroom, guest bathroom -> bathroom.
codes.json: old label -> code (for 05-works/old-codes.md)."""
import sys, re, json, math, uuid, copy, xml.etree.ElementTree as ET

SRC, DST, MAP = sys.argv[1], sys.argv[2], sys.argv[3]
tree = ET.parse(SRC); root = tree.getroot()
PARENT = {c: p for p in root.iter() for c in p}
old_codes = {}   # old label -> code

ROOMS = {'Kuhinja i dnevni boravak': 'Living room', 'Hodnik': 'Hall', 'Kupaonica 2': 'Bedroom bathroom', 'Spavaća soba 1': 'Bedroom',
         'Kupaonica': 'Bathroom', 'Spavaća soba 2': 'Guest room', 'Spavaća soba 3': 'Kid room', 'Praonica': 'Laundry',
         'Terasa 9': 'Terrace', 'Terasa 10': 'Balcony'}
ROOMCODE = {'Living room': 'living', 'Hall': 'hall', 'Bedroom bathroom': 'bedroom-bath', 'Bedroom': 'bedroom', 'Bathroom': 'bath',
            'Guest room': 'guest', 'Kid room': 'kid', 'Laundry': 'laundry', 'Terrace': 'terrace', 'Balcony': 'balcony'}
polys = []
for r in root.iter('room'):
    r.set('name', ROOMS[r.get('name')])
    polys.append((r.get('name'), [(float(p.get('x')), float(p.get('y'))) for p in r.findall('point')]))

def inside(pt, poly):
    x, y = pt; c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def room_at(x, y):
    for dx, dy in ((0, 0), (10, 0), (-10, 0), (0, 10), (0, -10), (10, 10), (-10, -10), (10, -10), (-10, 10)):
        for n, p in polys:
            if inside((x + dx, y + dy), p):
                code = ROOMCODE[n]
                if code == 'hall' and y > 766: code = 'corridor'     # the hall's south arm
                return code
    raise ValueError((x, y))

def words(n):
    n = re.sub(r"Sara's room", 'kid room', n); n = re.sub(r"Sara's", "the kid room's", n)
    n = re.sub(r'\bSara\b', 'kid room', n); n = re.sub(r'\bensuite\b', 'bedroom bathroom', n); n = re.sub(r'\bEnsuite\b', 'Bedroom bathroom', n)
    n = re.sub(r'\bguest bathroom\b', 'bathroom', n); n = re.sub(r'\bmaster bedroom\b', 'bedroom', n)
    return n

# ---- light sources: "<code>: <part>" ----------------------------------------------------------------------------------------
def part_of(old):
    head, _, tail = old.partition(':') if ':' in old.split('->')[0] else ('', '', old)
    up = 'up' in head.split() or old.endswith(' up') or head.startswith('White light source up') or ' up' in old.split('->')[0].split(':')[0]
    down = 'down' in head.split() or 'down' in old.split('->')[0].split(':')[0].split()
    ax = re.search(r'bar ([xyz])', old); aim = re.search(r'(-> *[-\d.]+,[-\d.]+,[-\d.]+)$', old)
    lamp = re.search(r'\{[^}]*\}', old); idx = re.search(r'(\d+)\s*(?:\{[^}]*\}\s*)?(?:-> *[-\d.,]+)?$', old)
    p = []
    if ax: p.append(f'bar {ax.group(1)}' + (f' {idx.group(1)}' if idx else ''))
    elif 'Pendant bar' in old: pass
    if up: p.append('up')
    elif down: p.append('down')
    if 'IP44' in old: p.append('IP44')
    if not p: p.append('light')
    if lamp: p.append(lamp.group(0))
    if aim: p.append(aim.group(1))
    return ' '.join(p)

SRC_RULES = [  # old light-source name regex -> code
    (r'AmbA (up|down): A01', 'bedroom-wall-light-1'), (r'AmbA (up|down): A13', 'guest-wall-light-2'),
    (r'AmbA (up|down): A16', 'kid-wall-light-2'), (r'AmbA (up|down): A17', 'kid-wall-light-3'), (r'AmbL (up|down): A10', 'laundry-wall-light-1'),
    (r'ArtD bar', 'living-picture-light-1'), (r'ArtE bar', 'living-picture-light-2'), (r'ArtS bar', 'living-picture-light-3'), (r'ArtH bar', 'hall-picture-light-1'),
    (r'TV puck: A06', 'living-shelf-light-1'), (r'TV puck: A07', 'living-shelf-light-2'), (r'Shelf bar', 'living-led-strip-1'), (r'Kitchen bar', 'living-led-strip-2'),
    (r'HallBench bar', 'hall-led-strip-1'), (r'Niche bar', 'corridor-led-strip-1'), (r'Top bar y: A20', 'bedroom-led-strip-1'), (r'Top bar x: A21', 'kid-led-strip-1'),
    (r'Pendant bar', 'living-pendant-1'), (r'Low bar z: L1', 'living-floor-lamp-1'), (r'Low bar z: L2', 'living-floor-lamp-2'), (r'Low bar z: L4', 'bedroom-floor-lamp-1'),
    (r'Low lamp: L3', 'living-table-lamp-1'), (r'Desk lamp guest room', 'guest-table-lamp-1'), (r'Desk lamp$', 'living-table-lamp-2'),
    (r'Mirror bar .: ensuite west', 'bedroom-bath-mirror-light-1'), (r'Mirror bar .: ensuite east', 'bedroom-bath-mirror-light-2'),
    (r'Mirror bar .: guest ba', 'bath-mirror-light-1'), (r'Light: terrace wall lamp – living facade', 'terrace-wall-light-1'),
    (r'Light: terrace wall lamp – east facade', 'terrace-wall-light-2')]
GROUP_SRC = {'Wall light L': 'bedroom-wall-light-2', 'Wall light R': 'bedroom-wall-light-3', 'Bed reading light': 'kid-wall-light-1',
             'Wall reading light (guest': 'guest-wall-light-1'}

def group_name(e):
    p = PARENT.get(e); return p.get('name', '') if p is not None and p.tag == 'furnitureGroup' else ''

# ceiling lights and spots: piece + light source at the same x, y share one code, numbered in model order per room
xy_code = {}
counters = {}
def next_code(room, what):
    k = (room, what); counters[k] = counters.get(k, 0) + 1; return f'{room}-{what}-{counters[k]}'
for e in root.iter('pieceOfFurniture'):
    n = e.get('name', '')
    if n.startswith(('Ceiling lamp Ø30', 'Recessed spot')):
        x, y = float(e.get('x')), float(e.get('y'))
        code = next_code(room_at(x, y), 'spot' if n.startswith('Recessed') else 'ceiling-light')
        xy_code[(round(x), round(y))] = code
        what = 'recessed spot' if n.startswith('Recessed') else 'ceiling lamp Ø30' + (', IP44' if 'IP44' in n else '')
        src = 'as built, photos ±20' if 'photos' in n else 'electrical plan'
        e.set('name', f'{code} – {what} ({src})')

n_src = 0
for e in root.iter('light'):
    old = e.get('name', ''); code = None
    if old.startswith('Light: spot') or old.startswith('Light: ceiling lamp'):
        code = xy_code[(round(float(e.get('x'))), round(float(e.get('y'))))]
    elif old.startswith('White light source'):
        g = group_name(e); code = next(v for k, v in GROUP_SRC.items() if g.startswith(k))
    else:
        code = next((c for rx, c in SRC_RULES if re.match(rx, old)), None)
    if code is None: raise SystemExit('no code for light source: ' + old)
    e.set('name', f'{code}: {part_of(old)}'); n_src += 1

# ---- fixture pieces ---------------------------------------------------------------------------------------------------------
PIECE_RULES = [  # old piece name regex -> (code, new description)
    (r'A01 wall light up/down', 'bedroom-wall-light-1', 'wall light up/down, 2× GU10'), (r'A01 wall light bracket', 'bedroom-wall-light-1', 'bracket'),
    (r'A10 wall light up/down', 'laundry-wall-light-1', 'wall light up/down, 2× GU10'), (r'A10 wall light bracket', 'laundry-wall-light-1', 'bracket'),
    (r'A12 wall light', 'guest-wall-light-1', 'shielded wall light up/down (reading)'),
    (r'A13 wall light up/down', 'guest-wall-light-2', 'wall light up/down, 2× GU10'), (r'A13 wall light bracket', 'guest-wall-light-2', 'bracket'),
    (r'A16 wall light up/down', 'kid-wall-light-2', 'wall light up/down, 2× GU10 (desk, north)'), (r'A16 wall light bracket', 'kid-wall-light-2', 'bracket'),
    (r'A17 wall light up/down', 'kid-wall-light-3', 'wall light up/down, 2× GU10 (desk, south)'), (r'A17 wall light bracket', 'kid-wall-light-3', 'bracket'),
    (r'A05 picture light 45', 'living-picture-light-1', 'picture light 45, over the bicycle picture'), (r'A05 picture light arm', 'living-picture-light-1', 'arm'),
    (r'A08 picture light 60', 'living-picture-light-2', 'picture light 60, over the painting'), (r'A08 picture light arm', 'living-picture-light-2', 'arm'),
    (r'A09 picture light 100', 'living-picture-light-3', 'picture light 100, over the Canadair picture'), (r'A09 picture light arm', 'living-picture-light-3', 'arm'),
    (r'A09 wall strip', 'living-picture-light-3', 'cable channel 132×3 on the wall'),
    (r'A18 picture light 45', 'hall-picture-light-1', 'picture light 45, over the vertical artwork'), (r'A18 picture light arm', 'hall-picture-light-1', 'arm'),
    (r'A06 LED puck', 'living-shelf-light-1', 'LED puck Ø7 under the TV shelf'), (r'A07 LED puck', 'living-shelf-light-2', 'LED puck Ø7 under the TV shelf'),
    (r'A06/07 shelf lip', 'living-led-strip-1', 'shelf lip 250×2×5, hides the LED strip on the TV shelf'),
    (r'A20 wardrobe lip', 'bedroom-led-strip-1', 'wardrobe lip 160×2×5, hides the up-light LED strip'),
    (r'A21 wardrobe lip', 'kid-led-strip-1', 'wardrobe lip 150×2×5, hides the up-light LED strip'),
    (r'LED light bar 140', 'hall-led-strip-1', 'LED strip 140 under the hall top cabinet (hidden)'),
    (r'LED light bar 58 – niche, (.*)', 'corridor-led-strip-1', r'LED profile 58 in the shelf niche, \1'),
    (r'LED light bar (56|78|168) – (.*)', 'living-led-strip-2', r'LED strip \1 under the kitchen wall cabinets, \2'),
    (r'L1 PILSKOTT', 'living-floor-lamp-1', 'IKEA PILSKOTT LED floor lamp 112 (smart)'), (r'L1 floor lamp base', 'living-floor-lamp-1', 'base'),
    (r'L2 PILSKOTT', 'living-floor-lamp-2', 'IKEA PILSKOTT LED floor lamp 112 (smart)'), (r'L2 floor lamp base', 'living-floor-lamp-2', 'base'),
    (r'L4 PILSKOTT', 'bedroom-floor-lamp-1', 'IKEA PILSKOTT LED floor lamp 112 (smart)'), (r'L4 floor lamp base', 'bedroom-floor-lamp-1', 'base'),
    (r'Table lamp$', 'living-table-lamp-1', 'table lamp on the side table'),
    (r'PILSKOTT pendant – (.*)', 'living-pendant-1', r'IKEA PILSKOTT LED pendant 97, \1'),
    (r'Mirror 70×70 with LED border light \(ambient\) – ensuite west', 'bedroom-bath-mirror-light-1', 'mirror 70×70 with LED border'),
    (r'Mirror 70×70 with LED border light \(ambient\) – ensuite east', 'bedroom-bath-mirror-light-2', 'mirror 70×70 with LED border'),
    (r'Mirror 70×70 with LED border light \(ambient\) – guest bathroom', 'bath-mirror-light-1', 'mirror 70×70 with LED border'),
    (r'Outdoor wall light \(installed\) – living facade', 'terrace-wall-light-1', 'outdoor wall light (installed)'),
    (r'Outdoor wall light \(installed\) – east facade', 'terrace-wall-light-2', 'outdoor wall light (installed)'),
    (r'Outdoor wall lantern', 'balcony-wall-light-1', 'outdoor wall lantern')]
for e in root.iter('pieceOfFurniture'):
    n = e.get('name', '')
    if n.startswith('Wall light - up/down - 3dwarehouse'):
        g = group_name(e); code = next(v for k, v in GROUP_SRC.items() if g.startswith(k))
        e.set('name', f'{code} – shielded wall light up/down (reading)'); continue
    for rx, code, desc in PIECE_RULES:
        m = re.match(rx, n)
        if m: e.set('name', f'{code} – {m.expand(desc)}'); break
for g in root.iter('furnitureGroup'):
    n = g.get('name', '')
    for k, v in GROUP_SRC.items():
        if n.startswith(k): g.set('name', v)

# ---- as-built electrics -----------------------------------------------------------------------------------------------------
AB_TYPE = [('As built: video intercom', 'intercom'), ('As built: thermostat', 'thermostat'), ('As built: switch', 'switch'),
           ('As built: double socket', 'socket'), ('As built: socket', 'socket')]
asbuilt = []   # (code, x, y, z)
for e in root.iter('pieceOfFurniture'):
    n = e.get('name', '')
    t = next((t for p, t in AB_TYPE if n.startswith(p)), None)
    x, y = float(e.get('x')), float(e.get('y'))
    if t:
        code = next_code(room_at(x, y), t)
        what = {'intercom': 'video intercom', 'thermostat': 'thermostat', 'switch': 'switch' + (' (white)' if 'white' in n else ''),
                'socket': 'double socket' if 'double' in n else 'socket'}[t]
        notes = [s for s in re.findall(r'\(([^)]*)\)', n) if 'IMG' in s or '±' in s]
        e.set('name', f'{code} – as built: {what}' + (f' ({"; ".join(notes)})' if notes else ''))
        asbuilt.append((code, x, y, float(e.get('elevation', 0)) + float(e.get('height')) / 2))
    elif n.startswith('As built: outlet cover – ensuite'):
        e.set('name', 'bedroom-bath-mirror-light-1: outlet (as built, behind the west mirror)')
        asbuilt.append(('bedroom-bath-mirror-light-1', x, y, 200))

# ---- the electrician's points: markers in the model -----------------------------------------------------------------------
src = open('05-works/electrician.py', encoding='utf-8').read()
src = src[src.index('SRC, TAG'):src.index('# ---- Markdown')]
ns = {}; sys.argv[1:3] = [SRC, 'v25']
exec('import sys, os, math, datetime, xml.etree.ElementTree as ET\n' + src, ns)
NEW = {  # old point -> code (new outlets and new boxes)
    '1': 'bedroom-wall-light-1', '2': 'bedroom-wall-light-2', '3': 'bedroom-wall-light-3', '20': 'bedroom-led-strip-1', 'L4': 'bedroom-socket-5',
    '5': 'living-picture-light-1', '7a': 'living-led-strip-1', '8': 'living-picture-light-2', '9': 'living-picture-light-3', 'K': 'living-led-strip-2',
    '18': 'hall-picture-light-1', '19': 'hall-led-strip-1', '11': 'corridor-led-strip-1', 'HUB': 'corridor-hub-1', '10': 'laundry-wall-light-1',
    'T': 'laundry-cable-end-1', '15': 'kid-wall-light-1', '16': 'kid-wall-light-2', '17': 'kid-wall-light-3', '21': 'kid-led-strip-1',
    'TC': 'kid-button-1', '12': 'guest-wall-light-1', '13': 'guest-wall-light-2', 'TD': 'guest-button-1', 'TB1': 'bedroom-button-1',
    'TB2': 'bedroom-button-2', 'M1b': 'bedroom-bath-mirror-light-2', 'M2': 'bath-mirror-light-1'}
template = next(e for e in root.iter('pieceOfFurniture') if e.get('name', '').startswith('kid-switch'))
grp = ET.SubElement(root, 'furnitureGroup', {'id': f'furnitureGroup-{uuid.uuid4()}', 'name': 'ELECTRICIAN – new outlets and boxes (invisible markers)',
                                             'visible': 'false'})
assert not counters.get(('bedroom', 'socket5'))
for p in ns['POINTS']:
    old, status = p[0], p[9]
    x, y = ns['xy'](p); h = p[4]
    if old in NEW:
        code = NEW[old]
        m = copy.deepcopy(template); m.set('id', f'pieceOfFurniture-{uuid.uuid4()}'); m.set('name', f'{code}: outlet' + (' (new socket)' if old == 'L4' else ''))
        m.set('x', f'{x:.2f}'); m.set('y', f'{y:.2f}'); m.set('width', '4'); m.set('depth', '4'); m.set('height', '4')
        m.set('elevation', f'{h - 2:g}'); m.set('visible', 'false'); m.set('color', 'FF2060E0'); grp.append(m)
    else:   # existing box: the as-built item at the same place
        code = min(asbuilt, key=lambda a: math.hypot(a[1] - x, a[2] - y) + abs(a[3] - h) / 4)
        d = math.hypot(code[1] - x, code[2] - y)
        assert d < 12, (old, code, d); code = code[0]
    old_codes[old] = code
for k, v in {'A01': '1', 'A05': '5', 'A06': None, 'A07': None, 'A08': '8', 'A09': '9', 'A10': '10', 'A12': '12', 'A13': '13', 'A16': '16',
             'A17': '17', 'A18': '18', 'A20': '20', 'A21': '21'}.items():
    if v: old_codes[k] = old_codes[v]
old_codes.update({'A06': 'living-shelf-light-1', 'A07': 'living-shelf-light-2', '6': 'living-shelf-light-1', '7': 'living-shelf-light-2',
                  'L1': 'living-floor-lamp-1', 'L2': 'living-floor-lamp-2', 'L3': 'living-table-lamp-1', 'L4 (lamp)': 'bedroom-floor-lamp-1',
                  'D': 'living-pendant-1', 'M1': 'bedroom-bath-mirror-light-1', '14': 'removed (v25: not built)'})
# joint drywall | concrete on the living south wall: a marker too
j = copy.deepcopy(template); j.set('id', f'pieceOfFurniture-{uuid.uuid4()}'); j.set('name', 'Wall joint: drywall to the west, concrete to the east')
j.set('x', '888'); j.set('y', '773.4'); j.set('width', '1'); j.set('depth', '4'); j.set('height', '4'); j.set('elevation', '150'); j.set('visible', 'false'); grp.append(j)

# ---- other names ------------------------------------------------------------------------------------------------------------
for e in root.iter():
    n = e.get('name')
    if n and e.tag != 'room': e.set('name', words(n))
root.set('name', 'Hrneticka.sh3d')
tree.write(DST, encoding='UTF-8', xml_declaration=True)
json.dump(dict(old_codes=old_codes, asbuilt=[a[0] for a in asbuilt]), open(MAP, 'w'), indent=1, ensure_ascii=False)
print(f'{n_src} light sources, {len(asbuilt)} as-built items, {len(ns["POINTS"])} electrician points, {len(old_codes)} old labels')
