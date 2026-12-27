# One-time file, converts the model and the rows of lights.md, boxes.md and wiring.md to the print file (first page, a sheet per wall, one wiring page), last modified by Opus 5.6 on 2026-12-27 16:00
"""The print file: 05-works/print.gen.pdf, all A4 landscape (Zel, 2026-12-27, HRN055: no cut-outs, big text, everything about a wall on its sheet).
1. First page: how to use it, the modules, the walls cut into concrete, the list of sheets with a small plan.
2. Wall sheets: one per wall that has work on it. The wall with a number and a height at every point, and one row per point:
   where · now (box and wires) · later (front, buttons) · the module behind · what works without Wi-Fi.
   Boxes: the columns "Now" and "Later" of boxes.md. Lights: made from their row in lights.md. A point with no work is only a grey mark.
3. Wiring: one page, a card per Shelly module, from the column "Short" of the tables in wiring.md, and its rules.
The top 15 mm of a page stay empty for the tape. No text is under 10 pt, except the date line and the names on the small plan.
Warnings: a text that does not fit, a label that covers another one, and modules in "Later" that differ from "Behind".
Usage (repo root): <venv>/bin/python 05-works/scripts/sheets.py     (needs matplotlib; run rooms.py first)"""
import os, re, glob, itertools, collections, datetime
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['figure.max_open_warning'] = 0
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle, Circle, Polygon
import data as D, rooms as R, wiring as Wr
from data import ROOMS, KIND, LIGHTS, BOXES

MM = 1 / 25.4; W, H, X0, X1, TOP = 297, 210, 10, 287, 17
NAR = ['Arial Narrow', 'Helvetica Neue', 'Arial', 'DejaVu Sans']; SAN = ['Arial', 'Helvetica', 'DejaVu Sans']
_stamps = [m.group(1) for f in glob.glob(os.path.join(D.W5, 'rooms', '*.gen.md')) for m in [re.search(r'Generated on (\d{4}-\d\d-\d\d)', open(f, encoding='utf-8').read())] if m]
TODAY = max(_stamps) if _stamps else datetime.date.today().isoformat()      # the date of the newest room page: the file changes only when a room changes
BLUE, RED, OKC, NOC = '#1f6fd1', '#c0281e', '#1c7a35', '#a01810'
MOD = {'2PM': '#222222', 'Dimmer': '#3c9a3c', '1PM Mini': '#c0302a', 'i4': '#f08a1c', 'RGBW': '#f2d21b', '24 V supply': '#bbbbbb'}
FULL = {'2PM': 'Shelly 2PM Gen4', 'Dimmer': 'Shelly Dimmer Gen3', '1PM Mini': 'Shelly 1PM Mini Gen4', 'i4': 'Shelly i4 Gen4', 'RGBW': 'Shelly Plus RGBW PM', '24 V supply': 'Mean Well LPV'}
C = dict(no=X0 + 4, where=X0 + 10, box=X0 + 73, front=X0 + 138, line=X0 + 165, mod=X0 + 209, wifi=X0 + 241); LH = 4.95
WARN = []; NUM = {}; SHOWN = collections.Counter()                          # NUM: code -> (number on its wall, sheet, room)
def warn(t): WARN.append(t); print('WARNING:', t)

# ---- text and signs ------------------------------------------------------------------------------------------------------------
def page():
    fig = plt.figure(figsize=(W * MM, H * MM), dpi=72, facecolor='white'); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off')
    return fig, ax
def t(ax, x, y, s, fs=11.5, wt='normal', c='#111', ha='left', f=NAR, **k): return ax.text(x, y, s, fontsize=fs, fontweight=wt, color=c, ha=ha, va='center', fontfamily=f, **k)
_fig, _ax = page(); _fig.set_dpi(720); _ren = _fig.canvas.get_renderer(); _wd = {}
def wd(s, fs=11.5, wt='normal', f=NAR):
    """Width of a text in mm."""
    k = (s, fs, wt, f[0])
    if k not in _wd: q = t(_ax, 0, 0, s, fs, wt, f=f); _wd[k] = q.get_window_extent(_ren).width / 720 * 25.4; q.remove()
    return _wd[k]
def wrap(s, room, fs=11.5, wt='normal'):
    out = ['']
    for w in s.split(' '):
        n = (out[-1] + ' ' + w).strip()
        if wd(n, fs, wt) <= room or not out[-1]: out[-1] = n
        else: out.append(w)
    for l in out:
        if wd(l, fs, wt) > room + 0.3: warn(f'too wide: "{l}"')
    return out
def mark(ax, x, y, ok, s=0.95):
    """Tick or cross, drawn: it reads in black and white."""
    if ok: ax.plot([x - 1.7 * s, x - 0.5 * s, x + 1.9 * s], [y, y + 1.4 * s, y - 1.6 * s], color=OKC, lw=2.2, solid_capstyle='round')
    else:
        for a in (1, -1): ax.plot([x - 1.4 * s, x + 1.4 * s], [y - 1.4 * s * a, y + 1.4 * s * a], color=NOC, lw=2.0, solid_capstyle='round')
def dot(ax, x, y, it, r=3.9, fs=12.5, z=8):
    ax.add_patch(R.dot(x, y, r, it['st'], lw=1.3, z=z)); t(ax, x, y + 0.1, str(it['num']), fs, 'bold', R.COL[it['st']][2], 'center', SAN, zorder=z + 1)
def moddot(ax, x, y, m): ax.add_patch(Circle((x + 1.6, y), 1.7, fc=MOD[m], ec='#333', lw=0.5))
def ref(code, n):
    """A code in a text -> its number on this sheet, or with the sheet it is on. A light on the ceiling keeps its code."""
    if code not in NUM: return code
    k, s = NUM[code]; return str(k) if s == n else f'{k} on sheet {s}' if s else code
def refm(s, n):
    """The same in the column 'Behind it': short."""
    return re.sub(rf'(, in| of) ({D.CODE})', lambda m: f'{m.group(1)} {NUM[m.group(2)][0]}' if NUM[m.group(2)][1] == n else f', sheet {NUM[m.group(2)][1]}', s)
def refs(s, n): return re.sub(D.CODE, lambda m: ref(m.group(0), n), s)

# ---- what a row says -----------------------------------------------------------------------------------------------------------
def working(code):
    """Does a wall light work from a button without Wi-Fi? Only if buttons are wired to its own dimmer."""
    return any(B['Feed'] == f'wired to the dimmer of {code}' for B in BOXES.values())
def short_mod(p): return next((k for k, v in FULL.items() if v in p), None)
def row(it, w, its):
    """(name, code line, now [(text, bold)], front picture, later [(button, text, module, module text, wifi)])."""
    c = it['code']; L, B = LIGHTS.get(c), BOXES.get(c); st = it['st']; later = []
    stop = 'DO NOT DRILL YET'
    if st == 'wait':
        ws = [x.strip() for x in (L or B)['Waits'].split(',') if x.strip() not in ('', '–', '16')]; stop += f" (HRN{int(ws[0]):03d})" if ws else ''
    if B:
        now = [x.strip() for x in B['Now'].split(';')] if not D.nothing(B['Now']) else []
        if not now: warn(f'{c}: no text in the column "Now" of boxes.md'); now = ['–']
        if st == 'wait': now.insert(0, stop)
        k = R.front_kind(c) or ''; pic = k[6:] if k.startswith('vimar-') else 'p' + 'r' * ('09203' in B['Front']) if it['kind'] == 'button' else {'presence': 'usb', 'display': 'display', 'cover': 'cover'}.get(k, 'cover' if it['kind'] == 'box' else 'cable' if it['kind'] == 'cable-end' else 'socket2' if 'double' in B['Box'] + B['Front'] else 'socket')
        nb = 0; got = collections.Counter()
        for l in [x.strip() for x in B['Later'].split(';')] if not D.nothing(B['Later']) else []:
            txt, m, wifi = [x.strip() for x in l.split(' = ')]; m = '' if D.nothing(m) else m; key = next((q for q in MOD if m.startswith(q)), None)
            if m and not key: warn(f'{c}: module "{m}" in "Later" is not known')
            if key and ', in ' not in m: got[key] += 1
            b = ''
            if set(pic) <= set('spxbr') and pic and not txt.startswith(('no button', 'Narrow')) and 'spb'.find(pic[min(nb, len(pic) - 1)]) >= 0 or txt.startswith('Balcony'): nb += 1; b = str(nb)
            later.append((b, txt, key, m, wifi))
        if nb == 1: later = [('', *l[1:]) for l in later]                      # one button needs no number
        want = collections.Counter()
        for p in D.parts(B['Behind']):
            n, q = D.qty(p.split(': ', 1)[-1] if p.startswith('→') else p); want[short_mod(q)] += n
        for l, r in LIGHTS.items():                                          # a light's module that sits in this box (the Balcony lantern)
            if r['Feed'].startswith(c + ' ') and 'sits in that box' in r['Feed']: want[short_mod(r['Dimmed by'])] += 1
        if got != want: warn(f'{c}: "Later" has {dict(got)}, "Behind" has {dict(want)}')
        SHOWN.update(got)
        return KIND.get(it['kind'], it['kind']), now, pic, later
    fd, d = L['Feed'], L['Dimmed by']; tgt = d[1:].strip() if d.startswith('→') else None; thin = '24 V box' in fd or 'RGBW' in LIGHTS.get(fd, {}).get('Dimmed by', '')
    tp = R.tap(w, it, its)
    now = [{'new': 'AFTER THE INSPECTION: new outlet' if it.get('later') else 'NEW outlet', 'wait': stop, 'change': 'Existing outlet', 'same': 'No work in the wall'}[st]]
    if tp: now += [f'Cable from the wire above {tp[0]["code"]}, {tp[1]} cm away']
    elif st == 'same': now += [f'Power from {fd}'] if fd in D.ITEMS else []
    elif st == 'change': now += [f'Cable from {tgt}, always on until then']
    else: now += [f"{'Thin 24 V cable' if thin else 'Cable'} from {fd}"]
    if st == 'change': now[-1] = f'Its cable starts at {tgt}'
    what = re.split(r'[,:;(.]', L['What'])[0].strip(); what = what[0].upper() + what[1:]
    prod = '' if L['Product'].startswith('(') else re.split(r',', L['Product'])[0].replace(' 95575', '').replace(' 7844/EW', '').replace(' 7843E/EW', '') + (f" × {L['Lamps']}" if L['Lamps'] != '1' else '')
    own = [short_mod(p) for p in D.parts(d)] if not tgt else []; ok = 'yes' if working(c) else 'no'
    boxed = next((b for b, B2 in BOXES.items() if any(p.startswith(f'→ {c}:') for p in D.parts(B2['Behind']))), None)
    if boxed: mods = [(own[0], f'{own[0]}, in {boxed}')]
    elif tgt:
        src = [short_mod(p) for p in D.parts(BOXES[tgt]['Behind'] if tgt in BOXES else LIGHTS[tgt]['Dimmed by'])]; m = next(x for x in src if x != '24 V supply'); mods = [(m, f'{m}, in {tgt}' if tgt in BOXES else f'{m} of {tgt}')]
    else: mods = [(m, m) for m in own]; SHOWN.update(own)
    lines = wrap(what, C['mod'] - C['line'] - 1.5) + ([prod] if prod else [])
    for i in range(max(len(lines), len(mods))):
        m = mods[i] if i < len(mods) else (None, ''); later.append(('', lines[i] if i < len(lines) else '', m[0], m[1], ok if i == 0 else '–'))
    pic = {'picture-light': 'lamp', 'wall-light': 'updown', 'led-strip': 'strip', 'mirror-light': 'mirror'}.get(it['kind'], 'cable')
    return KIND.get(it['kind'], it['kind']), now, pic, later
def shown(it):
    """Does a point get a row? Everything with work, and every point with a module of its own."""
    L, B = LIGHTS.get(it['code']), BOXES.get(it['code'])
    return it['st'] != 'same' or bool(B and D.parts(B['Behind'])) or bool(L and it['kind'] == 'led-strip' and not L['Dimmed by'].startswith('→'))

def front(ax, k, x, yc, ht):
    """A small picture of the front."""
    box = lambda a, b, w, h, fc='white', **q: ax.add_patch(Rectangle((a, b), w, h, fc=fc, ec='#333', lw=0.9, **q)); s = ht / 45
    if k and set(k) <= set('spxbr'):
        n = len(k); s = min(s, 25 / (23 * n))
        for i, m in enumerate(k):
            cx = x + (i + 0.5) * 23 * s; box(cx - 10.75 * s, yc - 22 * s, 21.5 * s, 44 * s, '#eee' if m == 'x' else 'white')
            if m in 'sp':
                ax.plot([cx - 10.75 * s, cx + 10.75 * s], [yc, yc], color='#333', lw=0.6)
                for g in (1, -1):
                    ax.add_patch(Polygon([(cx - 5.5 * s, yc - 8 * s * g), (cx + 5.5 * s, yc - 8 * s * g), (cx, yc - 17 * s * g)], fc='#222'))
                    if m == 's': ax.add_patch(Rectangle((cx - 1.8 * s, yc - 8 * s if g > 0 else yc + 3 * s), 3.6 * s, 5 * s, fc='#222'))
            elif m == 'b': ax.add_patch(Circle((cx, yc), 3.2 * s, fc='#222'))
            elif m == 'r':                                                    # the narrow socket, or the switch that stays
                for g in (-1, 1): ax.add_patch(Circle((cx, yc + 6 * s * g), 2.2 * s, fc='#222'))
    elif k == 'display': box(x, yc - ht * .4, ht * 1.65, ht * .8, '#333')
    elif k == 'cover': box(x, yc - ht * .4, ht * 1.3, ht * .8); t(ax, x + ht * .65, yc, '24 V', 10, ha='center')
    elif k == 'usb': box(x, yc - ht / 2, ht * .5, ht); box(x + ht * .16, yc - ht * .1, ht * .18, ht * .2, '#222'); box(x + ht * .5, yc - ht * .68, ht * .9, ht * 1.36, '#ddd')
    elif k in ('socket', 'socket2'):
        for i in range(1 + (k == 'socket2')):
            cx = x + ht * (.5 + 1.05 * i); box(cx - ht / 2, yc - ht / 2, ht, ht); ax.add_patch(Circle((cx, yc), ht * .36, fc='none', ec='#222', lw=0.8))
            for g in (-1, 1): ax.add_patch(Circle((cx + g * ht * .14, yc), ht * .045, fc='#222'))
    elif k == 'lamp': box(x, yc - ht * .1, ht * 1.9, ht * .2, '#fff3c0')
    elif k == 'strip': box(x, yc - ht * .06, ht * 2.6, ht * .12, '#fff3c0')
    elif k == 'mirror': box(x, yc - ht / 2, ht, ht, '#eef4fa'); box(x + ht * .12, yc - ht * .38, ht * .76, ht * .1, '#fff3c0')
    elif k == 'updown':
        for g in (1, -1): ax.add_patch(Polygon([(x + ht * .3, yc - ht * .15 * g), (x + ht * .7, yc - ht * .15 * g), (x + ht, yc - ht * .62 * g), (x, yc - ht * .62 * g)], fc='#fff3c0', ec='#999', lw=0.5))
        box(x + ht * .3, yc - ht * .22, ht * .4, ht * .44, '#444')
    elif k == 'cable': ax.plot([x, x + ht * .5, x + ht], [yc, yc - ht * .2, yc], color='#222', lw=2); ax.plot([x + ht, x + ht * 1.25], [yc, yc], color='#b5651d', lw=1.4)

# ---- the wall drawing ----------------------------------------------------------------------------------------------------------
SIZE = {'switch': (14.2, 8.2), 'socket': (8.2, 8.2), 'box': (16, 10), 'display': (17.8, 8.7), 'picture-light': (6, 4), 'led-strip': (12, 4), 'shelf-light': (5, 4), 'mirror-light': (8, 8)}
WORD = {'presence': 'sensor', 'display': 'display', 'picture-light': 'light', 'wall-light': 'light', 'mirror-light': 'mirror', 'cable-end': 'cable', 'button': 'bed buttons', 'shelf-light': 'LED puck'}
def routes(w, its):
    """New cables on this wall: (list of u, list of heights, material, item, starts at an existing wire?)."""
    out = []; here = {i['code']: (R.u(w, R.along(w, i)), i['h']) for i in its}
    for it in its:
        if it['st'] not in ('new', 'wait'): continue
        uu, hh = here[it['code']]; fc = R.feed_code(it['code']); mat = R.mat_at(w, R.along(w, it)); tp = R.tap(w, it, its)
        if tp: out.append(([here[fc][0], uu], [hh, hh], mat, it, True)); continue
        if fc not in here: continue
        us, sh = here[fc]
        block = [o for o in w['ops'] if o['el'] <= sh and min(us, uu) < R.u(w, (o['a'] + o['b']) / 2) < max(us, uu)]
        yy = min(max(o['el'] + o['h'] for o in block) + 15, R.CEIL - 12) if block else sh
        near = lambda x: sum(abs(p[0] - x) < 9 and min(sh, hh) + 5 < p[1] < max(sh, hh) - 5 for p in here.values())
        if abs(us - uu) < 9 and near(uu):                                     # another point in between: the cable passes beside it
            shut = lambda x: any(min(R.u(w, o['a']), R.u(w, o['b'])) < x < max(R.u(w, o['a']), R.u(w, o['b'])) for o in w['ops'])
            d = min((13, -13, 7, -7), key=lambda d: (not 0 < uu + d < w['L'] or shut(uu + d), near(uu + d))); g = 9 if hh > sh else -9
            out.append(([us, us + d, us + d, uu], [sh, sh + g, hh - g, hh], mat, it, False))
        elif it['kind'] == 'display' and sh < hh: out.append(([us, us, uu, uu], [sh, sh - 16, sh - 16, hh], mat, it, False))   # under the 24 V box beside the socket
        else: out.append(([us, us, uu, uu], [sh, yy, yy, hh], mat, it, False))
    return out
def overlap(a, b): return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
def crosses(p, q, r):
    """Length share of the segment p-q inside the rectangle r (sampled)."""
    n = max(24, int(max(abs(q[0] - p[0]), abs(q[1] - p[1])) / 2)); return sum(r[0] < p[0] + (q[0] - p[0]) * i / n < r[2] and r[1] < p[1] + (q[1] - p[1]) * i / n < r[3] for i in range(n + 1)) / (n + 1)
def place(todo, plates, lines, words, bound):
    """Where each label goes: tried around its point, the set with the least covering wins (coordinate descent, no chance in it)."""
    cand = []
    for x, y, wl, dotted in todo:
        cs = []
        for dx, dy, sd in itertools.product((5.5, 8, 11, 15, 20, 26, 33, 41), (0, 4, -4, 8, -8, 12, -12, 17, -17, 23, -23, 30, -30), (1, -1)):
            cx = x + sd * dx if dotted else x + sd * (dx - 3); r = (cx - 4.4, y + dy - 4.4, cx + wl, y + dy + 4.4) if sd > 0 else (cx - wl, y + dy - 4.4, cx + 4.4, y + dy + 4.4)
            if not dotted: r = (cx, y + dy - 2.4, cx + wl, y + dy + 2.4) if sd > 0 else (cx - wl, y + dy - 2.4, cx, y + dy + 2.4)
            c = 0.5 * dx + 0.75 * abs(dy) + (1e4 if r[0] < bound[0] or r[2] > bound[2] or r[1] < bound[1] or r[3] > bound[3] else 0)
            c += sum(20 * overlap(r, p) for p in plates) + sum(4 * overlap(r, p) for p in words) + sum(max(k * crosses(p, q, r), 0.3 * k * (crosses(p, q, r) > 0)) for p, q, k in lines)
            c += sum(60 * (crosses((x, y), (cx, y + dy), p) > 0) for p in plates if not (p[0] <= x <= p[2] and p[1] <= y <= p[3]))
            cs.append((c, r, cx, y + dy, sd))
        cand.append(sorted(cs, key=lambda q: q[0])[:90])
    pick = [c[0] for c in cand]
    def pair(i, a, j, b): return 30 * overlap(a[1], b[1]) + 60 * (crosses(todo[i][:2], (a[2], a[3]), b[1]) > 0) + 60 * (crosses(todo[j][:2], (b[2], b[3]), a[1]) > 0)
    best = None
    for start in range(6):
        pick = [c[min(start * (1 + i % 3), len(c) - 1)] for i, c in enumerate(cand)]
        for _ in range(12):
            old = list(pick)
            for i in range(len(cand)): pick[i] = min(cand[i], key=lambda a: a[0] + sum(pair(i, a, j, pick[j]) for j in range(len(cand)) if j != i))
            if pick == old: break
        tot = sum(p[0] for p in pick) + sum(pair(i, pick[i], j, pick[j]) for i in range(len(pick)) for j in range(i))
        if best is None or tot < best[0]: best = (tot, list(pick))
    return best[1]

def wall_sheet(code, w, its, n, last):
    fig, ax = page(); name = f"{ROOMS[code]} · {w['title']}"; rows = [(it, *row(it, w, its)) for it in its if shown(it)]
    # ---- the head
    out = ROOMS[code] in D.OUTDOOR; sub = f'Seen from {"the " + ROOMS[code].lower() if out else "inside"}. Sizes in cm, to the centre. Codes start with "{code}-".'; room = X1 - X0 - wd(f'Sheet {n}', 14, 'bold', SAN) - 10 - wd(sub, 10.5)
    fs = next((f for f in (20, 19, 18, 17, 16, 15, 14, 13) if wd(name, f, 'bold', SAN) <= room), 13)
    t(ax, X0, TOP + 3, name, fs, 'bold', f=SAN); t(ax, X0 + wd(name, fs, 'bold', SAN) + 5, TOP + 3.4, sub, 10.5, c='#333'); t(ax, X1, TOP + 3, f'Sheet {n}', 14, 'bold', ha='right', f=SAN)
    # ---- the rows, measured first: the drawing takes what is left
    body = []
    for it, kind, now, pic, later in rows:
        nl = [(l, i == 0) for i, s in enumerate(now) for l in wrap(refs(s, n), C['front'] - C['box'] - 2, wt='bold' if i == 0 else 'normal')]
        ll = []
        for b, s, m, mt, wifi in later:
            for i, l in enumerate(wrap(refs(s, n), C['mod'] - C['line'] - (4 if b else 0) - 1.5)): ll.append((b if i == 0 else None, l, m if i == 0 else None, refm(mt, n) if i == 0 else '', wifi if i == 0 else '–', bool(b)))
        body.append((it, kind, nl, pic, ll, max(2, len(nl), len(ll))))
    tall = sum(b[5] * LH + 1.7 for b in body); CE = max([R.CEIL] + [i['h'] + 20 for i in its if i['h'] > R.CEIL - 12]); WY = TOP + 10.5; free = 202.5 - tall - 11 - WY; wide = X1 - 44 - X0
    N = next((s for s in (20, 25, 30, 35, 40, 45, 50, 60, 70) if w['L'] * 10 / s <= wide - (0 if w['L'] > 330 else 62) + (6 if w['L'] > 850 else 0) and CE * 10 / s <= free), None)
    if not N: warn(f'sheet {n}: the rows leave no room for the drawing'); N = 80
    K = 10 / N; WL = w['L'] * K; WX = X0 + 0.5 if WL > wide - 62 else X0 + (wide - WL) / 2; px = lambda q: WX + q * K; py = lambda h: WY + (CE - h) * K; BAND = 5
    ax.add_patch(Rectangle((px(0), WY), WL, CE * K, fc='#faf8f4', ec='#333', lw=1.3))
    for a, b, m in w['mats']: ax.add_patch(Rectangle((px(a), WY), (b - a) * K, BAND, fc=R.MATBAND[m], ec='#777', lw=0.5, hatch=R.MATHATCH.get(m)))
    words = []; ops = []
    for o in w['ops']:
        a, b = sorted((R.u(w, max(o['a'], w['a'])), R.u(w, min(o['b'], w['b'])))); top = min(o['el'] + o['h'], CE); ops.append((a, b)); mid = px((a + b) / 2)
        ax.add_patch(Rectangle((px(a), py(top)), (b - a) * K, (top - o['el']) * K, fc='#e3edf6', ec='#7a9cc0', lw=1)); rot = 90 if (b - a) * K < wd(o['kind'], 11) + 2 else 0
        yy = py(o['el'] + (top - o['el']) / 2); t(ax, mid, yy, o['kind'], 11, c='#557', ha='center', rotation=rot); q = wd(o['kind'], 11) / 2; words.append((mid - q, yy - 2.4, mid + q, yy + 2.4) if not rot else (mid - 2.4, yy - q, mid + 2.4, yy + q))
        if o['shutter'] and CE - top > 8:
            ax.add_patch(Rectangle((px(a), WY), (b - a) * K, (CE - top) * K, fc='#e9e9e9', ec='#999', lw=0.7, hatch='////')); q = max(2.7, (CE - top) * K / 2)
            t(ax, mid, WY + q, 'shutter', 10.5, c='#444', ha='center', bbox=dict(boxstyle='square,pad=0.1', fc='white', ec='none'))
    for a, b, m in w['mats']:                                                 # the word goes in the widest free stretch of the band; on a narrow wall beside it
        cuts = [a] + [v for o in sorted(ops) for v in (min(max(o[0], a), b), min(max(o[1], a), b))] + [b]; f = max(zip(cuts[::2], cuts[1::2]), key=lambda g: g[1] - g[0]); s = D.hr(m)
        bb = dict(boxstyle='square,pad=0.12', fc=R.MATBAND[m], ec='none')
        if (f[1] - f[0]) * K > wd(s, 10.5, 'bold') + 1: t(ax, px((f[0] + f[1]) / 2), WY + BAND / 2, s, 10.5, 'bold', '#222', 'center', bbox=bb, zorder=5)
        elif len(w['mats']) == 1: t(ax, px(w['L']) + 2, WY + BAND / 2, s, 10.5, 'bold', '#222', bbox=bb); words.append((px(w['L']) + 2, WY, px(w['L']) + 2 + wd(s, 10.5, 'bold'), WY + 5))
        else: warn(f'sheet {n}: no room for the word {m}')
    U = lambda i: R.u(w, R.along(w, i)); lines = []; seen = set()
    for x, h in R.wires(w, its): ax.plot([px(x)] * 2, [py(h), WY + BAND], zorder=2, **R.WIRE); lines.append(((px(x), py(h)), (px(x), WY + BAND), 25)); seen.add('wire')
    for us, hs, mat, it, tapped in routes(w, its):
        xs, ys = [px(q) for q in us], [py(q) for q in hs]; seen.add(mat)
        if mat == 'concrete': R.cable(ax, xs, ys, mat, k=0.32)
        else: ax.plot(xs, ys, color=RED if it['st'] == 'wait' else BLUE, lw=1.8, ls=(0, (4, 2)), zorder=3)
        if tapped: ax.add_patch(Rectangle((xs[0] - 1.2, ys[0] - 1.2), 2.4, 2.4, fc='white', ec='#222', lw=1.1, zorder=4)); seen.add('tap')
        lines += [(p, q, 55) for p, q in zip(zip(xs, ys), list(zip(xs, ys))[1:])]
    for q in [0, w['L']] + [v for o in ops for v in o]: lines.append(((px(q), WY), (px(q), py(0)), 130))      # a label does not stand on an edge
    # ---- the points: a plate at true size, and a numbered dot beside it on a thin line
    plates, todo, spot = [], [], {}
    for it in its:
        a, b = SIZE.get(it['kind'], (8.2, 8.2)); x, y = px(U(it)), py(it['h'])
        if it['kind'] == 'socket' and re.search('double|4 modules', (BOXES.get(it['code']) or {}).get('Box', '') + (BOXES.get(it['code']) or {}).get('Front', '')): a = 14.2
        a, b = max(a * K, 1.6), max(b * K, 1.4); st = it['st']; twin = spot.get((round(x), round(y)))
        if not twin: ax.add_patch(Rectangle((x - a / 2, y - b / 2), a, b, fc={'same': '#ddd', 'wait': '#f6b8b2', 'new': BLUE}.get(st, 'white'), ec={'same': '#777', 'wait': RED}.get(st, BLUE), lw=1.2, zorder=5)); plates.append((x - a / 2, y - b / 2, x + a / 2, y + b / 2))
        spot[(round(x), round(y))] = it; wo = WORD.get(it['kind'], KIND.get(it['kind'], it['kind'])); big = shown(it); wo += '' if big else f" ({it['num']})"      # its number: a cable may start there
        todo.append((x, y, (5 + wd(wo, 11) + 2 + wd(str(it['h']), 13, 'bold', SAN)) if big else wd(wo, 10.5) + 0.5, big, it, wo))
    bound = (X0 - 1, WY + BAND + 0.3, X1 - 45, py(0) + 0.5); done = place([q[:4] for q in todo], plates, lines, words, bound); bg = dict(boxstyle='square,pad=0.08', fc='#faf8f4', ec='none')
    for (x, y, wl, big, it, wo), (_, r, cx, cy, sd) in zip(todo, done):
        ha = 'left' if sd > 0 else 'right'; inside = px(0) < r[0] and r[2] < px(w['L']) and not any(px(a) < r[2] and r[0] < px(b) for a, b in ops); bb = bg if inside else None
        if big or abs(cy - y) > 3 or abs(cx - x) > 6: ax.plot([x, cx], [y, cy], color='#333' if big else '#999', lw=0.8, zorder=4)
        if not big: t(ax, cx + 0.3 * sd, cy, wo, 10.5, c='#555', ha=ha, bbox=bb, zorder=6); continue
        dot(ax, cx, cy, it); t(ax, cx + 5 * sd, cy, wo, 11, ha=ha, zorder=7, bbox=bb); t(ax, cx + (7 + wd(wo, 11)) * sd, cy, str(it['h']), 13, 'bold', ha=ha, f=SAN, zorder=7, bbox=bb)
    for i, j in itertools.combinations(range(len(done)), 2):
        if overlap(done[i][1], done[j][1]) > 1: warn(f"sheet {n}: the labels of {todo[i][4]['code']} and {todo[j][4]['code']} overlap")
    for q, p in zip(todo, done):
        if p[0] >= 1e4: warn(f"sheet {n}: no room for the label of {q[4]['code']}")
        for pl in plates:
            if overlap(p[1], pl) > 1.5: warn(f"sheet {n}: the label of {q[4]['code']} covers a point")
    for m in range(0, int(w['L']) + 1, 100): ax.plot([px(m)] * 2, [py(0), py(0) + 1.2], color='#555', lw=0.8); t(ax, px(m), py(0) + 3.2, f'{m // 100} m', 10, c='#555', ha='center')
    # ---- the signs used on this sheet, on the right
    x = X1 - 42; y = WY + 2.5; t(ax, x, y, 'Signs', 11.5, 'bold'); sts = {i['st'] for i in its if shown(i)}; step = min(6.2, (CE * K - 4) / 11)
    for st, s in (('new', 'new'), ('change', 'existing, changes'), ('wait', 'do not drill yet')):
        if st in sts: y += step; ax.add_patch(R.dot(x + 2.2, y, 2.1, st, lw=1)); t(ax, x + 6, y, s, 11)
    if any(not shown(i) for i in its) or 'same' in sts: y += step; ax.add_patch(Rectangle((x + 0.6, y - 1.5), 3, 3, fc='#ddd', ec='#777')); t(ax, x + 6, y, 'no work', 11)
    if 'drywall' in seen: y += step; ax.plot([x, x + 4.6], [y, y], color=BLUE, lw=1.8, ls=(0, (2.5, 1.3))); t(ax, x + 6, y, 'new cable', 11)
    if 'concrete' in seen: y += step; R.cable(ax, [x, x + 4.6], [y, y], 'concrete', k=0.32); t(ax, x + 6, y, 'new cable, cut in', 11)
    if 'wire' in seen: y += step; ax.plot([x, x + 4.6], [y, y], **R.WIRE); t(ax, x + 6, y, 'existing wire', 11)
    if 'tap' in seen: y += step; ax.add_patch(Rectangle((x + 1.1, y - 1.2), 2.4, 2.4, fc='white', ec='#222', lw=1.1)); t(ax, x + 6, y, 'joint with that wire', 11)
    y += step; mark(ax, x + 2.2, y, 1); t(ax, x + 6, y, 'works without Wi-Fi', 11); y += step; mark(ax, x + 2.2, y, 0); t(ax, x + 6, y, 'needs Wi-Fi', 11)
    if y > py(0) + 4: warn(f'sheet {n}: the signs run into the table')
    # ---- one row per point
    y = py(0) + 8.4
    for a, s in ((C['where'], 'Where'), (C['box'], 'Now: box and wires'), (C['front'], 'Later: front and buttons, left to right'), (C['mod'], 'Behind it'), (C['wifi'], 'Without Wi-Fi')): t(ax, a, y, s, 11, 'bold', '#333')
    y += 2.7; ax.plot([X0, X1], [y, y], color='#333', lw=1)
    for it, kind, nl, pic, ll, m in body:
        rh = m * LH + 1.7; yc = y + rh / 2; at = lambda j, k: yc + (j - (k - 1) / 2) * LH
        if it['st'] == 'wait': ax.add_patch(Rectangle((X0, y), X1 - X0, rh, fc='#fdeeec', ec='none', zorder=0))
        dot(ax, C['no'], yc, it); nm = kind.upper().replace('LED STRIP', 'LED STRIP'); t(ax, C['where'], at(0, 2), nm, 11.5, 'bold'); sc = it['code'].split('-', 1)[1].replace(': 24 V box', '')
        if it['kind'] == 'box': sc = 'of ' + ref(it['code'].split(':')[0], n)
        t(ax, C['where'] + wd(nm, 11.5, 'bold') + 1.8, at(0, 2), sc, 11, c='#444'); num, rest = R.reference(w, R.along(w, it)).split(' cm ', 1); a = C['where']
        for s, fs, wt, f in ((str(it['h']), 13, 'bold', SAN), ('high', 11, 'normal', NAR), (num, 13, 'bold', SAN), (rest, 11, 'normal', NAR)):
            t(ax, a, at(1, 2), s, fs, wt, f=f); a += wd(s, fs, wt, f) + (2.6 if s == 'high' else 1.2)
        if a > C['box'] + 0.5: warn(f"sheet {n}: \"Where\" of {it['code']} is too wide")
        for j, (s, bold) in enumerate(nl): t(ax, C['box'], at(j, len(nl)), s, 11.5, 'bold' if bold else 'normal', '#111' if not bold else NOC if it['st'] == 'wait' or it.get('later') else BLUE if it['st'] == 'new' else '#111')
        front(ax, pic, C['front'], yc, 11.2 if pic and set(pic) <= set('spxbr') else 8)
        for j, (b, s, mod, mt, wifi, ind) in enumerate(ll):
            yy = at(j, len(ll))
            if b: t(ax, C['line'], yy, b, 11.5, 'bold', f=SAN)
            t(ax, C['line'] + (4 if ind else 0), yy, s)
            if mod:
                moddot(ax, C['mod'], yy, mod); t(ax, C['mod'] + 4.4, yy, mt)
                if C['mod'] + 4.4 + wd(mt) > C['wifi'] - 0.5: warn(f"sheet {n}: \"Behind it\" of {it['code']} is too wide: {mt}")
            if not D.nothing(wifi):
                mark(ax, C['wifi'] + 2, yy, wifi != 'no')
                if wifi not in ('yes', 'no'):
                    t(ax, C['wifi'] + 6, yy, wifi)
                    if C['wifi'] + 6 + wd(wifi) > X1 + 0.5: warn(f"sheet {n}: too wide: {wifi}")
        y += rh; ax.plot([X0, X1], [y, y], color='#999', lw=0.6)
    if y > 203: warn(f'sheet {n}: the table ends at {y:.0f} mm')
    foot(ax, 'New cable lines are a proposal: the electrician picks the real route.' if seen & {'drywall', 'concrete'} else ''); return fig
def foot(ax, s=''): t(ax, X0, 205.8, s, 10, c='#333'); t(ax, X1, 205.8, f'Hrnetička flat · {TODAY}', 9, c='#666', ha='right')

# ---- first page ------------------------------------------------------------------------------------------------------------------
USE = ('Stick each sheet on its wall. A number in the drawing = the row below it.',
       '**Now** (before the inspection): only the boxes and wires. Every new box gets a blank cover.',
       '**Later** (after the inspection): fronts, Shelly modules, power supplies, lights.',
       '**Red square:** do not drill yet.',
       'A wire runs straight up from every existing box. Find it with a detector before you drill.',
       'New cable in concrete: a new channel, not the old pipe. Beside a socket: a new round box.')
MODS = (('2PM', 'shutters / bathroom lights'), ('Dimmer', 'lamps that dim'), ('1PM Mini', 'fans, Balcony lantern / mirrors'), ('i4', 'only reads buttons'), ('RGBW', 'LED strips, picture lights (24 V)'), ('24 V supply', 'power for the RGBW'))
def rich(ax, x, y, s, room, fs=12):
    """A line with **bold** words, wrapped. -> the next y."""
    lines = [[]]; cx = 0
    for i, part in enumerate(s.split('**')):
        for wrd in part.split():
            wt = 'bold' if i % 2 else 'normal'; q = wd(wrd + ' x', fs, wt) - wd('x', fs, wt)
            if cx + wd(wrd, fs, wt) > room: lines.append([]); cx = 0
            if lines[-1] and lines[-1][-1][1] == wt: lines[-1][-1][0] += ' ' + wrd
            else: lines[-1].append([wrd, wt])
            cx += q
    for k, l in enumerate(lines):
        cx = x; y += fs * 0.45 * (k > 0)
        for run, wt in l: t(ax, cx, y, run, fs, wt); cx += wd(run + ' x', fs, wt) - wd('x', fs, wt)
    return y + fs * 0.45 + 1.5
def cover(index, chased, none):
    fig, ax = page(); t(ax, X0, TOP + 3, 'Hrnetička flat: one sheet per wall', 20, 'bold', f=SAN); y = TOP + 15; A = 128
    def head(s, x=X0): nonlocal y; t(ax, x, y, s, 14, 'bold', f=SAN); y += 7.5
    head('How to use')
    for i, s in enumerate(USE, 1): t(ax, X0, y, str(i), 12, 'bold', f=SAN); y = rich(ax, X0 + 6, y, s, A - 6)
    y += 4; head('Modules behind the fronts')
    for m, s in MODS: moddot(ax, X0, y, m); t(ax, X0 + 6, y, m, 12, 'bold'); t(ax, X0 + 30, y, s, 12); t(ax, X0 + A - 8, y, f'{SHOWN[m]} ×', 12, ha='right'); y += 6.2
    y += 4; head('Cut into concrete: repair before painting')
    for s, wall, later in chased: t(ax, X0, y, f'Sheet {s}', 12, 'bold'); t(ax, X0 + 17, y, wall + (' (after the inspection)' if later else ''), 12); y += 6.2
    if y > 203: warn('first page: too long on the left')
    x = 152; y = TOP + 15; head('Sheets', x); cols = 2; items = [(ROOMS[c], f'{v[0]}–{v[-1]}' if len(v) > 1 else str(v[0])) for c, v in index.items() if v] + [('Wiring', 'last page')]; half = (len(items) + 1) // 2
    for i, (r, s) in enumerate(items): xx = x + 68 * (i // half); yy = y + 6.2 * (i % half); t(ax, xx, yy, r, 12); t(ax, xx + 38, yy, s, 12, 'bold')
    y += 6.2 * half + 1; n = D.counts()
    y = rich(ax, x, y, f"**{sum(n.values())} points:** {n['new']} new, {n['change']} existing that change, {n['wait']} do not drill yet.", X1 - x)
    if none: y = rich(ax, x, y - 1, 'No sheet = no work: ' + ', '.join(none) + '.', X1 - x)
    polys = [(nm, D.POLY[nm]) for nm in ROOMS.values()]; xs = [p[0] for _, pl in polys for p in pl]; ys = [p[1] for _, pl in polys for p in pl]; y += 2
    k = min((X1 - x - 10) / (max(xs) - min(xs)), (203 - y) / (max(ys) - min(ys))); at = lambda q: (x + (q[0] - min(xs)) * k, y + (q[1] - min(ys)) * k)
    code = {v: c for c, v in ROOMS.items()}
    for nm, pl in polys:
        o = nm in D.OUTDOOR; ax.add_patch(Polygon([at(q) for q in pl], closed=True, fc='none' if o else '#fbfaf7', ec='#999' if o else '#333', lw=0.7 if o else 1.1, ls=(0, (4, 2)) if o else '-')); a = [q[0] for q in pl]; b = [q[1] for q in pl]
        v = index.get(code[nm]); cx, cy = at(((min(a) + max(a)) / 2, (min(b) + max(b)) / 2)); small = nm.replace('Master bedroom', 'Bedroom').replace('Master bathroom', 'M. bath').replace('Guest bathroom', 'G. bath').replace('Technical room', 'Tech').replace(' room', '')
        if nm == 'Terrace': cx, cy = at((min(a) + (max(a) - min(a)) * 0.62, min(b) + 170))
        if nm == 'Hall':
            q = index[code[nm]]; a0, b0 = at((min(a), max(b))); t(ax, a0 + 9, b0 - 4.5, 'Hall', 9, c='#333'); t(ax, a0 + 15, b0 - 4.5, f'{q[0]}–{q[-1]}', 10, 'bold', BLUE, f=SAN); continue
        rot = 90 if nm == 'Corridor' else 0; t(ax, cx - (0.2 if rot else 0), cy - (0 if rot else 1.8 if v else 0), small, 9, c='#333', ha='center', rotation=rot)
        if v: t(ax, cx + (3.2 if rot else 0), cy + (0 if rot else 2.2), f'{v[0]}–{v[-1]}' if len(v) > 1 else str(v[0]), 10, 'bold', BLUE, 'center', SAN, rotation=rot)
    ax.annotate('N', xy=(X1 - 4, y), xytext=(X1 - 4, y + 13), ha='center', fontsize=11, fontweight='bold', arrowprops=dict(arrowstyle='-|>', color='k', lw=1))
    foot(ax); return fig

# ---- wiring: one page ------------------------------------------------------------------------------------------------------------
def wiring_page():
    """A card per module. Two uses of one module (shutter, bathroom lights) share a card: their words stand side by side where they differ."""
    fig, ax = page(); t(ax, X0, TOP + 3, 'Wiring: which wire into which screw', 20, 'bold', f=SAN); t(ax, X1, TOP + 3.4, 'A leaflet comes with each module. If it differs, the leaflet wins.', 11, c='#333', ha='right')
    cards = {}
    for title, _, rows in Wr.SECTIONS:
        m = short_mod(title); g = cards.setdefault(m, collections.OrderedDict()); use = title.split(': ')[0]
        for r in rows: q = g.setdefault(r['Terminal'], [r['Wire'], [], []]); q[1].append(Wr.plain(r['Short'])); q[2].append(use); q[0] = r['Wire'] if D.nothing(q[0]) else q[0]
    CW, GAP = 89, 5; heads = dict(MODS); order = [m for m, _ in MODS if m in cards]; tops = [TOP + 11, TOP + 11 + 90]
    for i, m in enumerate(order):
        x, y = X0 + (CW + GAP) * (i % 3), tops[i // 3]; g = cards[m]; ax.add_patch(Rectangle((x, y), CW, 85, fc='none', ec='#999', lw=0.8)); moddot(ax, x + 2.5, y + 5, m)
        t(ax, x + 8, y + 5, m, 14, 'bold', f=SAN); t(ax, x + 10 + wd(m, 14, 'bold', SAN), y + 5.3, heads[m], 11, c='#333'); y += 13.5; stp = min(9.4, 72 / len(g))
        for term, (wire, texts, uses) in g.items():
            wire = Wr.plain(wire); txt = list(dict.fromkeys(texts)); s = ' / '.join(txt); freeb = set(txt) == {'free'}; term = term.replace(', second screw', ' (2nd)').replace(' to ', '–')
            ax.add_patch(Rectangle((x + 2.5, y - 2.8), 15, 5.6, fc='#f2f2f2', ec='#222', lw=0.9)); t(ax, x + 10, y, term, 10.5, 'bold', ha='center', f=SAN if '⊥' not in term else ['DejaVu Sans'])
            col = next((c for q, c in Wr.WIRECOL.items() if re.search(rf'\b{q}\b', wire)), '#555'); th = 'button' in wire or 'thin' in wire
            if not freeb: ax.plot([x + 17.5, x + 26], [y, y], color=col, lw=1.6 if th else 3, ls=(0, (3, 1.2)) if th else '-', solid_capstyle='butt')
            pre = next((q for q in ('brown', 'blue', 'red', 'black') if re.search(rf'\b{q}\b', wire)), ''); s = (pre + ': ' if pre else '') + s; ls = wrap(s, CW - 30, 11.5)
            for j, l in enumerate(ls): t(ax, x + 28 if not freeb else x + 20, y + (j - (len(ls) - 1) / 2) * 4.2, l, 11.5, c='#111' if not freeb else '#777')
            y += stp
    x, y = X0 + (CW + GAP) * 2, tops[1]; ax.add_patch(Rectangle((x, y), CW, 85, fc='#fdf6e3', ec='#999', lw=0.8)); t(ax, x + 3, y + 5, 'Rules', 14, 'bold', f=SAN); y += 13
    for r in Wr.RULES:
        t(ax, x + 3, y, '•', 11.5)
        for l in wrap(r, CW - 9, 11.5): t(ax, x + 6, y, l, 11.5); y += 4.3
        y += 1.1
    if y > tops[1] + 86: warn(f'wiring page: the rules end at {y - tops[1]:.0f} of 85 mm')
    foot(ax); return fig

def write():
    path = os.path.join(D.W5, 'print.gen.pdf'); sheets, index, chased, none, n = [], {}, [], [], 0
    for code in ROOMS:
        walls, real, items = R.room_items(code)
        for it in items: NUM[it['code']] = (it['num'], 0)
        for w in real:
            its = [it for it in items if it['place'] == w['title']]; idle = its and not any(shown(i) for i in its)
            if idle: none.append(f"{ROOMS[code]} {R.SIDE[w['side']]}")
            if not its or idle: continue
            n += 1; sheets.append((code, w, its, n)); index.setdefault(code, []).append(n)
            for it in its: NUM[it['code']] = (it['num'], n)
            cut = [it for it in its if it['st'] in ('new', 'wait') and R.mat_at(w, R.along(w, it)) == 'concrete' and (it['code'] in LIGHTS or R.feed_code(it['code']))]
            if cut: chased.append((n, f"{ROOMS[code]}, {R.SIDE[w['side']]} wall", all(i.get('later') for i in cut)))
    figs = [wall_sheet(*s, n) for s in sheets]; wir = wiring_page()
    want = collections.Counter()                                              # every module of the shopping list must stand on exactly one sheet
    for p, rows in D.needs().items():
        if short_mod(p): want[short_mod(p)] += sum(k for _, k in rows)
    if want != SHOWN: warn(f'modules on the sheets {dict(SHOWN)}, in the tables {dict(want)}')
    miss = [c for c in list(LIGHTS) + list(BOXES) if D.work(c) != 'same' and not NUM.get(c, (0, 0))[1]]
    if miss: warn('points with work on no sheet: ' + ', '.join(miss))
    with PdfPages(path, metadata={'Title': 'Hrnetička flat: one sheet per wall', 'CreationDate': None, 'ModDate': None, 'Creator': None, 'Producer': None}) as pdf:
        for f in [cover(index, chased, none)] + figs + [wir]: pdf.savefig(f); plt.close(f)
    Wr.write()
    print(f"1 first page + {n} wall sheets + 1 wiring page -> {os.path.relpath(path, D.ROOT)} · {len(WARN)} warnings · modules: {dict(SHOWN)}")

if __name__ == '__main__': plt.rcParams['pdf.fonttype'] = 42; write()
