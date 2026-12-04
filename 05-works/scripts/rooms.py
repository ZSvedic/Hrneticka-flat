#!/usr/bin/env python3
# One-time file, converts the model (.sh3d) and the tables lights.md, boxes.md and the walls table into one page per room with drawings, last modified by Fable 5.2 on 2026-12-04 18:10
"""Room pages: flat -> room -> wall (north, east, south, west) -> box or light -> parts.
Reads  04-model/Hrneticka.sh3d (every position and size), 05-works/lights.md, 05-works/boxes.md (what each light and box is),
       02-as-built/as-built.md section "Walls" (material, other side), 05-works/README.md section "Terms" (English -> Croatian),
       05-works/smart-home.md table of circuits (short name, breaker), 06-shopping/products.md (link per product).
Writes 05-works/rooms/<room>.gen.md and the drawings 05-works/rooms/img/*.gen.svg. Nothing here is edited by hand.
Usage (repo root): <venv>/bin/python 05-works/scripts/rooms.py [room code ...]      (no code = every room that has a table)
A number on a drawing is the item's number on the page; it runs clockwise: north, east, south, west wall, then the ceiling."""
import sys, os, re, math, glob, datetime, zipfile, xml.etree.ElementTree as ET
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon

plt.rcParams.update({'svg.fonttype': 'none', 'svg.hashsalt': 'hrneticka', 'font.family': 'sans-serif',
                     'font.sans-serif': ['Helvetica', 'Arial', 'DejaVu Sans']})
HERE = os.path.dirname(os.path.abspath(__file__)); W5 = os.path.dirname(HERE); ROOT = os.path.dirname(W5)
OUT = os.path.join(W5, 'rooms'); IMG = os.path.join(OUT, 'img'); os.makedirs(IMG, exist_ok=True)
root = ET.fromstring(zipfile.ZipFile(os.path.join(ROOT, '04-model', 'Hrneticka.sh3d')).read('Home.xml'))
CEIL = 280
ROOMS = {'living': 'Living room', 'hall': 'Hall', 'corridor': 'Corridor', 'masbed': 'Master bedroom', 'masbath': 'Master bathroom',
         'guesbath': 'Guest bathroom', 'tech': 'Technical room', 'kid': 'Kid room', 'guest': 'Guest room', 'terrace': 'Terrace', 'balcony': 'Balcony'}
KIND = {'wall-light': 'wall light', 'ceiling-light': 'ceiling lamp', 'led-strip': 'LED strip', 'presence': 'presence sensor', 'display': 'wall display',
        'picture-light': 'picture light', 'shelf-light': 'shelf light', 'mirror-light': 'mirror light', 'cable-end': 'cable end', 'floor-lamp': 'floor lamp', 'table-lamp': 'table lamp'}
SIDE = {'N': 'north', 'E': 'east', 'S': 'south', 'W': 'west'}
ENDS = {'N': ('NW', 'NE'), 'E': ('NE', 'SE'), 'S': ('SE', 'SW'), 'W': ('SW', 'NW')}   # left and right end, seen from inside the room

# ---- the hand-written tables ---------------------------------------------------------------------------------------------------
def tables(path, strict=True):
    """{'## heading': [row dict, ...]} for every section that holds a table."""
    out, sec, head = {}, '', None
    for i, l in enumerate(open(path, encoding='utf-8').read().splitlines(), 1):
        if l.startswith('## '): sec, head = l[3:].strip(), None; continue
        if not l.startswith('|'): head = None; continue
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        if head is None: head = cells; out.setdefault(sec, []); continue
        if set(''.join(cells)) <= set('-: '): continue
        if len(cells) != len(head):
            if strict: sys.exit(f'{path} line {i}: {len(cells)} cells, the table has {len(head)} (a "|" in the text?)')
            continue
        out[sec].append(dict(zip(head, cells)))
    return out
CIRCUITS = {r['Circuit']: r for rows in tables(os.path.join(W5, 'smart-home.md'), strict=False).values() for r in rows if 'Circuit' in r and 'Short name' in r}
LINK = {r['Product']: r['Link'] for rows in tables(os.path.join(ROOT, '06-shopping', 'products.md')).values() for r in rows if r['Link'].startswith('http')}
def circ(text):
    """F2 -> F2 = lights and shutters of the Hall and the bedrooms (10 A): a fuse number alone says nothing to a reader."""
    def one(m):
        c = CIRCUITS.get(m.group(0))
        return f"{m.group(0)} = {c['Short name']} ({c['Breaker'].lstrip('BC')} A)" if c else m.group(0)
    return re.sub(r'\bF\d+\b', one, text)
LIGHTS = {r['Code']: dict(r, room=s) for s, rows in tables(os.path.join(W5, 'lights.md')).items() for r in rows}
BOXES = {r['Code']: dict(r, room=s) for s, rows in tables(os.path.join(W5, 'boxes.md')).items() for r in rows}
WALLS = {(r['Room'], r['Wall']): r for r in tables(os.path.join(ROOT, '02-as-built', 'as-built.md')).get('Walls', [])}
TERMS = {r['English']: r['Croatian'] for r in tables(os.path.join(W5, 'README.md'), strict=False).get('Terms', [])}
def hr(term):
    """English term with the Croatian one in quotes: wall chasing ("štemanje")."""
    return f'{term} ("{TERMS[term]}")' if term in TERMS else term
PHOTOS = {os.path.basename(p).split('.')[0]: os.path.relpath(p, OUT) for p in glob.glob(os.path.join(ROOT, '02-as-built', 'photos', '**', '*.*'), recursive=True)}
DESIGN = {}
for l in open(os.path.join(ROOT, '03-design', 'design.md'), encoding='utf-8'):
    if l.startswith('## '): DESIGN[l[3:].strip()] = re.sub(r'[^a-z0-9 -]', '', l[3:].strip().lower()).replace(' ', '-')
def nothing(v): return v.strip() in ('', '–', '-')
def parts(cell): return [] if nothing(cell) else [p.strip() for p in cell.split(';') if p.strip()]

# ---- the model -----------------------------------------------------------------------------------------------------------------
POLY = {r.get('name'): [(float(p.get('x')), float(p.get('y'))) for p in r.findall('point')] for r in root.iter('room')}
def inside(poly, x, y):
    c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
    return c
ITEMS = {}   # code -> {x, y, h, kind, what, photos}
RANK = {'outlet': 0, 'as built': 1, 'fixture': 2, 'source': 3}
for e in root.iter():
    if e.tag not in ('pieceOfFurniture', 'light') or not e.get('x'): continue
    n = e.get('name', ''); m = re.match(r'([a-z]+(?:-[a-z]+)+-\d+)(: outlet|: 24 V box| – as built: | – front| – bracket|: | – )?(.*)', n)
    if not m or m.group(2) in (' – front', ' – bracket', ': 24 V box'): continue
    code, kind = m.group(1), {': outlet': 'outlet', ' – as built: ': 'as built', ' – ': 'fixture'}.get(m.group(2), 'source')
    it = ITEMS.setdefault(code, {'rank': 9, 'what': '', 'photos': []})
    if kind == 'as built':
        it['what'] = re.sub(r'\s*\(.*', '', m.group(3)).strip(); it['photos'] = re.findall(r'IMG_\d+', m.group(3))
    if RANK[kind] < it['rank']:
        it.update(rank=RANK[kind], x=float(e.get('x')), y=float(e.get('y')), h=round(float(e.get('elevation') or 0) + float(e.get('height')) / 2))
OPENINGS = []
for e in root.iter('doorOrWindow'):
    a = e.attrib; n = a.get('name', '')
    if 'balustrade' in n or 'Shower' in n: continue
    ang = float(a.get('angle', 0)) % math.pi; w = float(a['width']); x, y = float(a['x']), float(a['y'])
    kind = 'window' if 'indow' in n else ('terrace door' if 'errace door' in n else ('balcony door' if 'alcony door' in n else ('front door' if 'ront door' in n else 'door')))
    hor = abs(ang) < 0.1 or abs(ang - math.pi) < 0.1
    OPENINGS.append(dict(ax='h' if hor else 'v', c=y if hor else x, a=(x if hor else y) - w / 2, b=(x if hor else y) + w / 2, kind=kind,
                         el=float(a.get('elevation') or 0), h=float(a['height']), w=round(w)))
FURN = []   # big furniture standing on the floor: orientation help on the drawings
for e in root.iter('pieceOfFurniture'):
    n = e.get('name', '')
    if re.match(r'[a-z]+(-[a-z]+)+-\d', n) or e.get('visible') == 'false' or float(e.get('elevation') or 0) > 1: continue
    w, d, h, ang = float(e.get('width')), float(e.get('depth')), float(e.get('height')), float(e.get('angle') or 0)
    if min(w, d) < 45 or h < 40 or n.startswith(('Door', 'As built', 'Accent')): continue
    x, y = float(e.get('x')), float(e.get('y')); c, s = math.cos(ang), math.sin(ang)
    pts = [(x + dx * c - dy * s, y + dx * s + dy * c) for dx, dy in ((-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2))]
    label = re.sub(r'\s+(kid|guest|living|master|technical)\b.*', '', re.split(r'\s*[\d(–Ø]', n)[0], flags=re.I).strip()
    FURN.append(dict(x=x, y=y, pts=pts, h=h, label=label))

# ---- one room ------------------------------------------------------------------------------------------------------------------
def room_walls(poly):
    out = []
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if abs(y1 - y2) < 0.5: out.append(dict(side='N' if inside(poly, (x1 + x2) / 2, y1 + 5) else 'S', ax='h', c=y1, a=min(x1, x2), b=max(x1, x2)))
        elif abs(x1 - x2) < 0.5: out.append(dict(side='W' if inside(poly, x1 + 5, (y1 + y2) / 2) else 'E', ax='v', c=x1, a=min(y1, y2), b=max(y1, y2)))
    out.sort(key=lambda w: ('NESW'.index(w['side']), w['a']))
    for w in out:
        same = [v for v in out if v['side'] == w['side']]
        w['key'] = SIDE[w['side']] + (f' {same.index(w) + 1}' if len(same) > 1 else '')
        w['L'] = w['b'] - w['a']; w['flip'] = w['side'] in 'SW'
        w['open'] = [o for o in OPENINGS if o['ax'] == w['ax'] and abs(o['c'] - w['c']) < 25 and o['b'] > w['a'] and o['a'] < w['b']]
    return out
def u(w, pos): return (w['b'] - pos) if w['flip'] else (pos - w['a'])
def along(w, it): return it['x'] if w['ax'] == 'h' else it['y']
def reference(w, pos):
    """Nearest corner or opening edge along the wall: 'N cm from the …'."""
    left, right = ENDS[w['side']]
    cands = [(abs(pos - w['a']), f'{right if w["flip"] else left} corner'), (abs(w['b'] - pos), f'{left if w["flip"] else right} corner')]
    for o in w['open']:
        if not (o['a'] - 1 <= pos <= o['b'] + 1): cands.append((min(abs(pos - o['a']), abs(pos - o['b'])), o['kind']))
    d, t = min(cands); return f'{round(d)} cm from the {t}'
def status(code):
    row = LIGHTS.get(code) or BOXES.get(code)
    work = row['Work'] if row else 'none'
    return 'wait' if work.startswith('wait') else ('new' if 'new' in work else ('front' if row and row is BOXES.get(code) and not nothing(row['Front']) else 'same'))
COL = {'new': ('#1f6fd1', '#1f6fd1', 'white'), 'wait': ('#fde2e0', '#d12a1f', '#a01810'), 'front': ('white', '#1f6fd1', '#1f6fd1'), 'same': ('#e4e4e4', '#999', '#444')}
MATCOL = {'drywall': '#1f6fd1', 'concrete': '#d12a1f', '?': '#8a3fd1'}
def marker(ax, x, y, num, st, r=8.5, fs=7.5):
    fc, ec, tc = COL[st]
    ax.add_patch(Circle((x, y), r, fc=fc, ec=ec, lw=1.4, zorder=5)); ax.text(x, y - 0.4, str(num), ha='center', va='center', fontsize=fs, color=tc, fontweight='bold', zorder=6)
def save(fig, name):
    p = os.path.join(IMG, name + '.gen.svg'); fig.savefig(p, format='svg', metadata={'Date': None, 'Creator': None}); plt.close(fig)
    return 'img/' + name + '.gen.svg'

def wall_svg(code, w, items, mat):
    L, sc = w['L'], 0.0165
    fig = plt.figure(figsize=((L + 70) * sc, (CEIL + 78) * sc), facecolor='white'); ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(-35, L + 35); ax.set_ylim(-50, CEIL + 28); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Rectangle((0, 0), L, CEIL, fc='#f7f5f0', ec='#444', lw=1.2))
    for f in FURN:                                         # furniture that stands against this wall
        ps = [p[0] if w['ax'] == 'h' else p[1] for p in f['pts']]; qs = [p[1] if w['ax'] == 'h' else p[0] for p in f['pts']]
        if min(abs(q - w['c']) for q in qs) < 12 and max(ps) > w['a'] and min(ps) < w['b']:
            u0, u1 = sorted((u(w, max(min(ps), w['a'])), u(w, min(max(ps), w['b']))))
            ax.add_patch(Rectangle((u0, 0), u1 - u0, f['h'], fc='none', ec='#bbb', lw=0.8, ls=(0, (4, 3))))
            ax.text((u0 + u1) / 2, f['h'] - 9, f['label'].lower(), ha='center', va='top', fontsize=6.5, color='#999')
    for o in w['open']:
        u0, u1 = sorted((u(w, max(o['a'], w['a'])), u(w, min(o['b'], w['b']))))
        ax.add_patch(Rectangle((u0, o['el']), u1 - u0, min(o['h'], CEIL - o['el']), fc='#dbe9f5', ec='#7a9cc0', lw=0.9))
        ax.text((u0 + u1) / 2, o['el'] + min(o['h'], CEIL - o['el']) / 2, f"{o['kind']}\n{o['w']}×{round(o['h'])}", ha='center', va='center', fontsize=7, color='#557',
                rotation=90 if u1 - u0 < 95 else 0)
    for m in range(0, int(L) + 1, 100):                    # floor ruler, metres from the left corner
        ax.plot([m, m], [0, -5], color='#888', lw=0.7); ax.text(m, -8, f'{m // 100} m', ha='center', va='top', fontsize=6.5, color='#777')
    left, right = ENDS[w['side']]
    ax.text(0, CEIL + 6, f'{left} corner', fontsize=7, color='#555'); ax.text(L, CEIL + 6, f'{right} corner', fontsize=7, color='#555', ha='right')
    ax.text(L / 2, CEIL + 6, f'{round(L)} cm long · ceiling {CEIL} · heights in cm, to the centre', fontsize=7, color='#555', ha='center')
    here = {it['code']: it for it in items}; busy = []      # rectangles a name must not cover: openings, cables, markers
    for o in w['open']: busy.append((min(u(w, o['a']), u(w, o['b'])), o['el'], max(u(w, o['a']), u(w, o['b'])), o['el'] + o['h']))
    for it in items:                                       # cable route from the feeding socket (a proposal)
        row = LIGHTS.get(it['code'])
        if not row or 'new' not in row['Work']: continue
        uu, col = u(w, along(w, it)), MATCOL.get(mat, MATCOL['?'])
        s = here.get(row['Feed'])
        if s:
            us, sh = u(w, along(w, s)), s['h']
            block = [o for o in w['open'] if o['el'] <= sh and min(us, uu) < u(w, (o['a'] + o['b']) / 2) < max(us, uu)]
            yy = min(max(o['el'] + o['h'] for o in block) + 15, CEIL - 12) if block else sh
            ax.plot([us, us, uu, uu], [sh, yy, yy, it['h']], color=col, lw=2, ls=(0, (5, 3)), zorder=3)
            busy += [(min(us, uu), yy - 3, max(us, uu), yy + 3), (uu - 3, min(yy, it['h']), uu + 3, max(yy, it['h']))]
        else:
            ax.plot([uu, uu], [30, it['h']], color=col, lw=2, ls=(0, (5, 3)), zorder=3); busy.append((uu - 3, 30, uu + 3, it['h']))
            ax.text(uu, 24, f"from {row['Feed']}", fontsize=6.5, ha='center', va='top', color=col)
    pos = [(u(w, along(w, it)), it['h']) for it in items]
    busy += [(x - 9, y - 9, x + 9, y + 9) for x, y in pos]
    for it, (x, y) in zip(items, pos):                     # the name goes on the freer side of the marker
        marker(ax, x, y, it['num'], it['st'])
        t = f"{KIND.get(it['type'], it['type'])} · {it['h']}"; wd = 4.2 * len(t) + 6
        def cost(x0, x1): return (1000 if x0 < 0 or x1 > L else 0) + sum(max(0, min(x1, bx1) - max(x0, bx0)) for bx0, by0, bx1, by1 in busy if by0 < y + 6 and by1 > y - 6)
        right = cost(x + 11, x + 11 + wd) <= cost(x - 11 - wd, x - 11)
        ax.text(x + (12 if right else -12), y - 0.4, t, fontsize=6.5, va='center', ha='left' if right else 'right', color='#333', zorder=6)
        busy.append((x + 11, y - 6, x + 11 + wd, y + 6) if right else (x - 11 - wd, y - 6, x - 11, y + 6))
    return save(fig, f"{code}-{w['key'].replace(' ', '-')}")

def plan_svg(code, poly, walls, items, name):
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]; x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); sc = 0.0125
    fig = plt.figure(figsize=((x1 - x0 + 190) * sc, (y1 - y0 + 150) * sc), facecolor='white'); ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(x0 - 95, x1 + 95); ax.set_ylim(y1 + 75, y0 - 75); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Polygon(poly, closed=True, fc='#fbfaf7', ec='#333', lw=3.5, joinstyle='miter'))
    for f in FURN:
        if inside(poly, f['x'], f['y']):
            ax.add_patch(Polygon(f['pts'], closed=True, fc='none', ec='#c4c4c4', lw=0.8))
            ax.text(f['x'], f['y'], f['label'].lower(), ha='center', va='center', fontsize=6.5, color='#aaa')
    for w in walls:
        for o in w['open']:
            a, b = max(o['a'], w['a']), min(o['b'], w['b'])
            ax.plot(*(([a, b], [w['c']] * 2) if w['ax'] == 'h' else ([w['c']] * 2, [a, b])), color='#8fb4dc', lw=5.5, solid_capstyle='butt', zorder=3)
        mid = (w['a'] + w['b']) / 2; other = WALLS.get((name, w['key']), {}).get('Other side', '')
        lab = f"{w['key'].capitalize()} wall" + (f'\n({other})' if other else '')
        off = 34 if other else 24
        if w['ax'] == 'h': ax.text(mid, w['c'] + (-off if w['side'] == 'N' else off), lab, ha='center', va='center', fontsize=8, color='#333')
        else: ax.text(w['c'] + (-off if w['side'] == 'W' else off), mid, lab, ha='center', va='center', fontsize=8, color='#333', rotation=90)
    groups = []                                            # items at one spot share one marker
    for it in items:
        px, py = it['x'], it['y']
        if it.get('wall'):                                 # pull wall items a little into the room
            w = it['wall']; d = 17 * (1 if w['side'] in 'NW' else -1)
            px, py = (px, w['c'] + d) if w['ax'] == 'h' else (w['c'] + d, py)
        g = next((g for g in groups if math.hypot(g['x'] - px, g['y'] - py) < 16), None)
        if g: g['its'].append(it)
        else: groups.append(dict(x=px, y=py, its=[it]))
    for g in groups:
        nums = sorted(i['num'] for i in g['its']); st = next((s for s in ('wait', 'new', 'front', 'same') if any(i['st'] == s for i in g['its'])))
        if len(nums) == 1: marker(ax, g['x'], g['y'], nums[0], st, r=11, fs=7.5)
        else:
            fc, ec, tc = COL[st]; t = f'{nums[0]}–{nums[-1]}' if nums == list(range(nums[0], nums[-1] + 1)) else ' '.join(map(str, nums))
            ax.text(g['x'], g['y'], t, ha='center', va='center', fontsize=7.5, color=tc, fontweight='bold', zorder=6,
                    bbox=dict(boxstyle='round,pad=0.35', fc=fc, ec=ec, lw=1.4))
        names = [i['code'].split('-', 1)[1] for i in g['its'] if i['type'] in ('switch', 'display', 'button')]
        w = g['its'][0].get('wall')
        if names and w:
            dx, dy, ha, va = {'W': (22, 0, 'left', 'center'), 'E': (-22, 0, 'right', 'center'), 'N': (0, 20, 'center', 'top'), 'S': (0, -20, 'center', 'bottom')}[w['side']]
            ax.text(g['x'] + dx, g['y'] + dy, ', '.join(names), ha=ha, va=va, fontsize=7.5, color='#1f6fd1', fontweight='bold', zorder=6,
                    bbox=dict(boxstyle='round,pad=0.15', fc='white', ec='none', alpha=0.85))
    ax.plot([x0, x0 + 100], [y1 + 58] * 2, color='k', lw=2); ax.text(x0 + 50, y1 + 52, '1 m', ha='center', fontsize=7.5)
    ax.annotate('N', xy=(x1 + 70, y0 - 60), xytext=(x1 + 70, y0 - 8), ha='center', fontsize=10, fontweight='bold', arrowprops=dict(arrowstyle='-|>', color='k'))
    return save(fig, f'{code}-plan')

def front_svg(kind):
    """Schematic front view (sizes in mm): Shelly front 70×70 in its frame 86×86, VIMAR plate, presence sensor 64×41."""
    two = '+' in kind; W = 157 if two else 86
    fig = plt.figure(figsize=((W + 14) * 0.02, (150 if kind == 'presence' else 100) * 0.02), facecolor='white'); ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(-W / 2 - 7, W / 2 + 7); ax.set_ylim(-50, 100 if kind == 'presence' else 50); ax.set_aspect('equal'); ax.axis('off')
    if kind == 'presence':
        ax.add_patch(Rectangle((-39.5, -41), 79, 82, fc='white', ec='#888', lw=1))
        for i, t in enumerate(('USB-C', '')):
            ax.add_patch(Rectangle((-22.5 + i * 22.5 + 1, -22), 20.5, 44, fc='#fafafa', ec='#666', lw=0.7)); ax.text(-11.25 + i * 22.5, 0, t, fontsize=5.5, ha='center', va='center', rotation=90)
        ax.add_patch(Rectangle((-32, 50), 64, 41, fc='white', ec='#333', lw=1)); ax.text(0, 70.5, 'presence\nsensor', fontsize=6, ha='center', va='center')
        ax.plot([-11.25, -11.25, 0, 0], [8, 45, 45, 50], color='#555', lw=0.8)
    else:
        ax.add_patch(Rectangle((-W / 2, -43), W, 86, fc='#fdfdfd', ec='#888', lw=1))
        for x, f in zip(([-35.5, 35.5] if two else [0]), kind.split('+')):
            ax.add_patch(Rectangle((x - 35, -35), 70, 70, fc='white', ec='#333', lw=1))
            if f in ('ws2', 'ws4'):
                ax.plot([x - 35, x + 35], [0, 0], color='#999', lw=0.6)
                for dx in ((-17.5, 17.5) if f == 'ws4' else (0,)):
                    for sg in (1, -1): ax.add_patch(Polygon([(x + dx - 5, sg * 14), (x + dx + 5, sg * 14), (x + dx, sg * 22)], closed=True, fc='#333', ec='none'))
            if f == 'ws4': ax.plot([x, x], [-35, 35], color='#999', lw=0.6)
    return save(fig, f'front-{kind}')
def front_kind(row):
    f = row['Front']
    if 'Presence' in f: return 'presence'
    ks = [{'1': 'ws1', '2': 'ws2', '4': 'ws4'}[m] for m in re.findall(r'Wall Switch (\d)', f)]
    return '+'.join(ks) if ks else None

def short(codes):
    """kid-wall-light-2, kid-wall-light-3 -> kid-wall-light-2, -3 (each a link to its place on the page)."""
    out, last = [], None
    for c in codes:
        base, num = c.rsplit('-', 1); out.append(f'[{"-" + num if base == last else c}](#{c})'); last = base
    return ', '.join(out)
def waits(cell): return '' if nothing(cell) else ', '.join(f'[{n.strip()}](../../OPEN-DECISIONS.md#d{n.strip()})' for n in cell.split(','))
def level(v): return {'sensor': 'on, brightness follows the daylight'}.get(v, v)

def page(code):
    name = ROOMS[code]; poly = POLY[name]; walls = room_walls(poly)
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]
    items = []
    for c, it in ITEMS.items():
        if not c.startswith(code + '-') or 'x' not in it: continue
        it = dict(it, code=c, st=status(c), type=re.sub(r'^[a-z]+-|-\d+$', '', c))
        if it['type'] in ('ceiling-light', 'spot', 'pendant'): it['place'] = 'ceiling'
        elif it['type'] in ('floor-lamp', 'table-lamp'): it['place'] = 'room'
        else:
            it['wall'] = min(walls, key=lambda w: abs((it['y'] if w['ax'] == 'h' else it['x']) - w['c']) + (0 if w['a'] - 3 <= along(w, it) <= w['b'] + 3 else 1e6))
            it['place'] = it['wall']['key']
        items.append(it)
    order = {w['key']: i for i, w in enumerate(walls)}; order.update(ceiling=90, room=95)
    items.sort(key=lambda it: (order[it['place']], u(it['wall'], along(it['wall'], it)) if it.get('wall') else it['x'], -it['h']))
    for i, it in enumerate(items, 1): it['num'] = i
    feeds = {}                                             # socket or box -> what it feeds
    for c, r in LIGHTS.items(): feeds.setdefault(r['Feed'], []).append(c)
    for c, r in BOXES.items():
        for m in re.findall(r'[a-z]+(?:-[a-z]+)+-\d+', r['Feed']): feeds.setdefault(m, []).append(c)

    def where(it):
        if it.get('wall'): return f"{it['h']} cm high · {reference(it['wall'], along(it['wall'], it))}"
        if it['place'] == 'ceiling': return f"{round(it['x'] - min(xs))} cm from the west wall, {round(it['y'] - min(ys))} cm from the north wall"
        return 'stands in the room'
    def photos(it): return ' · photo ' + ', '.join(f'[{p}]({PHOTOS[p]})' for p in it['photos'] if p in PHOTOS) if any(p in PHOTOS for p in it['photos']) else ''
    def block(it, mat):
        c = it['code']; L, B = LIGHTS.get(c), BOXES.get(c); o = []; stop = 'DO NOT DRILL YET · ' if it['st'] == 'wait' else ''
        if L and 'new' in L['Work']:
            fd = L['Feed']
            how = {'drywall': f"inside the hollow {hr('drywall')}", 'concrete': f"{hr('wall chasing')} in {hr('concrete')}"}.get(mat, 'wall material not known: check first')
            o += [f'<a id="{c}"></a>', f"### {it['num']} · {c} · {L['What']}", '', f"- **{stop}{hr('new outlet').capitalize()}:** {where(it)}",
                  f"- **Lamp:** {L['Product']}" + ('' if nothing(L['Bulbs']) else f" · {L['Bulbs']}")]
            if not nothing(L['Dimmed by']): o.append(f"- **Dimmed by:** {' + '.join(parts(L['Dimmed by']))}")
            o.append(f"- **Cable:** from [{fd}](#{fd}) · {how}" if fd in BOXES else f'- **Cable:** from {fd}')
            if waits(L['Waits']): o.append(f"- **Open:** {waits(L['Waits'])}")
        elif B and (not nothing(B['Front']) or 'new' in B['Work']):
            k = front_kind(B); img = [f'<img src="{front_svg(k)}" width="{150 if "+" in k else 96}" align="right" alt="front of {c}">', ''] if k else []
            kind, _, more = B['Box'].partition(', ')
            box = f"{stop}{hr('new flush box').capitalize()}" + (f', {more}' if more else '') if 'new' in B['Work'] else f'{kind.capitalize()} box' + (f' ({more})' if more else '')
            o += [f'<a id="{c}"></a>', f"### {it['num']} · {c} · {KIND.get(it['type'], it['type'])}", ''] + img + [f'- **{box}:** {where(it)}{photos(it)}']
            for col, lab in (('Front', 'Front'), ('Plate or frame', 'Frame'), ('Behind', 'Behind it')):
                if parts(B[col]): o.append(f"- **{lab}:** {' + '.join(parts(B[col]))}")
            o.append(f"- **Power:** {re.sub(r'([a-z]+(?:-[a-z]+)+-[0-9]+)', lambda m: f'[{m.group(1)}](#{m.group(1)})' if m.group(1).startswith(code + '-') else m.group(1), circ(B['Feed']))}")
            if waits(B['Waits']): o.append(f"- **Open:** {waits(B['Waits'])}")
        return o
    def line(it):
        c = it['code']; B, L = BOXES.get(c), LIGHTS.get(c); t = it['what'] or KIND.get(it['type'], it['type'])
        s = f"- <a id=\"{c}\"></a>**{it['num']} · {c}:** {L['What'] if L else t}, {where(it)}"
        if L: s += f" · {L['Product']}" + ('' if nothing(L['Bulbs']) else f" · {L['Bulbs']}") + f" · {L['Dimmed by']} · {L['Feed']}"
        if B and not nothing(B['Feed']): s += f" · circuit {circ(B['Feed'])}"
        if c in feeds: s += f' · feeds {short(feeds[c])}'
        return s + photos(it)

    stamp = datetime.date.today().isoformat()
    md = [f'# {name}', '', f'[Flat](../../README.md) › {name} · [wishes and design](../../03-design/design.md{'#' + next((v for k, v in DESIGN.items() if k.startswith(name)), '')}) · [photos of the room today](../../02-as-built/photos/{name.replace(" ", "-")})', '',
          f'*Generated on {stamp} by `scripts/rooms.py` from [lights.md](../lights.md), [boxes.md](../boxes.md) and the model. Do not edit this file.*', '', '## How it works', '']
    for c, B in BOXES.items():
        if c.startswith(code + '-') and not nothing(B['What it does']) and not nothing(B['Front']): it = next(i for i in items if i['code'] == c); md.append(f"- **[{it['num']} · {c}](#{c})** ({it['place']} wall): {B['What it does']}")
    mine = {c: L for c, L in LIGHTS.items() if c.startswith(code + '-')}
    for k in sorted({k for L in mine.values() for k in L if k.startswith('Step ')}):
        on = [c for c, L in mine.items() if not nothing(L[k]) and L[k] != 'off']
        by = {}
        for c in on: by.setdefault(level(mine[c][k]), []).append(c)
        md.append(f"- **{k}** (▲ {'once' if k == 'Step 1' else k[5:] + ' times'}): " + ' · '.join(f'{short(cs)}: {v}' for v, cs in by.items()))
    n_new = sum(it['st'] in ('new', 'wait') for it in items); n_wait = sum(it['st'] == 'wait' for it in items); n_front = sum(it['st'] == 'front' for it in items)
    md += ['', f'![Plan of the {name}]({plan_svg(code, poly, walls, items, name)})', '',
           f'**{len(items)} items:** {n_new} new outlets and boxes' + (f' ({n_wait} wait: do not drill yet)' if n_wait else '') + f' · {n_front} existing boxes get a new front · {len(items) - n_new - n_front} stay as they are.', '',
           'Numbers run clockwise from the north wall. Blue = new · blue ring = existing box, new front · grey = stays · red = do not drill yet · dashed line = the new cable in the wall (a proposal).', '']
    for w in walls:
        its = [it for it in items if it['place'] == w['key']]; info = WALLS.get((name, w['key']), {}); mat = info.get('Material', '?')
        mtxt = {'drywall': hr('drywall'), 'concrete': hr('concrete')}.get(mat, 'material not known: check on site')
        md += [f"## {w['key'].capitalize()} wall", '', ' · '.join(x for x in (f"To the {info['Other side']}" if info.get('Other side') else '', mtxt, f"{round(w['L'])} cm long") if x), '']
        if not its: md += ['Nothing on this wall.', '']; continue
        md += [f"![{w['key'].capitalize()} wall of the {name}, seen from inside the room]({wall_svg(code, w, its, mat)})", '']
        for it in its:
            b = block(it, mat)
            if b: md += b + ['']
        rest = [line(it) for it in its if not block(it, mat)]
        if rest: md += ['**Stays as it is:**', ''] + rest + ['']
    for place, title in (('ceiling', 'Ceiling'), ('room', 'In the room')):
        its = [it for it in items if it['place'] == place]
        if its:
            md += [f'## {title}', '']
            md += [x for it in its for x in (block(it, '?') + [''] if block(it, '?') else [line(it)])] + ['']
    need = {}                                              # parts of this room, added up
    def add(p, c, n=1):
        m = re.match(r'(\d+)\s*[×x]\s*(.+)', p); n, p = (n * int(m.group(1)), m.group(2)) if m else (n, p)
        if not p.startswith('(') and p != 'smart bulb': e = need.setdefault(p, [0, []]); e[0] += n; e[1].append(c) if c not in e[1] else None
    for c, L in mine.items():
        k = int(L['Lamps']); add(L['Product'], c, k)
        for p in parts(L['Bulbs']): add(p, c, k)
        for p in parts(L['Dimmed by']): add(p, c)
    for c, B in BOXES.items():
        if c.startswith(code + '-'):
            for col in ('Front', 'Behind', 'Plate or frame'):
                for p in parts(B[col]): add(p, c)
    md += ['## Parts for this room', '', '| Part | Qty | Used in |', '|---|---|---|'] + [f"| {f'[{p}]({LINK[p]})' if p in LINK else p} | {n} | {short(cs)} |" for p, (n, cs) in sorted(need.items())] + ['']
    path = os.path.join(OUT, f'{code}.gen.md'); new = '\n'.join(md)
    strip = lambda s: re.sub(r'\*Generated on \d{4}-\d\d-\d\d', '', s)
    if not os.path.exists(path) or strip(open(path, encoding='utf-8').read()) != strip(new): open(path, 'w', encoding='utf-8').write(new)   # the date changes only with the content
    print(f'{code}: {len(items)} items, {len(walls)} walls -> 05-works/rooms/{code}.gen.md')

done = {ROOMS_CODE for ROOMS_CODE, n in ROOMS.items() if any(r['room'] == n for r in list(LIGHTS.values()) + list(BOXES.values()))}
for code in (sys.argv[1:] or sorted(done)): page(code)
