#!/usr/bin/env python3
# One-time file, converts the model (.sh3d) and the tables lights.md and boxes.md into one page per room with drawings, last modified by Opus 5.5 on 2026-12-18 18:00
"""Room pages: flat -> room -> wall (north, east, south, west) -> box or light -> parts.
Reads  through data.py: 04-model/Hrneticka.sh3d (every position and size), 05-works/lights.md, 05-works/boxes.md (what each light and box is),
       05-works/smart-home.md (circuits), 05-works/README.md (table "Terms"), 06-shopping/products.md (product links), 02-as-built/README.md (table "Walls").
Writes 05-works/rooms/<room>.gen.md and the drawings 05-works/rooms/img/*.gen.svg. Nothing there is edited by hand.
Usage (repo root): <venv>/bin/python 05-works/scripts/rooms.py [room code ...]      (no code = all 11 rooms)
A number on a drawing is the item's number on the page; it runs clockwise: north, east, south, west wall, then the ceiling.
Wall material: a wall to another room of the flat is drywall, every other wall is concrete (the architect's plan); the table "Walls" overrides it.
Signs read without colour (the pages are also printed in black and white): the shape of a dot says its state, the pattern of a line says what it is.
Existing wires (the electrician, 2026-12-06): one runs straight up to the ceiling from every existing box. They are drawn, and a new outlet on a
concrete wall takes its power from the wire above its feeding box where that is a shorter cut than from the box itself."""
import sys, os, re, math, glob, datetime
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon
import data as D
from data import ROOMS, KIND, LIGHTS, BOXES, ITEMS, nothing, parts, hr, circ, aid

plt.rcParams.update({'svg.fonttype': 'none', 'svg.hashsalt': 'hrneticka', 'font.family': 'sans-serif', 'font.sans-serif': ['Helvetica', 'Arial', 'DejaVu Sans'], 'hatch.linewidth': 0.5})
OUT = os.path.join(D.W5, 'rooms'); IMG = os.path.join(OUT, 'img'); os.makedirs(IMG, exist_ok=True)
CEIL = 280; STEP = 2
SIDE = {'N': 'north', 'E': 'east', 'S': 'south', 'W': 'west'}
ENDS = {'N': ('NW', 'NE'), 'E': ('NE', 'SE'), 'S': ('SE', 'SW'), 'W': ('SW', 'NW')}   # left and right end, seen from inside the room
OUTWARD = {'N': (0, -1), 'E': (1, 0), 'S': (0, 1), 'W': (-1, 0)}
INDOOR = [n for n in ROOMS.values() if n not in D.OUTDOOR]
PHOTOS = {os.path.basename(p).split('.')[0]: os.path.relpath(p, OUT) for p in glob.glob(os.path.join(D.ROOT, '02-as-built', 'photos', '**', '*.*'), recursive=True)}
DESIGN = {}
for l in open(os.path.join(D.ROOT, '03-design', 'README.md'), encoding='utf-8'):
    if l.startswith('## '): DESIGN[l[3:].strip()] = re.sub(r'[^a-z0-9 -]', '', l[3:].strip().lower()).replace(' ', '-')
CONTROLS = ('switch', 'button', 'display', 'presence')          # the boxes a person or a sensor uses: listed under "How it works"

def link(code, here):
    r = D.room_code(code); return f"[{code}]({'' if r == here else r + '.gen.md'}#{aid(code)})"
MDLINK = re.compile(r'\[[^\]]*\]\(([^)\s]+)\)')
def linkify(text, here):
    """Every item code in a text becomes a link to its place on its room page. A Markdown link already in the text
    (written in 05-works/, one folder up) keeps its words, and a relative target gets one more '../'."""
    out, pos = [], 0
    for m in MDLINK.finditer(text):
        out.append(re.sub(D.CODE, lambda c: link(c.group(0), here) if c.group(0) in ITEMS else c.group(0), text[pos:m.start()]))
        u = m.group(1)
        out.append(m.group(0) if u.startswith(('http', '#', 'mailto')) else m.group(0)[:m.start(1) - m.start()] + '../' + u + ')')
        pos = m.end()
    out.append(re.sub(D.CODE, lambda c: link(c.group(0), here) if c.group(0) in ITEMS else c.group(0), text[pos:]))
    return ''.join(out)
def short(codes, here):
    """kid-wall-light-2, kid-wall-light-3 -> kid-wall-light-2, -3 (each a link)."""
    out, last = [], None
    for c in codes:
        base, num = c.rsplit('-', 1) if not c.endswith('box') else (c, '')
        r = D.room_code(c); out.append(f"[{'-' + num if base == last else c}]({'' if r == here else r + '.gen.md'}#{aid(c)})"); last = base
    return ', '.join(out)
def issue(n):
    """Issue number -> its file, open or done, as a link from a room page."""
    hit = glob.glob(os.path.join(D.ROOT, 'issues', f'HRN{int(n):03d}-*.md')) + glob.glob(os.path.join(D.ROOT, 'issues', 'done', f'HRN{int(n):03d}-*.md'))
    return os.path.relpath(hit[0], OUT) if hit else f'../../OPEN-DECISIONS.md#d{n}'
def waits(cell): return '' if nothing(cell) else ', '.join(f'[HRN{int(n):03d}]({issue(n.strip())})' for n in cell.split(','))
def level(v): return {'sensor': 'on, brightness follows the daylight'}.get(v, v)
def the(names): names = [f'the {n}' for n in names]; return ', '.join(names[:-1]) + (' and ' if len(names) > 1 else '') + names[-1]

# ---- the walls of a room -------------------------------------------------------------------------------------------------------
def room_walls(name):
    """Every straight wall of the room, clockwise from the north. Edges open to the other half of the Hall are marked gap; railings are left out."""
    poly, out = D.POLY[name], []
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if abs(y1 - y2) < 0.5: w = dict(side='N' if D.inside(poly, (x1 + x2) / 2, y1 + 5) else 'S', ax='h', c=y1, a=min(x1, x2), b=max(x1, x2))
        elif abs(x1 - x2) < 0.5: w = dict(side='W' if D.inside(poly, x1 + 5, (y1 + y2) / 2) else 'E', ax='v', c=x1, a=min(y1, y2), b=max(y1, y2))
        else: continue
        w['L'] = w['b'] - w['a']; w['flip'] = w['side'] in 'SW'
        if w['L'] < 25: continue
        ox, oy = OUTWARD[w['side']]; nb, near, w['seg'] = [], [], []
        for t in ([w['a'] + 5 + STEP * i for i in range(int((w['L'] - 10) // STEP) + 1)] or [(w['a'] + w['b']) / 2]):
            for d in (3, 20, 45):
                px, py = (t + ox * d, w['c'] + oy * d) if w['ax'] == 'h' else (w['c'] + ox * d, t + oy * d)
                hit = next((n for n in ROOMS.values() if n != name and D.inside(D.POLY[n], px, py)), None)
                if hit:
                    if hit not in nb: nb.append(hit)
                    near.append(d == 3); w['seg'].append((t, hit)); break
            else: near.append(False); w['seg'].append((t, None))
        sg = w['seg']; i = 0                                                           # a stretch of up to 40 cm with no room behind is where another wall meets this one
        while i < len(sg):
            j = i
            while j < len(sg) and sg[j][1] is None: j += 1
            two = [n for n in ((sg[i - 1][1] if i > 0 else None), (sg[j][1] if j < len(sg) else None)) if n]
            side = next((n for n in two if n not in INDOOR), two[0] if two else None)          # it meets an outside wall there: that one counts
            if 0 < j - i <= 40 // STEP and side:
                for k in range(i, j): sg[k] = (sg[k][0], side)
            i = max(j, i + 1)
        nb = [n for n in nb if sum(x[1] == n for x in sg) * STEP >= 30] or nb                   # a room that only touches a corner is not named
        w['nb'] = nb[::-1] if w['flip'] else nb
        w['gap'] = bool(near) and all(near) and {name, *nb} <= {'Hall', 'Corridor'}
        if name in D.OUTDOOR and not nb: continue                                      # a railing, not a wall
        w['ops'] = [o for o in D.OPENINGS if o['ax'] == w['ax'] and abs(o['c'] - w['c']) < 25 and o['b'] > w['a'] and o['a'] < w['b']]
        out.append(w)
    out.sort(key=lambda w: ('NESW'.index(w['side']), -w['a'] if w['flip'] else w['a']))
    real = [w for w in out if not w['gap']]
    for w in real:
        w['title'] = f"{SIDE[w['side']].capitalize()} wall"
    for side in 'NESW':                                                               # several walls on one side: name them by what is behind
        same = [w for w in real if w['side'] == side]
        if len(same) > 1:
            for w in same: w['title'] += ', ' + (('to ' + the(w['nb'])) if w['nb'] else 'outside')
            for t in {w['title'] for w in same}:
                dup = [w for w in same if w['title'] == t]
                if len(dup) > 1:
                    for i, w in enumerate(dup, 1): w['title'] += f' ({i})'
    for w in real:
        w['key'] = aid(w['title']); fixed = D.WALLS.get((name, w['title']), {}).get('Material')
        w['seg'] = [(t, n, fixed or ('drywall' if n in INDOOR and name in INDOOR else 'concrete')) for t, n in w['seg']]
        runs = []                                                                     # stretches of one material, in the order seen from inside
        for t, n, m in (w['seg'][::-1] if w['flip'] else w['seg']):
            if runs and runs[-1][0] == m: runs[-1][1].append(n) if n not in runs[-1][1] else None
            else: runs.append([m, [n]])
        pts = sorted((u(w, t), m) for t, n, m in w['seg']); w['mats'] = [[0, w['L'], pts[0][1]]]   # (from, to, material) in cm from the left end, seen from inside
        for (ua, ma), (ub, mb) in zip(pts, pts[1:]):
            if ma != mb: w['mats'][-1][1] = (ua + ub) / 2; w['mats'].append([(ua + ub) / 2, w['L'], mb])
        def say(m, ns):
            ns = [n for n in ns if n]; where = ('the outside wall of ' if name in D.OUTDOOR else 'to ') + the(ns) if ns else 'outside wall'
            return f"{where}: {hr(m)}"
        w['behind'] = ' · '.join(say(m, ns) for m, ns in runs); w['behind'] = w['behind'][0].upper() + w['behind'][1:]
    return out
def u(w, pos): return (w['b'] - pos) if w['flip'] else (pos - w['a'])
def mat_at(w, pos): return min(w['seg'], key=lambda s: abs(s[0] - pos))[2]          # a long wall can be drywall in one stretch and concrete in the next
def along(w, it): return it['x'] if w['ax'] == 'h' else it['y']
def reference(w, pos):
    """Nearest corner or opening edge along the wall: 'N cm from the …'."""
    left, right = ENDS[w['side']]
    cands = [(abs(pos - w['a']), f'from the {right if w["flip"] else left} corner'), (abs(w['b'] - pos), f'from the {left if w["flip"] else right} corner')]
    for o in w['ops']:                                     # beside a door or window: on which side of it
        low, high = ('west', 'east') if w['ax'] == 'h' else ('north', 'south')
        if not (o['a'] - 1 <= pos <= o['b'] + 1): cands.append((min(abs(pos - o['a']), abs(pos - o['b'])), f"{low if pos < o['a'] else high} of the {o['kind']}"))
    d, t = min(cands); return f'{round(d)} cm {t}'
def feed_code(code):
    """The code a new light or box takes its power from, if the table names one."""
    L, B = LIGHTS.get(code), BOXES.get(code)
    if L: return L['Feed'] if L['Feed'] in ITEMS else None
    m = re.search(D.CODE, B['Feed']) if B else None
    return m.group(0) if m and m.group(0) in ITEMS else None

EXIST = ('socket', 'switch', 'thermostat', 'intercom')        # the boxes that are in the wall today (the model's "as built" items)
def wires(w, items):
    """The existing wires on a wall, as the electrician says: [(cm from the left end, height of the lowest box)], one per column of boxes.
    None is drawn where a door or window is above the box."""
    cols = []
    for it in sorted((i for i in items if i['what'] and i['kind'] in EXIST), key=lambda i: u(w, along(w, i))):
        x = u(w, along(w, it))
        if cols and x - cols[-1][0] < 6: cols[-1][1] = min(cols[-1][1], it['h'])
        else: cols.append([x, it['h']])
    over = lambda x, h: any(min(u(w, o['a']), u(w, o['b'])) - 5 < x < max(u(w, o['a']), u(w, o['b'])) + 5 and o['el'] + o['h'] > h for o in w['ops'])
    return [(x, h) for x, h in cols if not over(x, h)]
def tap(w, it, items):
    """A new outlet on a concrete wall, well above its feeding box on the same wall: it takes its power from the existing wire above that box,
    at its own height. A short cut sideways replaces the long one up from the box. -> (the feed item, cm sideways), or None. items = this wall's."""
    fc = feed_code(it['code']); f = next((i for i in items if i['code'] == fc), None)
    if not f or it['st'] not in ('new', 'wait') or mat_at(w, along(w, it)) != 'concrete' or it['h'] - f['h'] < 40: return None
    a, b = u(w, along(w, f)), u(w, along(w, it))
    if abs(a - b) < 3 or not any(abs(x - a) < 6 for x, h in wires(w, items)): return None
    for o in w['ops']:                                      # a door or window between the wire and the outlet
        if o['el'] <= it['h'] <= o['el'] + o['h'] and min(a, b) < u(w, (o['a'] + o['b']) / 2) < max(a, b): return None
    return f, round(abs(a - b))

# ---- drawings ------------------------------------------------------------------------------------------------------------------
COL = {'new': ('#1f6fd1', '#1f6fd1', 'white'), 'wait': ('#fde2e0', '#d12a1f', '#a01810'), 'change': ('white', '#1f6fd1', '#1f6fd1'), 'same': ('white', '#777', '#444')}
MATCOL = {'drywall': '#1f6fd1', 'concrete': '#9a5a00', '?': '#8a3fd1'}; MATBAND = {'drywall': '#dbe7f7', 'concrete': '#ecdcc6'}; MATHATCH = {'concrete': 'xxxx'}
WIRE = dict(color='#777', lw=0.9, ls=(0, (7, 2, 1.5, 2)))     # an existing wire: grey, dash-dot
FURNLINE = dict(ec='#aaa', lw=0.8, ls=(0, (1, 2.2)))               # furniture: thin dotted, so it is not read as a cable
LEGEND = ('Filled dot = new · ring = existing, changes · small dotted ring = no work in the wall · square = do not drill yet · '
          'new cable (a proposal): thin dashed line inside drywall, thick line with ticks cut into concrete · '
          'grey dash-dot line = existing wire, as the electrician says (not measured) · small square on it = the new cable starts there')
def dot(x, y, r, st, lw=1.4, z=5):
    """The sign of an item. Its shape says the state, so it also reads on a black-and-white print:
    filled circle = new, ring = existing that changes, square = do not drill yet, small dotted ring = no work in the wall."""
    fc, ec, tc = COL[st]
    if st == 'wait': return Rectangle((x - r * 0.93, y - r * 0.93), r * 1.86, r * 1.86, fc=fc, ec=ec, lw=lw * 1.7, zorder=z)
    if st == 'same': return Circle((x, y), r * 0.82, fc=fc, ec=ec, lw=lw * 0.75, ls=(0, (1, 1.5)), zorder=z)
    return Circle((x, y), r, fc=fc, ec=ec, lw=lw * (1.8 if st == 'change' else 1), zorder=z)
def marker(ax, x, y, num, st, r=8.5, fs=7.5):
    ax.add_patch(dot(x, y, r, st)); ax.text(x, y - 0.4, str(num), ha='center', va='center', fontsize=fs, color=COL[st][2], fontweight='bold', zorder=6)
def cable(ax, xs, ys, mat, k=1.0, z=3):
    """A new cable. Thin dashed = inside drywall. Thick with cross ticks = cut into concrete. k = the size of the ticks (1 on a wall drawing in cm)."""
    col = MATCOL.get(mat, MATCOL['?'])
    if mat != 'concrete': ax.plot(xs, ys, color=col, lw=1.4, ls=(0, (5, 3)), zorder=z); return
    ax.plot(xs, ys, color=col, lw=2.6, solid_capstyle='butt', solid_joinstyle='miter', zorder=z)
    for x0, y0, x1, y1 in zip(xs, ys, xs[1:], ys[1:]):
        n = math.hypot(x1 - x0, y1 - y0)
        if n < 1e-6: continue
        dx, dy = (x1 - x0) / n, (y1 - y0) / n; m = max(1, round(n / (9 * k)))
        for i in range(m):
            cx, cy = x0 + dx * (i + 0.5) * n / m, y0 + dy * (i + 0.5) * n / m
            ax.plot([cx - dy * 3.6 * k, cx + dy * 3.6 * k], [cy + dx * 3.6 * k, cy - dx * 3.6 * k], color=col, lw=1.1, solid_capstyle='butt', zorder=z)
def save(fig, name):
    p = os.path.join(IMG, name + '.gen.svg'); fig.savefig(p, format='svg', metadata={'Date': None, 'Creator': None}); plt.close(fig)
    return 'img/' + name + '.gen.svg'

def wall_size(w, items):
    """Width and height of a wall drawing in cm of wall, and its ceiling line (an outside wall is higher than a room: the lamps there sit above 280)."""
    top = max([CEIL] + [it['h'] + 30 for it in items if it['h'] > CEIL - 12]); return w['L'] + 70, top + 78, top
def wall_svg(code, w, items):
    W, H, top = wall_size(w, items); sc = 0.0165
    fig = plt.figure(figsize=(W * sc, H * sc), facecolor='white'); draw_wall(fig.add_axes([0, 0, 1, 1]), code, w, items)
    return save(fig, f"{code}-{w['key']}")
def draw_wall(ax, code, w, items, k=1.0):
    """One wall seen from inside the room, in cm. k = text size factor (1 on the room pages; the print sheets use another scale)."""
    L = w['L']; CEIL = wall_size(w, items)[2]
    ax.set_xlim(-35, L + 35); ax.set_ylim(-50, CEIL + 28); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Rectangle((0, 0), L, CEIL, fc='#f7f5f0', ec='#444', lw=1.2))
    for u0, u1, m in w['mats']:                           # a band under the ceiling: what the wall is made of, and where that changes
        ax.add_patch(Rectangle((u0, CEIL - 7), u1 - u0, 7, fc=MATBAND.get(m, '#eee'), ec='#777', lw=0.5, hatch=MATHATCH.get(m), zorder=1))
        free, x = [], u0                                    # the word goes in the widest stretch that no door or window covers
        for a, b in sorted(sorted((u(w, max(o['a'], w['a'])), u(w, min(o['b'], w['b'])))) for o in w['ops'] if o['el'] + o['h'] > CEIL - 40):
            if a > x: free.append((x, min(a, u1)))
            x = max(x, b)
        if x < u1: free.append((x, u1))
        f0, f1 = max(free, key=lambda f: f[1] - f[0], default=(u0, u0))
        if f1 - f0 > 45: ax.text((f0 + f1) / 2, CEIL - 3.7, hr(m), ha='center', va='center', fontsize=5.5 * k, color='#222', zorder=4, bbox=dict(boxstyle='square,pad=0.15', fc=MATBAND.get(m, '#eee'), ec='none'))
    for f in D.FURN:                                       # furniture of this room that stands against this wall
        if not D.inside(D.POLY[ROOMS[code]], f['x'], f['y']): continue
        ps = [p[0] if w['ax'] == 'h' else p[1] for p in f['pts']]; qs = [p[1] if w['ax'] == 'h' else p[0] for p in f['pts']]
        if min(abs(q - w['c']) for q in qs) < 12 and max(ps) > w['a'] and min(ps) < w['b']:
            u0, u1 = sorted((u(w, max(min(ps), w['a'])), u(w, min(max(ps), w['b']))))
            ax.add_patch(Rectangle((u0, 0), u1 - u0, min(f['h'], CEIL), fc='none', **FURNLINE))
            ax.text((u0 + u1) / 2, min(f['h'], CEIL) - 9, f['label'].lower(), ha='center', va='top', fontsize=6.5 * k, color='#999')
    busy = []                                              # rectangles a name must not cover: openings, cables, markers
    for o in w['ops']:
        u0, u1 = sorted((u(w, max(o['a'], w['a'])), u(w, min(o['b'], w['b'])))); oh = min(o['h'], CEIL - o['el'])
        ax.add_patch(Rectangle((u0, o['el']), u1 - u0, oh, fc='#dbe9f5', ec='#7a9cc0', lw=0.9)); busy.append((u0, o['el'], u1, o['el'] + oh))
        if o['shutter']:
            top = o['el'] + oh; ax.add_patch(Rectangle((u0, top), u1 - u0, min(22, CEIL - top), fc='#e9e9e9', ec='#999', lw=0.7, hatch='////')); busy.append((u0, top, u1, top + 22))
            ax.text((u0 + u1) / 2, top + 11, 'shutter', ha='center', va='center', fontsize=6 * k, color='#555', bbox=dict(boxstyle='round,pad=0.1', fc='#f7f5f0', ec='none'))
        ax.text((u0 + u1) / 2, o['el'] + oh / 2, f"{o['kind']}\n{o['w']}×{round(o['h'])}", ha='center', va='center', fontsize=7 * k, color='#557', rotation=90 if u1 - u0 < 95 else 0)
    for m in range(0, int(L) + 1, 100):                    # floor ruler, metres from the left corner
        ax.plot([m, m], [0, -5], color='#888', lw=0.7); ax.text(m, -8, f'{m // 100} m', ha='center', va='top', fontsize=6.5 * k, color='#777')
    left, right = ENDS[w['side']]
    ax.text(0, CEIL + 6, f'{left} corner', fontsize=7 * k, color='#555'); ax.text(L, CEIL + 6, f'{right} corner', fontsize=7 * k, color='#555', ha='right')
    if L > 230: ax.text(L / 2, CEIL + 6, f'{round(L)} cm long · ' + ('ceiling 280 · ' if CEIL == 280 else '') + 'heights in cm, to the centre', fontsize=7 * k, color='#555', ha='center')
    pos = []
    for it in items:                                       # markers at one spot are moved apart; a thin line shows the real place
        x0, y = u(w, along(w, it)), it['h']; x = x0; step = 0
        while any(math.hypot(x - px, y - py) < 16 for px, py in pos): step += 1; x = x0 + 18 * ((step + 1) // 2) * (1 if step % 2 else -1)
        if x != x0: ax.plot([x0, x], [y, y], color='#333', lw=0.9, zorder=4); ax.add_patch(Circle((x0, y), 1.8, fc='#333', ec='none', zorder=4))
        pos.append((x, y))
    here = {it['code']: p for it, p in zip(items, pos)}
    for x, h in wires(w, items):                           # the existing wire above every existing box, up to the ceiling
        ax.plot([x, x], [h, CEIL - 7], zorder=2, **WIRE); busy.append((x - 2, h, x + 2, CEIL - 7))
    for it, (uu, hh) in zip(items, pos):                   # the new cable from the feeding socket or box (a proposal), between the dots as drawn
        if it['st'] not in ('new', 'wait'): continue
        fc = feed_code(it['code']); mat = mat_at(w, along(w, it)); col = MATCOL.get(mat, MATCOL['?']); t = tap(w, it, items)
        if t:                                              # from the existing wire above the feeding box: a short cut sideways
            us = u(w, along(w, t[0])); cable(ax, [us, uu], [hh, hh], mat)
            ax.add_patch(Rectangle((us - 3.6, hh - 3.6), 7.2, 7.2, fc='white', ec='#222', lw=1.2, zorder=4)); busy.append((min(us, uu) - 5, hh - 5, max(us, uu) + 5, hh + 5))
        elif fc in here:
            us, sh = here[fc]
            block = [o for o in w['ops'] if o['el'] <= sh and min(us, uu) < u(w, (o['a'] + o['b']) / 2) < max(us, uu)]
            yy = min(max(o['el'] + o['h'] for o in block) + 15, CEIL - 12) if block else sh
            if abs(us - uu) < 3 and any(abs(px - uu) < 9 and min(sh, hh) + 5 < py < max(sh, hh) - 5 for px, py in pos):   # a dot in between: the cable passes beside it
                d = min((11, -11), key=lambda d: (not 0 < uu + d < L, sum(abs(px - uu - d) < 10 and min(sh, hh) < py < max(sh, hh) for px, py in pos)))
                xs, ys = [us, us + d, uu + d, uu], [sh, sh + (12 if hh > sh else -12), hh - (12 if hh > sh else -12), hh]
            else: xs, ys = [us, us, uu, uu], [sh, yy, yy, hh]
            cable(ax, xs, ys, mat)
            busy += [(min(a, b) - 3, min(c, d2) - 3, max(a, b) + 3, max(c, d2) + 3) for a, b, c, d2 in zip(xs, xs[1:], ys, ys[1:])]
        elif fc and it['code'] in LIGHTS and hh > 60:
            cable(ax, [uu, uu], [30, hh], mat); busy.append((uu - 3, 30, uu + 3, hh))
            ax.text(uu, 24, f'from {fc}', fontsize=6.5 * k, ha='center', va='top', color=col)
    busy += [(x - 9, y - 9, x + 9, y + 9) for x, y in pos]
    for it, (x, y) in zip(items, pos):                     # the name goes where it covers least: right, left, below or above the marker
        marker(ax, x, y, it['num'], it['st'], fs=7.5 * k)
        t = f"{KIND.get(it['kind'], it['kind'])} · {it['h']}"; wd = 4.2 * len(t) + 6
        spots = [((x + 11, y - 6, x + 11 + wd, y + 6), x + 12, y - 0.4, 'left'), ((x - 11 - wd, y - 6, x - 11, y + 6), x - 12, y - 0.4, 'right'),
                 ((x - wd / 2, y - 22, x + wd / 2, y - 10), x, y - 16, 'center'), ((x - wd / 2, y + 10, x + wd / 2, y + 22), x, y + 16, 'center')]
        for dy in (16, -16, 28, -28):                      # in a crowd: also the four corners, and one line further up or down
            spots += [((x + 7, y + dy - 6, x + 7 + wd, y + dy + 6), x + 8, y + dy, 'left'), ((x - 7 - wd, y + dy - 6, x - 7, y + dy + 6), x - 8, y + dy, 'right')]
        def cost(r, n): return n + (1000 if r[0] < -33 or r[2] > L + 33 or r[1] < 2 or r[3] > CEIL - 7 else 0) + sum(max(0, min(r[2], b[2]) - max(r[0], b[0])) * max(0, min(r[3], b[3]) - max(r[1], b[1])) for b in busy)
        r, tx, ty, ha = min(spots, key=lambda sp: cost(sp[0], spots.index(sp)))
        ax.text(tx, ty, t, fontsize=6.5 * k, va='center', ha=ha, color='#333', zorder=6); busy.append(r)

def plan_svg(code, name, walls, items):
    poly = D.POLY[name]; xs, ys = [p[0] for p in poly], [p[1] for p in poly]; x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    sc = 0.0125 if x1 - x0 < 500 else 0.0105
    fig = plt.figure(figsize=((x1 - x0 + 190) * sc, (y1 - y0 + 150) * sc), facecolor='white'); ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(x0 - 95, x1 + 95); ax.set_ylim(y1 + 75, y0 - 75); ax.set_aspect('equal'); ax.axis('off')
    out = name in D.OUTDOOR
    ax.add_patch(Polygon(poly, closed=True, fc='#fbfaf7', ec='#999' if out else '#333', lw=1.2 if out else 3.5, ls=(0, (6, 3)) if out else '-', joinstyle='miter'))
    for f in D.FURN:
        if D.inside(poly, f['x'], f['y']):
            ax.add_patch(Polygon(f['pts'], closed=True, fc='none', **FURNLINE))
            ax.text(f['x'], f['y'], f['label'].lower(), ha='center', va='center', fontsize=6.5, color='#aaa')
    simple = len([w for w in walls if not w['gap']]) <= 4
    for w in walls:
        line = lambda a, b, **k: ax.plot(*(([a, b], [w['c']] * 2) if w['ax'] == 'h' else ([w['c']] * 2, [a, b])), **k)
        if w['gap']: line(w['a'], w['b'], color='#fbfaf7', lw=4.5, zorder=2); line(w['a'], w['b'], color='#999', lw=1, ls=(0, (4, 3)), zorder=2); continue
        if out: line(w['a'], w['b'], color='#333', lw=3.5, solid_capstyle='butt', zorder=2)
        for o in w['ops']: line(max(o['a'], w['a']), min(o['b'], w['b']), color='#8fb4dc', lw=5.5, solid_capstyle='butt', zorder=3)
        if not simple and w['L'] < 90: continue
        mid = (w['a'] + w['b']) / 2; other = ', '.join(w['nb']); ox, oy = OUTWARD[w['side']]
        lab = (f"{SIDE[w['side']].capitalize()} wall" + (f'\n({other})' if other else '')) if simple else (other or 'outside')
        off = (34 if other else 24) if simple else 16
        ax.text(*((mid, w['c'] + oy * off) if w['ax'] == 'h' else (w['c'] + ox * off, mid)), lab, ha='center', va='center', fontsize=8 if simple else 6.5, color='#333' if simple else '#777',
                rotation=0 if w['ax'] == 'h' else 90)
    groups = []                                            # items at one spot share one marker
    for it in items:
        px, py = it['x'], it['y']
        if it.get('wall'):                                 # pull wall items a little into the room
            w = it['wall']; ox, oy = OUTWARD[w['side']]
            px, py = (px, w['c'] - oy * 17) if w['ax'] == 'h' else (w['c'] - ox * 17, py)
        g = next((g for g in groups if math.hypot(g['x'] - px, g['y'] - py) < 30 and bool(g['its'][0].get('wall')) == bool(it.get('wall'))), None)
        if g: g['its'].append(it)
        else: groups.append(dict(x=px, y=py, its=[it]))
    for g in groups:
        nums = sorted(i['num'] for i in g['its']); st = next(s for s in ('wait', 'new', 'change', 'same') if any(i['st'] == s for i in g['its']))
        if len(nums) == 1: marker(ax, g['x'], g['y'], nums[0], st, r=11, fs=7.5)
        else:
            fc, ec, tc = COL[st]; t = f'{nums[0]}–{nums[-1]}' if nums == list(range(nums[0], nums[-1] + 1)) else ' '.join(map(str, nums))
            ax.text(g['x'], g['y'], t, ha='center', va='center', fontsize=7.5, color=tc, fontweight='bold', zorder=6,
                    bbox=dict(boxstyle='square,pad=0.35' if st == 'wait' else 'round,pad=0.35', fc=fc, ec=ec, lw={'wait': 2.4, 'change': 2.4, 'same': 1.0}.get(st, 1.4), ls=(0, (1, 1.5)) if st == 'same' else '-'))
        names = [i['code'].split('-', 1)[1] for i in g['its'] if i['kind'] in ('switch', 'display', 'button')]; w = g['its'][0].get('wall')
        if names and w:                                    # the switches by name, so "How it works" can be found on the plan
            dx, dy, ha, va = {'W': (22, 0, 'left', 'center'), 'E': (-22, 0, 'right', 'center'), 'N': (0, 20, 'center', 'top'), 'S': (0, -20, 'center', 'bottom')}[w['side']]
            ax.text(g['x'] + dx, g['y'] + dy, ', '.join(names), ha=ha, va=va, fontsize=7.5, color='#1f6fd1', fontweight='bold', zorder=6, bbox=dict(boxstyle='round,pad=0.15', fc='white', ec='none', alpha=0.85))
    ax.plot([x0, x0 + 100], [y1 + 58] * 2, color='k', lw=2); ax.text(x0 + 50, y1 + 52, '1 m', ha='center', fontsize=7.5)
    ax.annotate('N', xy=(x1 + 70, y0 - 60), xytext=(x1 + 70, y0 - 8), ha='center', fontsize=10, fontweight='bold', arrowprops=dict(arrowstyle='-|>', color='k'))
    return save(fig, f'{code}-plan')

MODS = (('09066', 'p'), ('09062', 's'), ('09008', 'b'), ('09041', 'x'), ('switch', 'r'))   # a part of the column "Front" -> its sign on a VIMAR plate
MODLABEL = {'p': '09066', 's': '09062', 'b': '09008', 'x': 'blank', 'r': 'stays'}
SHELLY = (('2PM', 'black', '#222222', '⚫'), ('Dimmer', 'green', '#3c9a3c', '🟢'), ('1PM Mini', 'red', '#c0302a', '🔴'),
          ('i4', 'orange', '#f08a1c', '🟠'), ('RGBW', 'yellow', '#f2d21b', '🟡'))           # the colour of each Shelly module's box (Shelly page)
def behind(code):
    """[(short name, colour name, hex, emoji, how many)] of the Shelly modules behind a box, from the column "Behind" of boxes.md;
    a '→ light: part' (a wall-light dimmer behind its feeding socket) counts too. [] = nothing behind."""
    B = BOXES.get(code); out = []
    for p in parts(B['Behind']) if B else []:
        n, p = D.qty(p.split(': ', 1)[-1] if p.startswith('→') else p)
        for k, col, hx, em in SHELLY:
            if k in p: out.append((k, col, hx, em, n)); break
        else:
            if 'LPV' in p or 'power supply' in p: out.append(('24 V supply', 'grey', '#aaaaaa', '▫️', n))
    merged = {}
    for k, col, hx, em, n in out: merged[k] = (k, col, hx, em, merged.get(k, (0,) * 5)[4] + n)
    return list(merged.values())
PLATE = {1: 82, 2: 82, 3: 118, 4: 142}                                                     # mm wide for a box of so many modules, as in the model
def front_kind(code):
    """What the front of a box looks like. A switch box: 'vimar-' and one letter per module, left to right as in the column "Front"
    (p = two push-buttons, s = shutter push-buttons, b = one push-button, x = blank cover, r = a switch that stays)."""
    B = BOXES.get(code)
    if not B: return None
    f = B['Front']
    if D.kind(code) == 'switch':
        ms = ''
        for p in parts(f):
            n, p = D.qty(p); ms += next((l for k, l in MODS if k in p), '') * n
        return 'vimar-' + ms if ms else None
    return 'presence' if 'Presence' in f else 'display' if 'Display' in f else 'buttons' if '09066' in f else 'cover' if code.endswith('box') else None
def module(ax, m, x, y, ec='#333', ink='#333', fc='#fafafa', lw=0.9):
    """One VIMAR module (22.5 mm wide, 45 high) with its centre at x, y, in mm."""
    ax.add_patch(Rectangle((x - 10.75, y - 22), 21.5, 44, fc=fc, ec=ec, lw=lw))
    if m in 'ps':                                                                          # two buttons, one above the other
        ax.plot([x - 10.75, x + 10.75], [y, y], color=ec, lw=lw * 0.7)
        for sgn in (1, -1):
            ax.add_patch(Polygon([(x - 5, y + 8 * sgn), (x + 5, y + 8 * sgn), (x, y + 16 * sgn)], closed=True, fc=ink, ec='none'))
            if m == 's': ax.add_patch(Rectangle((x - 1.6, y + (3 if sgn > 0 else -8)), 3.2, 5, fc=ink, ec='none'))     # shutter buttons: arrows with a stem
    elif m == 'b': ax.add_patch(Circle((x, y), 4, fc=ink, ec='none'))
    elif m == 'r': ax.plot([x - 5, x + 5], [y + 13, y + 13], color=ink, lw=1.4)             # a rocker: the switch that is there today
def front_svg(kind):
    """Schematic front view (sizes in mm): a VIMAR plate with its modules, presence sensor 41×64 stuck on the blank half beside its USB-C outlet, display 178×87, blank cover 160×100."""
    ms = kind[6:] if kind.startswith('vimar-') else ''
    W, H0, H1 = {'presence': (86, -50, 50), 'display': (190, -55, 55), 'cover': (170, -60, 60), 'buttons': (130, -50, 50)}.get(kind, (PLATE.get(len(ms), 142), -50, 50))
    fig = plt.figure(figsize=((W + 14) * 0.02, (H1 - H0) * 0.02), facecolor='white'); ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(-W / 2 - 7, W / 2 + 7); ax.set_ylim(H0, H1); ax.set_aspect('equal'); ax.axis('off')
    if kind == 'presence':                                                              # HRN040 B: the sensor is stuck on the blank half
        ax.add_patch(Rectangle((-41, -41), 82, 82, fc='white', ec='#888', lw=1))
        for i, t in enumerate(('USB-C', 'blank')):
            ax.add_patch(Rectangle((-22.5 + i * 22.5 + 1, -22), 20.5, 44, fc='#fafafa', ec='#666', lw=0.7)); ax.text(-11.25 + i * 22.5, 0, t, fontsize=5.5, ha='center', va='center', rotation=90)
        ax.add_patch(Rectangle((0, -32), 41, 64, fc='none', ec='#333', lw=1, ls='--')); ax.text(20.5, 36, 'sensor stuck here', fontsize=5, ha='center', va='bottom', color='#333')
    elif kind == 'display':
        ax.add_patch(Rectangle((-89, -43.5), 178, 87, fc='#222', ec='#111', lw=1)); ax.add_patch(Rectangle((-80, -36), 160, 72, fc='#3a3f47', ec='none'))
        ax.text(0, 0, 'wall display', fontsize=6.5, ha='center', va='center', color='white')
    elif kind == 'cover':
        ax.add_patch(Rectangle((-80, -50), 160, 100, fc='white', ec='#555', lw=1)); ax.text(0, 0, 'blank white cover\n24 V inside', fontsize=6, ha='center', va='center', color='#666')
    elif kind == 'buttons':
        ax.add_patch(Rectangle((-60, -40), 120, 80, fc='white', ec='#888', lw=1)); ax.add_patch(Circle((11, 0), 19, fc='#fafafa', ec='#666', lw=0.7))
        module(ax, 'p', -22.5, 0); ax.text(11, 0, 'socket', fontsize=5.5, ha='center', va='center', color='#666')
    else:                                                                                  # a VIMAR plate: the modules side by side, in the middle
        ax.add_patch(Rectangle((-W / 2, -41), W, 82, fc='#fdfdfd', ec='#888', lw=1))
        for i, m in enumerate(ms):
            x = (i - (len(ms) - 1) / 2) * 22.5; module(ax, m, x, 0, ink='#333' if m != 'x' else '#bbb', ec='#333' if m != 'x' else '#aaa')
            ax.text(x, -32, MODLABEL[m], fontsize=4.6, ha='center', va='center', color='#555')
    return save(fig, f'front-{kind}'), round((W + 14) * 1.1)

PHASES = ('**Two phases** ([HRN047](../../issues/HRN047-works-in-two-phases-before-and-after.md)). **Now, before the technical inspection** ("tehnički pregled"): '
          'new boxes in drywall, a few new outlets in concrete, a blue wire (neutral) to every switch box, a blank cover ("slijepa maska") on every new box; '
          'old switches and sockets stay. **After the inspection:** the outlets marked AFTER THE INSPECTION, every Shelly, VIMAR front, power supply and LED strip.')

# ---- one page ------------------------------------------------------------------------------------------------------------------
def room_items(code):
    """The walls of a room and its items, each on its wall (or the ceiling, or free in the room), numbered clockwise."""
    walls = room_walls(ROOMS[code]); real = [w for w in walls if not w['gap']]
    items = []
    for c, it in ITEMS.items():
        if D.room_code(c) != code or 'x' not in it: continue
        it = dict(it, code=c, st=D.work(c), kind=D.kind(c))
        near = [(abs((it['y'] if w['ax'] == 'h' else it['x']) - w['c']), i) for i, w in enumerate(real) if w['a'] - 5 <= along(w, it) <= w['b'] + 5]
        if it['kind'] in ('ceiling-light', 'spot', 'pendant'): it['place'] = 'ceiling'
        elif it['kind'] in ('floor-lamp', 'table-lamp') or not near or min(near)[0] > 75: it['place'] = 'room'
        else: it['wall'] = real[min(near)[1]]; it['place'] = it['wall']['title']
        row = LIGHTS.get(c) or BOXES.get(c) or {}                                  # HRN047: new outlets in concrete wait for the technical inspection,
        it['later'] = bool(it['st'] == 'new' and it.get('wall') and mat_at(it['wall'], along(it['wall'], it)) == 'concrete'   # unless the electrician
                           and not row.get('Work', '').startswith('now'))                                                     # does it now ('now:')
        items.append(it)
    order = {w['title']: i for i, w in enumerate(real)}; order.update(ceiling=90, room=95)
    items.sort(key=lambda it: (order[it['place']], u(it['wall'], along(it['wall'], it)) if it.get('wall') else it['x'], -it['h']))
    for i, it in enumerate(items, 1): it['num'] = i
    return walls, real, items

def page(code):
    name = ROOMS[code]; poly = D.POLY[name]; walls, real, items = room_items(code)
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]
    feeds = {}                                             # socket or box -> what it feeds
    for c, r in LIGHTS.items():
        if r['Feed'] in ITEMS: feeds.setdefault(r['Feed'], []).append(c)
    for c, r in BOXES.items():
        for m in re.findall(D.CODE, r['Feed']): feeds.setdefault(m, []).append(c)

    def where(it):
        if it.get('wall'): return f"{it['h']} cm high · {reference(it['wall'], along(it['wall'], it))}"
        if it['place'] == 'ceiling':
            wst = max((w['c'] for w in real if w['side'] == 'W' and w['a'] <= it['y'] <= w['b'] and w['c'] < it['x']), default=None)
            nth = max((w['c'] for w in real if w['side'] == 'N' and w['a'] <= it['x'] <= w['b'] and w['c'] < it['y']), default=None)
            return f"{round(it['x'] - wst)} cm from the west wall, {round(it['y'] - nth)} cm from the north wall" if wst is not None and nth is not None else 'on the ceiling'
        return 'stands in the room'
    def photos(it): return ' · photo ' + ', '.join(f'[{p}]({PHOTOS[p]})' for p in it['photos'] if p in PHOTOS) if any(p in PHOTOS for p in it['photos']) else ''
    def block(it):
        c = it['code']; L, B = LIGHTS.get(c), BOXES.get(c); o = []; stop = 'DO NOT DRILL YET · ' if it['st'] == 'wait' else 'AFTER THE INSPECTION · ' if it.get('later') else ''
        mat = mat_at(it['wall'], along(it['wall'], it)) if it.get('wall') else '?'
        if L and it['st'] in ('new', 'wait', 'change'):
            fd = L['Feed']
            how = {'drywall': f"inside the hollow {hr('drywall')}", 'concrete': f"{hr('wall chasing')} in {hr('concrete')}"}.get(mat, 'wall material not known: check first')
            o += [f'<a id="{aid(c)}"></a>', f"### {it['num']} · {c} · {L['What']}", '',
                  f"- **{stop}{hr('new outlet').capitalize() if 'new' in L['Work'] else 'Existing outlet'}:** {where(it)}",
                  f"- **Lamp:** {L['Product']}" + (f" × {L['Lamps']}" if L['Lamps'] != '1' else '') + ('' if nothing(L['Bulbs']) else f" · {L['Bulbs']}")]
            d = L['Dimmed by']
            if d.startswith('→'): o.append(f"- **Dimmed by:** the device of {link(d[1:].strip(), code)}")
            elif not nothing(d): o.append(f"- **Dimmed by:** {' + '.join(parts(d))}" + (' · [which wire into which screw](../wiring.md)' if any(D.bought(p) for p in parts(d)) else ''))
            tp = tap(it['wall'], it, [i for i in items if i['place'] == it['place']]) if it.get('wall') else None
            if tp: o.append(f"- **Cable:** from the existing wire above {link(fd, code)}, {tp[1]} cm sideways at the height of the outlet · {how} · the joint: [rules](../README.md#rules)")
            elif 'new' in L['Work']: o.append(f"- **Cable:** from {link(fd, code)} · {how}" if fd in ITEMS else f'- **Cable:** {linkify(circ(fd), code)}')
            elif not nothing(fd): o.append(f'- **Feed:** {linkify(circ(fd), code)}')
            if waits(L['Waits']): o.append(f"- **Open:** {waits(L['Waits'])}")
        elif B and it['st'] != 'same':
            k = front_kind(c); img = []
            if k: src, wpx = front_svg(k); img = [f'<img src="{src}" width="{wpx}" align="right" alt="front of {c}">', '']
            head, _, more = B['Box'].partition(', ') if not B['Box'].startswith(('new:', 'existing:')) else B['Box'].partition(': ')
            more = linkify(more, code)
            box = f"{stop}{hr('new flush box').capitalize()}" + (f', {more}' if more else '') if 'new' in B['Work'] else 'Existing box' + (f' ({more})' if more else '')
            o += [f'<a id="{aid(c)}"></a>', f"### {it['num']} · {c} · {KIND.get(it['kind'], it['kind'])}", ''] + img + [f'- **{box}:** {where(it)}{photos(it)}']
            if not nothing(B['What it does']): o.append(f"- **What it does:** {linkify(B['What it does'], code)}")
            if 'new' in B['Work'] and mat != '?': o.append(f"- **Wall:** {hr(mat)}")
            for col, lab in (('Front', 'Front'), ('Frame and box', 'Frame and box'), ('Behind', 'Behind it')):
                if not parts(B[col]): continue
                dots = {k: em for k, _, _, em, _ in behind(c)} if col == 'Behind' else {}
                nice = lambda p: f"{p.split(': ', 1)[1]} of {p[1:].split(': ', 1)[0].strip()}" if p.startswith('→') and ': ' in p else p
                ps = [next((f'{em} ' for k, em in dots.items() if k in p), '') + nice(p) for p in parts(B[col])]
                o.append(f"- **{lab}:** {' + '.join(ps)}" + (' · [which module is which](https://zsvedic.github.io/Hrneticka-flat/05-works/shelly-modules.html) · [which wire into which screw](../wiring.md)' if col == 'Behind' else ''))
            o.append(f"- **Power:** {linkify(circ(B['Feed'] if not re.fullmatch(r'F\d+', B['Feed']) else 'circuit ' + B['Feed']), code)}")
            if c in feeds: o.append(f'- **Feeds:** {short(feeds[c], code)}')
            if waits(B['Waits']): o.append(f"- **Open:** {waits(B['Waits'])}")
        return o
    def line(it):
        c = it['code']; B, L = BOXES.get(c), LIGHTS.get(c); t = it['what'] or KIND.get(it['kind'], it['kind'])
        s = f"- <a id=\"{aid(c)}\"></a>**{it['num']} · {c}:** {L['What'] if L else t}, {where(it)}"
        if L:
            d = L['Dimmed by']; d = f'dimmed at {link(d[1:].strip(), code)}' if d.startswith('→') else d
            s += ''.join(f' · {x}' for x in (L['Product'], L['Bulbs'], d, linkify(circ(L['Feed']), code)) if not nothing(x) and x != '(model only)')
            if waits(L['Waits']): s += f" · open: {waits(L['Waits'])}"
        if B and not nothing(B['Feed']): s += ' · ' + (f"circuit {circ(B['Feed'])}" if re.fullmatch(r'F\d+', B['Feed']) else linkify(circ(B['Feed']), code))
        if B and waits(B['Waits']): s += f" · open: {waits(B['Waits'])}"
        if c in feeds: s += f' · feeds {short(feeds[c], code)}'
        return s + photos(it)

    folder = name.replace(' ', '-'); folder = folder if os.path.isdir(os.path.join(D.ROOT, '02-as-built', 'photos', folder)) else ''
    md = [f'# {name}', '', f"[Flat](../../README.md) › {name} · [wishes and design](../../03-design/README.md#{next((v for k, v in DESIGN.items() if k.startswith(name)), '')}) · "
          f"[photos of the flat today](../../02-as-built/photos/{folder})", '',
          f'*Generated on {datetime.date.today().isoformat()} by `scripts/rooms.py` from [lights.md](../lights.md), [boxes.md](../boxes.md) and the model. Do not edit this file.*', '', PHASES, '', '## How it works', '']
    if name in D.INTRO: md += [linkify(D.INTRO[name], code), '']
    for it in items:
        B = BOXES.get(it['code'])
        if B and it['kind'] in CONTROLS and not nothing(B['What it does']):
            md.append(f"- **[{it['num']} · {it['code']}](#{aid(it['code'])})** ({it['place'].split(',')[0].lower()}): {linkify(B['What it does'], code)}")
    mine = {c: L for c, L in LIGHTS.items() if D.room_code(c) == code}
    steps = []                                                             # (column, text); steps with the same lights become one line
    for k in sorted({k for L in mine.values() for k in L if k.startswith('Step ')}):
        by = {}
        for c, L in mine.items():
            if not nothing(L[k]) and L[k] != 'off': by.setdefault(level(L[k]), []).append(c)
        if by: steps.append((k, ' · '.join(f'{short(cs, code)}: {v}' for v, cs in by.items())))
    times = lambda n: 'once' if n == '1' else n + ' times'
    while steps:
        same = [s for i, s in enumerate(steps) if all(t[1] == steps[0][1] for t in steps[:i + 1])]; steps = steps[len(same):]
        n1, n2 = same[0][0].split()[1], same[-1][0].split()[1]
        head = f"**{same[0][0]}** (▲ {times(n1)})" if len(same) == 1 else f"**Steps {n1} to {n2}** ({', '.join(' '.join(s[0].split()[2:]) for s in same)}; ▲ {times(n1)} to {times(n2)})"
        md.append(f'- {head}: {same[0][1]}')
    n_new = sum(it['st'] in ('new', 'wait') for it in items); n_wait = sum(it['st'] == 'wait' for it in items); n_ch = sum(it['st'] == 'change' for it in items); n_later = sum(bool(it.get('later')) for it in items)
    md += ['', f'![Plan of the {name}]({plan_svg(code, name, walls, items)})', '',
           f"**{len(items)} item{'s' if len(items) != 1 else ''}:** {n_new} new outlets and boxes" + (f' ({n_wait} wait: do not drill yet)' if n_wait else '') + (f' ({n_later} after the technical inspection)' if n_later else '') + f' · {n_ch} existing ones change · {len(items) - n_new - n_ch} need no work in the wall.', '',
           f"Numbers run clockwise from the north wall. {LEGEND.replace('drywall', hr('drywall')).replace('cut into concrete', hr('wall chasing') + ' in ' + hr('concrete'))}.", '']
    empty = []
    for w in real:
        its = [it for it in items if it['place'] == w['title']]
        if not its: empty.append('the ' + w['title'][0].lower() + w['title'][1:]); continue
        md += [f"## {w['title']}", '', f"{w['behind']} · {round(w['L'])} cm long", '',
               f"![{w['title']} of the {name}, seen from inside]({wall_svg(code, w, its)})", '']
        for it in its:
            b = block(it)
            if b: md += b + ['']
        rest = [line(it) for it in its if not block(it)]
        if rest: md += ['**No work in the wall:**', ''] + rest + ['']
    if empty: md += [f"**Nothing on:** {'; '.join(empty)}.", '']
    for place, title in (('ceiling', 'Ceiling'), ('room', 'In the room')):
        its = [it for it in items if it['place'] == place]
        if its: md += [f'## {title}', ''] + [x for it in its for x in (block(it) + [''] if block(it) else [line(it)])] + ['']
    need = D.needs(code)
    if need:
        md += ['## Parts for this room', '', 'Added up for the whole flat: [shopping list](../../06-shopping/shopping-list.gen.md).', '', '| Part | Qty | Used in |', '|---|---|---|']
        for p, uses in sorted(need.items()):
            P = D.PRODUCTS.get(p, {}); md.append(f"| {f'[{p}]({P['Link']})' if P.get('Link', '').startswith('http') else p} | {sum(n for c, n in uses)} | {short([c for c, n in uses], code)} |")
        md.append('')
    path = os.path.join(OUT, f'{code}.gen.md'); new = D.terms_once('\n'.join(md))
    strip = lambda s: re.sub(r'\*Generated on \d{4}-\d\d-\d\d', '', s)
    if not os.path.exists(path) or strip(open(path, encoding='utf-8').read()) != strip(new): open(path, 'w', encoding='utf-8').write(new)   # the date changes only with the content
    print(f'{code}: {len(items)} items, {len(real)} walls -> 05-works/rooms/{code}.gen.md')

if __name__ == '__main__':
    for code in (sys.argv[1:] or list(ROOMS)): page(code)
    for x in D.check(): print('WARNING:', x)
    n = D.counts(); print(f"points for the electrician: {n['new']} new + {n['wait']} waiting + {n['change']} existing that change = {sum(n.values())}")
