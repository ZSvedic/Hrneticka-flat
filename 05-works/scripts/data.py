# One-time file, converts the hand tables (lights.md, boxes.md, products.md) and the model (.sh3d) to Python data for the other scripts, last modified by Fable 5.2 on 2026-12-04 18:50
"""The shared reader. No libraries needed (system python3 works).
Hand tables: 05-works/lights.md, 05-works/boxes.md (one row per light, per box), 06-shopping/products.md (one row per product),
             05-works/smart-home.md (table of circuits), 05-works/README.md (table "Terms"), 02-as-built/README.md (table "Walls": site checks).
Model:       04-model/Hrneticka.sh3d: every position and size.
Used by 05-works/scripts/rooms.py (room pages), 05-works/scripts/sheets.py (print file) and 06-shopping/scripts/shopping.py (shopping list).
Run it alone to check the tables against the model: python3 05-works/scripts/data.py"""
import sys, os, re, math, json, zipfile, xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__)); W5 = os.path.dirname(HERE); ROOT = os.path.dirname(W5)
ROOMS = {'living': 'Living room', 'hall': 'Hall', 'corridor': 'Corridor', 'masbed': 'Master bedroom', 'masbath': 'Master bathroom',
         'guesbath': 'Guest bathroom', 'tech': 'Technical room', 'kid': 'Kid room', 'guest': 'Guest room', 'terrace': 'Terrace', 'balcony': 'Balcony'}
OUTDOOR = ('Terrace', 'Balcony')
KIND = {'wall-light': 'wall light', 'ceiling-light': 'ceiling lamp', 'led-strip': 'LED strip', 'presence': 'presence sensor', 'display': 'wall display',
        'picture-light': 'picture light', 'shelf-light': 'shelf light', 'mirror-light': 'mirror light', 'cable-end': 'cable end', 'floor-lamp': 'floor lamp',
        'table-lamp': 'table lamp', 'button': 'bed buttons', 'hub': 'hub', 'spot': 'ceiling spot', 'pendant': 'pendant', 'box': '24 V box'}
CODE = r'[a-z]+(?:-[a-z]+)+-\d+(?:: 24 V box)?'

# ---- the hand tables -----------------------------------------------------------------------------------------------------------
def tables(path, strict=True, intro=None):
    """{heading: [row dict, ...]} for every '## ' section that holds a table ('' = before the first heading).
    intro, if given, collects the plain text lines between a heading and its table."""
    out, sec, head, seen = {}, '', None, False
    for i, l in enumerate(open(path, encoding='utf-8').read().splitlines(), 1):
        if l.startswith('## '): sec, head, seen = l[3:].strip(), None, False; continue
        if not l.startswith('|'):
            head = None
            if intro is not None and sec and not seen and l.strip(): intro[sec] = (intro.get(sec, '') + ' ' + l.strip()).strip()
            continue
        cells = [c.strip() for c in l.strip().strip('|').split('|')]; seen = True
        if head is None: head = cells; out.setdefault(sec, []); continue
        if set(''.join(cells)) <= set('-: '): continue
        if len(cells) != len(head):
            if strict: sys.exit(f'{path} line {i}: {len(cells)} cells, the table has {len(head)} (a "|" in the text?)')
            continue
        out[sec].append(dict(zip(head, cells)))
    return out
INTRO = {}
BOXES = {r['Code']: dict(r, room=s) for s, rows in tables(os.path.join(W5, 'boxes.md'), intro=INTRO).items() for r in rows if 'Code' in r}
LIGHTS = {r['Code']: dict(r, room=s) for s, rows in tables(os.path.join(W5, 'lights.md'), intro=INTRO).items() for r in rows if 'Code' in r}
_prod = tables(os.path.join(ROOT, '06-shopping', 'products.md'))
PRODUCTS = {r['Product']: r for rows in _prod.values() for r in rows if 'Price €' in r}
EXTRAS = [r for rows in _prod.values() for r in rows if 'For' in r]          # things not tied to one box or light
CIRCUITS = {r['Circuit']: r for rows in tables(os.path.join(W5, 'smart-home.md'), strict=False).values() for r in rows if 'Circuit' in r and 'Short name' in r}
TERMS = {r['English']: r['Croatian'] for r in tables(os.path.join(W5, 'README.md'), strict=False).get('Terms', [])}
WALLS = {(r['Room'], r['Wall']): r for r in tables(os.path.join(ROOT, '02-as-built', 'README.md'), strict=False).get('Walls', [])}

def nothing(v): return v.strip() in ('', '–', '-', '?')
def parts(cell): return [] if nothing(cell) else [p.strip() for p in cell.split(';') if p.strip()]
def bought(p): return not (p.startswith(('(', '→', 'smart ')) or nothing(p))
def qty(p):
    """'2 × Shelly 2PM Gen4' -> (2, 'Shelly 2PM Gen4')."""
    m = re.match(r'(\d+)\s*[×x]\s*(.+)', p); return (int(m.group(1)), m.group(2)) if m else (1, p)
def room_code(code): return code.split('-')[0]
def aid(code): return re.sub(r'[^a-z0-9]+', '-', code.lower()).strip('-')     # the anchor of an item on its room page
def hr(term):
    """Trade term with the word a worker uses, in quotes: wall chasing ("štemanje kanala")."""
    return f'{term} ("{TERMS[term]}")' if term in TERMS else term
def terms_once(text):
    """The first time a wiring term of the table "Terms" stands in a page, the worker's word follows it in quotes."""
    for term, word in TERMS.items():
        if f'{term} ("' in text or f'"{word}"' in text: continue
        text = re.sub(rf'(?<![\w/#(\[-]){re.escape(term)}(?![\w/-])(?![^\[\]\n]*\]\()', lambda m: f'{m.group(0)} ("{word}")', text, count=1)
    return text
def hr_word(term): return f'"{TERMS[term]}"' if term in TERMS else ''          # only the worker's word, in quotes
def circ(text):
    """F2 -> F2 = lights and shutters of the Hall and the rooms (10 A): a fuse number alone says nothing to a reader."""
    def one(m):
        c = CIRCUITS.get(m.group(0)); return f"{m.group(0)} = {c['Short name']} ({c['Breaker'].lstrip('BC')} A)" if c else m.group(0)
    return re.sub(r'\bF\d+\b', one, text)
def needs(room=None):
    """{product: [(code, how many), ...]} from the rows of lights.md and boxes.md; room = a room code, or None for the flat."""
    out = {}
    def add(p, code, k=1):
        n, p = qty(p)
        if bought(p): out.setdefault(p, []).append((code, n * k))
    for c, L in LIGHTS.items():
        if room and room_code(c) != room: continue
        k = int(L['Lamps']); add(L['Product'], c, k)
        for p in parts(L['Bulbs']): add(p, c, k)
        for p in parts(L['Dimmed by']): add(p, c)
    for c, B in BOXES.items():
        if room and room_code(c) != room: continue
        for col in ('Front', 'Behind', 'Frame and box'):
            for p in parts(B[col]): add(p, c)
    return out
def work(code):
    """'wait' = do not drill yet, 'new' = new outlet or box, 'change' = existing outlet or box that changes, 'same' = stays as it is."""
    row = LIGHTS.get(code) or BOXES.get(code); w = row['Work'] if row else 'none'
    return 'wait' if w.startswith('wait') else 'new' if 'new' in w else 'change' if 'existing' in w else 'same'

# ---- the model -----------------------------------------------------------------------------------------------------------------
root = ET.fromstring(zipfile.ZipFile(os.path.join(ROOT, '04-model', 'Hrneticka.sh3d')).read('Home.xml'))
def inside(poly, x, y):
    c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
    return c
def _clip(poly, y0, keep_below):
    """The part of a polygon on one side of the horizontal line y = y0 (Sutherland-Hodgman)."""
    ok = (lambda p: p[1] <= y0) if keep_below else (lambda p: p[1] >= y0); out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        if ok(p): out.append(p)
        if ok(p) != ok(q): out.append((p[0] + (q[0] - p[0]) * (y0 - p[1]) / (q[1] - p[1]), y0))
    return [p for i, p in enumerate(out) if p != out[i - 1]]
def _clipx(poly, x0, keep_left): return [(x, y) for y, x in _clip([(y, x) for x, y in poly], x0, keep_left)]
def _join(a, b):
    """Two touching polygons with straight north-south and east-west sides, as one outline."""
    xs, ys = sorted({p[0] for p in a + b}), sorted({p[1] for p in a + b})
    cell = {(i, j) for i in range(len(xs) - 1) for j in range(len(ys) - 1) if any(inside(q, (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2) for q in (a, b))}
    edge = {}                                                                          # the sides of the cells that have no cell behind them
    for i, j in cell:
        for p, q, nb in (((i, j), (i + 1, j), (i, j - 1)), ((i + 1, j), (i + 1, j + 1), (i + 1, j)), ((i + 1, j + 1), (i, j + 1), (i, j + 1)), ((i, j + 1), (i, j), (i - 1, j))):
            if nb not in cell: edge[p] = q
    p = start = min(edge); out = []
    while True:
        out.append((xs[p[0]], ys[p[1]])); p = edge[p]
        if p == start: break
    return [q for k, q in enumerate(out) if not (out[k - 1][0] == q[0] == out[(k + 1) % len(out)][0] or out[k - 1][1] == q[1] == out[(k + 1) % len(out)][1])]
POLY = {r.get('name'): [(float(p.get('x')), float(p.get('y'))) for p in r.findall('point')] for r in root.iter('room')}
# The model has one room "Hall". Its narrow south arm is the Corridor: everything south of the wall with the Living room door.
_h = POLY['Hall']; _y = max(y for x, y in _h if x == max(p[0] for p in _h))
POLY['Corridor'] = _clip(_h, _y + 0.01, False); POLY['Hall'] = _clip(_h, _y, True)
# The Hall outline of the model also holds the strip behind the door "hall → living room" (Zel added that door later). The door's wall is
# the corner a worker sees: the Hall ends at its west face, and the strip east of it is part of the Living room. Read from the door in the model.
_d = next((e for e in root.iter('doorOrWindow') if 'hall → living' in e.get('name', '')), None)
if _d is not None:
    _dx = float(_d.get('x')); _w = max(x for x, y in POLY['Hall'] if x < _dx)                # the west face of the door's wall
    if any(x > _dx for x, y in POLY['Hall']):
        POLY['Living room'] = _join(POLY['Living room'], _clipx(POLY['Hall'], 2 * _dx - _w, False)); POLY['Hall'] = _clipx(POLY['Hall'], _w, True)

ITEMS = {}   # code -> x, y, h (centre height), what (as-built text), photos
SHAPES = {}  # code -> the pieces seen on the wall (plate, front, lamp body), each with x, y, width, depth, angle, height, elevation (cm)
_RANK = {'outlet': 0, 'as built': 1, 'fixture': 2, 'source': 3}
for e in root.iter():
    if e.tag not in ('pieceOfFurniture', 'light') or not e.get('x'): continue
    m = re.match(r'([a-z]+(?:-[a-z]+)+-\d+)(: outlet|: 24 V box| – as built: | – front| – bracket|: | – )?(.*)', e.get('name', ''))
    if not m: continue
    if e.tag == 'pieceOfFurniture' and m.group(2) in (' – front', ' – ', ': 24 V box') and not m.group(3).startswith('arm'):   # what shows on the wall, for the cut-outs
        SHAPES.setdefault(m.group(1) + (': 24 V box' if '24 V box' in e.get('name') else ''), []).append(dict(
            front=m.group(2) == ' – front', x=float(e.get('x')), y=float(e.get('y')), w=float(e.get('width')), d=float(e.get('depth')), ang=float(e.get('angle') or 0),
            h=float(e.get('height')), el=float(e.get('elevation') or 0), name=m.group(3).lstrip(': ')))
    if m.group(2) in (' – front', ' – bracket'): continue
    code, kind = m.group(1), {': outlet': 'outlet', ' – as built: ': 'as built', ' – ': 'fixture', ': 24 V box': 'outlet'}.get(m.group(2), 'source')
    if m.group(2) == ': 24 V box': code += ': 24 V box'
    it = ITEMS.setdefault(code, {'rank': 9, 'what': '', 'photos': []})
    if kind == 'as built': it['what'] = re.sub(r'\s*\(.*', '', m.group(3)).strip(); it['photos'] = re.findall(r'IMG_\d+', m.group(3))
    if _RANK[kind] < it['rank']:
        it.update(rank=_RANK[kind], x=float(e.get('x')), y=float(e.get('y')), h=round(float(e.get('elevation') or 0) + float(e.get('height')) / 2))
def kind(code):
    """'kid-wall-light-2' -> 'wall-light'; a 24 V box -> 'box'."""
    return 'box' if code.endswith('24 V box') else re.sub(r'^[a-z]+-|-\d+$', '', code)

OPENINGS = []
for e in root.iter('doorOrWindow'):
    a = e.attrib; n = a.get('name', '')
    if 'balustrade' in n or 'Shower' in n: continue
    ang = float(a.get('angle', 0)) % math.pi; w = float(a['width']); x, y = float(a['x']), float(a['y'])
    l = n.lower(); k = 'window' if 'window' in l else 'terrace door' if 'terrace' in l else 'front door' if 'front door' in l else 'door'
    hor = abs(ang) < 0.1 or abs(ang - math.pi) < 0.1
    OPENINGS.append(dict(ax='h' if hor else 'v', c=y if hor else x, a=(x if hor else y) - w / 2, b=(x if hor else y) + w / 2, kind=k,
                         el=float(a.get('elevation') or 0), h=float(a['height']), w=round(w), shutter=k in ('window', 'terrace door')))   # every outside opening has a roller shutter
FURN = []    # big furniture standing on the floor: helps to find your way on the drawings
for e in root.iter('pieceOfFurniture'):
    n = e.get('name', '')
    if re.match(r'[a-z]+(-[a-z]+)+-\d', n) or e.get('visible') == 'false' or float(e.get('elevation') or 0) > 1: continue
    w, d, h, ang = float(e.get('width')), float(e.get('depth')), float(e.get('height')), float(e.get('angle') or 0)
    if min(w, d) < 45 or h < 40 or n.startswith(('Door', 'As built', 'Accent')): continue
    x, y = float(e.get('x')), float(e.get('y')); c, s = math.cos(ang), math.sin(ang)
    pts = [(x + dx * c - dy * s, y + dx * s + dy * c) for dx, dy in ((-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2))]
    label = re.sub(r'\s+(kid|guest|living|master|technical)\b.*', '', re.split(r'\s*[\d(–Ø]', n)[0], flags=re.I).strip()
    FURN.append(dict(x=x, y=y, pts=pts, h=h, label=label))

# ---- checks --------------------------------------------------------------------------------------------------------------------
LIGHT_KINDS = ('wall-light', 'ceiling-light', 'spot', 'pendant', 'picture-light', 'led-strip', 'shelf-light', 'mirror-light', 'floor-lamp', 'table-lamp')
def check():
    """Warnings: what the tables and the model disagree on. Returns the list (empty = fine)."""
    w = []
    roles = set(json.load(open(os.path.join(ROOT, '07-blender', 'groups.json'), encoding='utf-8')).get('lamps', {}))
    for c in ITEMS:
        if kind(c) in LIGHT_KINDS and c not in LIGHTS: w.append(f'{c}: a light in the model with no row in lights.md')
    for c, L in LIGHTS.items():
        if c not in ITEMS: w.append(f'{c}: a row in lights.md, but not in the model')
        if ROOMS.get(room_code(c)) != L['room']: w.append(f"{c}: is under '{L['room']}' in lights.md")
        if roles and not nothing(L['Render']) and L['Render'].split()[-1] not in roles: w.append(f"{c}: render type '{L['Render']}' is not in 07-blender/groups.json")
        f = L['Feed']
        if re.fullmatch(CODE, f) and f not in ITEMS: w.append(f'{c}: its feed {f} is not in the model')
        if kind(f) == 'socket' and f not in BOXES: w.append(f'{c}: its feeding socket {f} has no row in boxes.md (the circuit is written there)')
        d = L['Dimmed by']
        if d.startswith('→') and d[1:].strip() not in ITEMS: w.append(f'{c}: "{d}" points at nothing in the model')
    for c, B in BOXES.items():
        if c not in ITEMS: w.append(f'{c}: a row in boxes.md, but not in the model')
        if ROOMS.get(room_code(c)) != B['room']: w.append(f"{c}: is under '{B['room']}' in boxes.md")
    for p in needs():
        if p not in PRODUCTS: w.append(f'"{p}": used in lights.md or boxes.md, but has no row in 06-shopping/products.md')
    for r in EXTRAS:
        if r['Product'] not in PRODUCTS: w.append(f"\"{r['Product']}\": in the second table of products.md, but has no row in the first")
    return w
def counts():
    """How many points the electrician has: new, waiting, existing ones that change."""
    st = [work(c) for c in list(LIGHTS) + list(BOXES)]
    return {k: st.count(k) for k in ('new', 'wait', 'change')}

if __name__ == '__main__':
    for x in check(): print('WARNING:', x)
    n = counts(); print(f"{len(LIGHTS)} lights, {len(BOXES)} boxes · points for the electrician: {n['new']} new + {n['wait']} waiting + {n['change']} existing that change = {sum(n.values())}")
    gu10 = sum(k for c, k in needs().get('IKEA SOLHETTA GU10', [])); print(f'{gu10} GU10 bulbs')
