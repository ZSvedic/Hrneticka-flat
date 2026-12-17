# One-time file, converts the model and the rows of lights.md and boxes.md to the print file (A4 first page, wall sheets, real-size cut-outs), last modified by Opus 5.5 on 2026-12-17 16:00
"""The print file for the walk-through: 05-works/print.gen.pdf, all A4.
1. First page: how to use the sheets, the legend, the rules (read from 05-works/README.md, section "Rules"), a small plan of the flat,
   the list of sheets per room, and the walls where a new cable is cut into concrete (for the painter).
2. Wall sheets (landscape): one per wall that has something on it. The same drawing as on the room page, at a scale written on the sheet,
   and a table: number, what, code, height, distance along the wall, what to do.
3. Cut-out sheets (portrait), with a dashed cut border. Only boxes are at real size (Zel, 2026-12-04): switches, sockets, bed buttons,
   presence sensors, the display, 24 V box covers. A lamp gets a small card that marks its outlet ("mark only").
   The number on a cut-out is the number of the dot on the wall sheet. The black cross is the point the height and distance refer to.
4. Wiring pages (portrait), last: which Shelly module sits in which box (from boxes.md and lights.md), the rules and one drawing per module
   (from wiring.md, drawn by wiring.py).
Every page has a 100 mm bar: measure it after printing (print at 100 %, not "fit to page").
Sizes come from the model (the pieces "<code> – front: …"). On a switch plate the modules are drawn from the column "Front" of boxes.md.
Usage (repo root): <venv>/bin/python 05-works/scripts/sheets.py [room code …]     (needs matplotlib; no room = all rooms; run rooms.py first)
Only what changed, for someone who printed an earlier file: <venv>/bin/python 05-works/scripts/sheets.py --again <list>
   writes 05-works/print-again.gen.pdf. The list, with commas: item codes (their cut-outs), "first" (the first page), "wall-3" (wall sheet 3), "wiring".
   The pages are the same as in the full file; only the changed cut-outs are put together on sheets of their own."""
import sys, os, re, math, glob, datetime, textwrap
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle, Circle, Polygon
import data as D, rooms as R, wiring as Wr
from data import ROOMS, KIND, LIGHTS, BOXES

MM = 1 / 25.4; NATIVE = 10 / (0.0165 * 25.4)                 # the room pages draw a wall at about 1:23.9
_stamps = [m.group(1) for f in glob.glob(os.path.join(D.W5, 'rooms', '*.gen.md')) for m in [re.search(r'Generated on (\d{4}-\d\d-\d\d)', open(f, encoding='utf-8').read())] if m]
TODAY = max(_stamps) if _stamps else datetime.date.today().isoformat()      # the date of the newest room page: the file changes only when a room changes
WORK = {'new': 'NEW', 'wait': 'DO NOT DRILL YET', 'change': 'existing, changes', 'same': 'no work in the wall'}

def sheet(pdf, land):
    """An empty A4 page with an axes in millimetres from the bottom left corner."""
    W, H = (297, 210) if land else (210, 297)
    fig = plt.figure(figsize=(W * MM, H * MM), facecolor='white'); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')
    x0 = W - 110
    ax.plot([x0, x0 + 100], [8, 8], color='k', lw=0.8)
    for i in range(11): ax.plot([x0 + 10 * i] * 2, [8, 10.5 if i % 5 == 0 else 9.5], color='k', lw=0.6)
    ax.text(x0 - 2, 8, 'Check: this bar is 100 mm. If not, print again at 100 %.', fontsize=6, ha='right', va='center', color='#444')
    return fig, ax, W, H

def what(it):
    c = it['code']; L, B = LIGHTS.get(c), BOXES.get(c); k = KIND.get(it['kind'], it['kind'])
    t = (L['Product'] + (f" × {L['Lamps']}" if L['Lamps'] != '1' else '')) if L else (' + '.join(D.parts(B['Front'])) or B['Box']) if B else it['what'] or ''
    return k if t.lower() in ('', k.lower()) else f'{k}: {t}'
def todo(it):
    c = it['code']; L, B = LIGHTS.get(c), BOXES.get(c); row = L or B or {}
    t = WORK[it['st']]
    if it['st'] in ('new', 'wait'): box = bool(B and 'box' in B['Work']); t += (' box ' if box else ' outlet ') + D.hr_word('new flush box' if box else 'new outlet')
    if it.get('later'): t = 'AFTER THE INSPECTION: ' + t
    if it['st'] == 'wait': t = 'DO NOT DRILL YET' + (f" (open decision {row['Waits']})" if not D.nothing(row.get('Waits', '–')) else '')
    return t.strip()
def view(code): return 'seen from the ' + ROOMS[code].lower() if ROOMS[code] in D.OUTDOOR else 'seen from inside the room'

def cover(pdf, index, cutidx, chased, n_cut, n_wir):
    """The first page. index: room code -> its wall sheet numbers; cutidx: room code -> its cut-out sheet numbers; chased: (room, wall, codes)."""
    fig, ax, W, H = sheet(pdf, True)
    ax.text(10, 198, 'Hrnetička flat: wall sheets and cut-outs', fontsize=17, fontweight='bold', va='center')
    ax.text(W - 10, 198, f'for the walk-through · {TODAY}', fontsize=8, ha='right', va='center', color='#555')
    y = 187
    def head(t):
        nonlocal y; y -= 2.5; ax.text(10, y, t, fontsize=10, fontweight='bold', va='center'); y -= 6
    def para(t, x=10, width=118, fs=7.6):
        nonlocal y
        for i, ln in enumerate(textwrap.wrap(t, width)): ax.text(x + (2.6 if i else 0), y, ln, fontsize=fs, va='center', color='#111'); y -= 4.1
    head('How to use')
    for t in ('1. Print at 100 % (not "fit to page"). Measure the 100 mm bar at the bottom of a page.',
              '2. Stick each wall sheet on its wall. A number on it is one dot: a light, a switch, a socket, a sensor.',
              '3. Cut the cut-outs along the dashed lines. A box (switch, socket, sensor, display, cover) is at real size. A lamp has only a small card '
              '"mark only": its cross is where the cable comes out.',
              '4. Stick each cut-out at the height and distance written on it. The cross is the point that is measured. On an existing box: stick it on the box.',
              '5. Mark the dashed cable lines with tape. They are a proposal: the electrician picks the real route.',
              '6. Two phases (HRN047). Now, before the technical inspection: boxes in drywall, a few outlets in concrete, a blue wire to every switch box, '
              'blank covers. AFTER THE INSPECTION: the rest of the concrete outlets, every Shelly, front, power supply and LED strip.'): para(t)
    head('Signs (the shape tells, also on a black-and-white print)')
    for i, (st, t) in enumerate((('new', 'new outlet or box'), ('change', 'existing box or outlet that changes'), ('same', 'no work in the wall'), ('wait', 'do not drill yet: an open decision is in the way'))):
        xx, yy = 10 + 62 * (i % 2), y - 4.6 * (i // 2); ax.add_patch(R.dot(xx + 2.5, yy, 1.9, st, lw=0.9)); ax.text(xx + 7, yy, t, fontsize=7.6, va='center')
    y -= 9.2
    for m in ('drywall', 'concrete'):
        R.cable(ax, [10.3, 15.2], [y, y], m, k=0.28); ax.add_patch(Rectangle((72, y - 1.5), 9, 3, fc=R.MATBAND[m], ec='#777', lw=0.4, hatch=R.MATHATCH.get(m)))
        ax.text(17, y, 'new cable ' + ('inside ' + D.hr(m) if m == 'drywall' else 'cut into ' + D.hr(m)), fontsize=7.6, va='center')
        ax.text(83, y, f'band under the ceiling: {m}', fontsize=7.6, va='center'); y -= 4.6
    ax.plot([10.3, 15.2], [y, y], **R.WIRE); ax.text(17, y, 'existing wire (the electrician; not measured)', fontsize=7.6, va='center')
    ax.plot([72, 81], [y, y], **R.WIRE); ax.add_patch(Rectangle((75.3, y - 1.2), 2.4, 2.4, fc='white', ec='#222', lw=0.9, zorder=4)); ax.text(83, y, 'a new cable starts at that wire', fontsize=7.6, va='center'); y -= 4.6
    head('Rules')
    rules = re.search(r'^## Rules\n(.*?)(?=^## )', open(os.path.join(D.W5, 'README.md'), encoding='utf-8').read(), re.S | re.M)
    for l in (rules.group(1).splitlines() if rules else []):
        if l.startswith('- '): para('• ' + re.sub(r'\[([^\]]*)\]\([^)]*\)|[`*]', lambda m: m.group(1) or '', l[2:]))
    n = D.counts()
    para(f"• {sum(n.values())} points for the electrician: {n['new']} new, {n['wait']} wait (square), {n['change']} existing that change.")
    head(f"Walls with a new cable cut into concrete {D.hr_word('wall chasing')}: repair before painting")
    for room, wall, codes in chased: para(f"• {room}, {wall[0].lower() + wall[1:]}: {', '.join(codes)}")
    if not chased: para('• none')
    # right half: the sheets per room, and a small plan
    x = 160; yy = 187 - 2.5; ax.text(x, yy, 'Sheets', fontsize=10, fontweight='bold', va='center'); yy -= 6
    rng = lambda ns: (str(ns[0]) if len(ns) == 1 else f'{ns[0]}–{ns[-1]}' if ns == list(range(ns[0], ns[-1] + 1)) else ', '.join(map(str, ns))) if ns else '–'
    for a, t in ((x, 'Room'), (x + 42, 'Wall sheets'), (x + 72, 'Cut-out sheets')): ax.text(a, yy, t, fontsize=7.6, fontweight='bold', va='center')
    ax.plot([x, x + 110], [yy - 2.3, yy - 2.3], color='#888', lw=0.5); yy -= 4.6
    for code in index:
        for a, t in ((x, ROOMS[code]), (x + 42, rng(index[code])), (x + 72, rng(cutidx.get(code, [])))): ax.text(a, yy, t, fontsize=7.6, va='center')
        yy -= 4.3
    ax.text(x, yy - 1, f'Walls of a room: north, east, south, west. Then {n_cut} cut-out sheets. The last {n_wir} pages: wiring of the Shelly modules.', fontsize=6.6, va='center', color='#444')
    polys = [(name, D.POLY[name]) for name in ROOMS.values()]; xs = [p[0] for n, pl in polys for p in pl]; ys = [p[1] for n, pl in polys for p in pl]
    k = min(112 / (max(xs) - min(xs)), (yy - 28) / (max(ys) - min(ys))); px = lambda q: (x + (q[0] - min(xs)) * k, yy - 8 - (q[1] - min(ys)) * k)
    for name, pl in polys:
        out = name in D.OUTDOOR
        ax.add_patch(Polygon([px(q) for q in pl], closed=True, fc='#fbfaf7' if not out else 'none', ec='#333' if not out else '#999', lw=0.9 if not out else 0.6, ls='-' if not out else (0, (4, 2))))
        cx, cy = px((sum(q[0] for q in pl) / len(pl), sum(q[1] for q in pl) / len(pl))); bw = (max(q[0] for q in pl) - min(q[0] for q in pl)) * k
        if name == 'Hall': cx, cy = px(((min(q[0] for q in pl) + max(q[0] for q in pl)) / 2, (max(q[1] for q in pl) + min(q[1] for q in pl)) / 2 + 20))
        ax.text(cx, cy, name.replace(' room', '\nroom').replace(' bedroom', '\nbedroom').replace(' bathroom', '\nbath') if bw < 30 else name, fontsize=5.6, ha='center', va='center', color='#333', rotation=90 if name == 'Corridor' else 0)
    ax.annotate('N', xy=(x + 106, yy - 8), xytext=(x + 106, yy - 20), ha='center', fontsize=8, fontweight='bold', arrowprops=dict(arrowstyle='-|>', color='k', lw=0.8))
    pdf.savefig(fig); plt.close(fig)

def wall_sheet(pdf, code, w, its, n):
    Wc, Hc, top = R.wall_size(w, its); rows = len(its)
    N = next(s for s in (10, 15, 20, 25, 30, 35, 40, 50, 60) if Wc * 10 / s <= 277 and Hc * 10 / s + rows * 4.6 + 12 <= 168)
    fig, ax, W, H = sheet(pdf, True)
    ax.text(10, 198, f"{ROOMS[code]} · {w['title']}", fontsize=15, fontweight='bold', va='center')
    ax.text(W - 10, 198, f'wall sheet {n} · Hrnetička flat · {TODAY}', fontsize=7, ha='right', va='center', color='#555')
    ax.text(10, 191.5, f"{w['behind']} · {round(w['L'])} cm long · {view(code)} · scale 1:{N} (1 cm on paper = {N} cm on the wall)", fontsize=8, va='center', color='#333')
    wd, hd = Wc * 10 / N, Hc * 10 / N
    R.draw_wall(fig.add_axes([10 / W, (187 - hd) / H, wd / W, hd / H]), code, w, its, k=NATIVE / N)
    y = 187 - hd - 5; cols = (10, 19, 126, 172, 186, 229)
    for x, t in zip(cols, ('No.', 'What', 'Code', 'Height', 'Along the wall', 'Do')): ax.text(x, y, t, fontsize=7.5, fontweight='bold', va='center')
    ax.plot([10, W - 10], [y - 2.4, y - 2.4], color='#888', lw=0.5)
    for it in its:
        y -= 4.6; tc = R.COL[it['st']][2]
        ax.add_patch(R.dot(13, y, 1.9, it['st'], lw=0.8)); ax.text(13, y - 0.1, str(it['num']), fontsize=6, fontweight='bold', color=tc, ha='center', va='center', zorder=6)
        t = what(it)
        for x, s in zip(cols[1:], (t[:76] + ('…' if len(t) > 76 else ''), it['code'], f"{it['h']} cm", R.reference(w, R.along(w, it)), todo(it))):
            stop = it['st'] == 'wait' and x == cols[-1]; ax.text(x, y, s, fontsize=7.5, va='center', color='#a01810' if stop else '#111', fontweight='bold' if stop else 'normal')
    for i, ln in enumerate(textwrap.wrap(R.LEGEND + ' · heights to the centre', 215)): ax.text(10, 16 - 2.6 * i, ln, fontsize=5.6, va='center', color='#444')
    pdf.savefig(fig); plt.close(fig)

def shape(it):
    """Real-size outline of an item, in mm around its reference point: the pieces from the model, (x0, y0, x1, y1, pieces). None = a lamp, too big, or not in the model."""
    c = it['code']
    if c in LIGHTS: return None                                                                # a lamp: only its outlet is marked
    ps = D.SHAPES.get(c, [])
    if not ps and it['kind'] == 'button':                                                      # bed buttons go into the box of a socket: its plate
        m = re.search(D.CODE, BOXES[c]['Box']); ps = D.SHAPES.get(m.group(0), []) if m else []
    ps = [p for p in ps if p['front']] or ps
    w = it.get('wall'); out = []
    for p in ps:
        ex = abs(p['w'] * math.cos(p['ang'])) + abs(p['d'] * math.sin(p['ang'])); ey = abs(p['w'] * math.sin(p['ang'])) + abs(p['d'] * math.cos(p['ang']))
        hor = not w or w['ax'] == 'h'; ext = ex if hor else ey
        du = (R.u(w, R.along(w, p)) - R.u(w, R.along(w, it))) if w else p['x'] - it['x']
        out.append(((du - ext / 2) * 10, (p['el'] - it['h']) * 10, ext * 10, p['h'] * 10, p.get('name', '')))
    if not out: return None
    x0, y0 = min(o[0] for o in out), min(o[1] for o in out); x1, y1 = max(o[0] + o[2] for o in out), max(o[1] + o[3] for o in out)
    if x1 - x0 > 180 or y1 - y0 > 250 or (x1 - x0 < 30 and y1 - y0 < 30): return None
    return x0, y0, x1, y1, out

def card(it, code):
    """(width, height, draw(ax, x, y)) of one cut-out in mm; x, y = its bottom left corner on the sheet."""
    sh = shape(it); c = it['code']; tc = R.COL[it['st']][2]; B = BOXES.get(c)
    if sh: x0, y0, x1, y1, pieces = sh
    else: x0, y0, x1, y1, pieces = -40, -32, 40, 32, []                                         # an outlet card: the cross marks where the cable comes out
    tall = y1 - y0 > 120                                                                        # a tall cut-out (sensor above its outlet): the text goes beside it
    if not tall: x0, x1 = min(x0, -35), max(x1, 35)                                             # room for the text
    W0, H = x1 - x0, y1 - y0; W = W0 + (62 if tall else 0); tw = 62 - 6 if tall else W0 - 17
    where = f"{it['h']} cm high" + (f" · {R.reference(it['wall'], R.along(it['wall'], it))}" if it.get('wall') else '')
    lines = [(f"{ROOMS[code]} · {it['place'][0].lower() + it['place'][1:]}", 6.5, 'bold'), (c, 6.5, 'bold'), (what(it), 6, 'normal')]
    if B and it['kind'] in ('switch', 'button') and not D.nothing(B['What it does']): lines.append((B['What it does'], 6, 'normal'))
    lines += [('cross = ' + ('centre' if sh else 'the outlet') + f': {where}', 6, 'normal'), (todo(it) + ('. Stick it on the existing box' if sh and it['st'] == 'change' else ''), 6.5, 'bold')]
    if not sh: lines.insert(0, ('MARK ONLY, not at real size', 6, 'bold'))
    def draw(ax, X, Y):
        ox, oy = X - x0, Y - y0                                                                  # the reference point on the sheet
        for px, py, pw, ph, name in pieces:
            ax.add_patch(Rectangle((ox + px, oy + py), pw, ph, fc='none', ec='#bbb', lw=0.6))
            if len(pieces) > 1 and 'Presence' in name: ax.text(ox + px + pw / 2, oy + py + 13, 'sensor\nstuck here', fontsize=5, ha='center', va='center', color='#666')
            elif len(pieces) > 1 and R.front_kind(c) != 'presence': ax.text(ox + px + pw / 2, oy + py + 3, name[:24], fontsize=5, ha='center', va='center', color='#888')
        if R.front_kind(c) == 'presence' and sh:                                                # HRN040 B: USB-C beside the blank half the sensor is stuck on
            for i, t in enumerate(('USB-C', 'blank')):
                mx = ox + (i - 0.5) * 22.5; ax.add_patch(Rectangle((mx - 10.75, oy - 22), 21.5, 44, fc='none', ec='#aaa', lw=0.6))
                ax.text(mx, oy - 15, t, fontsize=5.5, ha='center', va='center', color='#555', rotation=90)
        ax.add_patch(Rectangle((X, Y), W, H, fc='none', ec='#111', lw=0.9, ls=(0, (4, 2.5)), zorder=7))                 # the cut line, on top
        k = R.front_kind(c)
        if k and k.startswith('vimar-') and sh:                                                 # the modules of the plate, side by side around the centre
            for i, m in enumerate(k[6:]):
                mx = ox + (i - (len(k) - 7) / 2) * 22.5; R.module(ax, m, mx, oy, ec='#aaa', ink='#bbb', fc='none', lw=0.6)
                ax.text(mx, oy - 28, R.MODLABEL[m], fontsize=4.8, ha='center', va='center', color='#555')        # the VIMAR part number
        ax.plot([ox - 6, ox + 6], [oy, oy], color='k', lw=0.6); ax.plot([ox, ox], [oy - 6, oy + 6], color='k', lw=0.6)
        tx = X + W0 + 3 if tall else X + 15; cx = tx + 5 if tall else X + 7.5
        if B:                                                                                    # "Behind": the Shelly modules, by colour
            bh = R.behind(c); bx = tx; by = Y + 3.5
            ax.text(bx, by, 'Behind:' + ('' if bh else ' nothing'), fontsize=6, fontweight='bold', va='center', zorder=6)
            bx += 10.5
            for k, col, hx, em, n in bh:
                for _ in range(n):
                    ax.add_patch(Circle((bx, by), 1.6, fc=hx, ec='#333', lw=0.4, zorder=8)); bx += 4
                ax.text(bx - 1, by, k, fontsize=5.5, va='center', zorder=6); bx += len(k) * 1.25 + 3
        ax.add_patch(R.dot(cx, Y + H - 7.5, 5, it['st'], lw=1, z=8)); ax.text(cx, Y + H - 7.6, str(it['num']), fontsize=10, fontweight='bold', color=tc, ha='center', va='center', zorder=9)
        ty = Y + H - (16 if tall else 5.2)
        for t, fs, wt in lines:
            for ln in textwrap.wrap(t, max(12, int(tw / (fs * 0.21)))):
                if ty < Y + (7.5 if B else 2.5): break
                ax.text(tx, ty, ln, fontsize=fs, fontweight=wt, va='center', color='#a01810' if t.startswith('DO NOT') else '#111', zorder=6, fontfamily='DejaVu Sans' if '▲' in ln or '▼' in ln else None,
                        bbox=dict(boxstyle='square,pad=0.08', fc='white', ec='none', alpha=0.85)); ty -= fs * 0.44
            ty -= 0.5
    return W, H, draw

def layout(cards):
    """Cards in the order given, in rows from the top; a new sheet when one is full. -> (sheet number, x, y of the bottom left corner) per card."""
    out = []; n, x, y, rowh = 1, 10, 283, 0
    for W, H, draw in cards:
        if x + W > 200: x, y, rowh = 10, y - rowh - 5, 0
        if y - H < 14: n, x, y, rowh = n + 1, 10, 283, 0
        out.append((n, x, y - H)); x += W + 5; rowh = max(rowh, H)
    return out
def cut_sheets(pdf, cards, places, head='Cut-outs', note='boxes at real size · "mark only" = an outlet mark · cut along the dashed lines · the number is the dot on the wall sheet'):
    fig = ax = None; cur = 0
    for (W, H, draw), (n, x, y) in zip(cards, places):
        if n != cur:
            if fig is not None: pdf.savefig(fig); plt.close(fig)
            fig, ax, _, _ = sheet(pdf, False); cur = n
            ax.text(10, 289, f'{head} · sheet {n}', fontsize=11, fontweight='bold', va='center')
            ax.text(200, 289, f'{note} · {TODAY}', fontsize=5.8, ha='right', va='center', color='#444')
        draw(ax, x, y)
    if fig is not None: pdf.savefig(fig); plt.close(fig)

def wiring_sheets(pdf, only='drawings'):
    """Pages as figures. only='table': which module sits in which box, by room (after the first page). only='drawings': the rules and one drawing per module (last)."""
    figs = []; fig = ax = None; y = 0
    def page():
        nonlocal fig, ax, y
        fig, ax, _, _ = sheet(pdf, False); figs.append(fig); y = 283
        ax.text(10, 289, (f'Which Shelly module sits in which box · page {len(figs)}' if only == 'table' else f'Wiring of the Shelly modules · page {len(figs)}'), fontsize=11, fontweight='bold', va='center')
        ax.text(200, 289, f'from 05-works/wiring.md · the leaflet in the box wins · {TODAY}', fontsize=5.8, ha='right', va='center', color='#444')
    def head(t):
        nonlocal y; y -= 3; ax.text(10, y, t, fontsize=9.5, fontweight='bold', va='center', fontfamily=Wr.FONT); y -= 5.5
    page()
    if only == 'drawings':
        head('Rules')
        for r in Wr.RULES:
            for i, ln in enumerate(textwrap.wrap('• ' + r, 125)): ax.text(10 + (2.6 if i else 0), y, ln, fontsize=7.4, va='center'); y -= 4
        for sec in Wr.SECTIONS:
            W, H = Wr.size(sec); intro = textwrap.wrap(Wr.plain(sec[1]), 130)
            if y - (H + 10 + 3.6 * len(intro)) < 14: page()
            head(sec[0].split(': ')[0])
            for ln in intro: ax.text(10, y, ln, fontsize=7, va='center', color='#333', fontfamily=Wr.FONT); y -= 3.6
            Wr.draw(ax, sec, 10, y); y -= H + 3
        return figs
    ax.text(10, y, 'Colour of the box: black = 2PM (shutter) · green = Dimmer · red = 1PM Mini · orange = i4 (buttons only) · yellow = RGBW (24 V). Screws: the last pages.', fontsize=7, va='center', color='#333'); y -= 5
    cols = (10, 66, 122)
    for x, t in zip(cols, ('Box or light', 'Module', 'Power from')): ax.text(x, y, t, fontsize=7.2, fontweight='bold', va='center')
    ax.plot([10, 200], [y - 2.3, y - 2.3], color='#888', lw=0.5); y -= 4.6
    rows = [(c, D.parts(B['Behind']), D.circ(B['Feed'])) for c, B in BOXES.items() if D.parts(B['Behind'])]
    shown = {p[1:].split(': ', 1)[0].strip() for B in BOXES.values() for p in D.parts(B['Behind']) if p.startswith('→')}      # wall-light dimmers: listed at their socket
    rows += [(c, [p for p in D.parts(L['Dimmed by']) if D.bought(p)], 'from ' + L['Feed']) for c, L in LIGHTS.items() if c not in shown and any(D.bought(p) for p in D.parts(L['Dimmed by']))]
    order = list(ROOMS); rows.sort(key=lambda r: order.index(D.room_code(r[0])) if D.room_code(r[0]) in order else 99)
    room = None
    for c, mods, feed in rows:
        if D.room_code(c) != room:
            room = D.room_code(c)
            if y < 30: page(); y -= 4
            head(ROOMS.get(room, room))
        show = [f"{p.split(': ', 1)[1]} (of {p[1:].split(': ', 1)[0].strip()})" if p.startswith('→') else p for p in mods]
        a, b = textwrap.wrap(' + '.join(show), 44), textwrap.wrap(feed, 66); h = max(len(a), len(b)) * 3.2 + 1.2
        if y - h < 16: page(); y -= 4
        ax.text(cols[0], y, c, fontsize=6.6, va='center', fontweight='bold')
        dx = cols[1] - 2.5
        for p in reversed(mods):
            n, p2 = D.qty(p.split(': ', 1)[-1])
            hx = next((h for k, _, h, _ in R.SHELLY if k in p2), None)
            for _ in range(n if hx else 0): ax.add_patch(Circle((dx, y), 1.3, fc=hx, ec='#333', lw=0.3)); dx -= 3.2
        for col, lines in ((cols[1], a), (cols[2], b)):
            for i, ln in enumerate(lines): ax.text(col, y - 3.2 * i, ln, fontsize=6.6, va='center', fontfamily=Wr.FONT if '▲' in ln or '▼' in ln else None)
        y -= h
    return figs

def write(codes=None, path=None, again=None):
    """The print file. again = a set of item codes, 'first', 'wall-<n>' and 'wiring': only those pages, with the cut-outs of the codes put together."""
    path = path or os.path.join(D.W5, 'print-again.gen.pdf' if again else 'print.gen.pdf'); n = 0; cards, owner, ccode, sheets, index, chased = [], [], [], [], {}, []
    for code in (codes or list(ROOMS)):
        walls, real, items = R.room_items(code)
        for w in real:
            its = [it for it in items if it['place'] == w['title']]
            if not its: continue
            n += 1; sheets.append((code, w, its, n)); index.setdefault(code, []).append(n)
            cut = [it['code'] for it in its if it['st'] in ('new', 'wait') and R.mat_at(w, R.along(w, it)) == 'concrete' and (it['code'] in LIGHTS or R.feed_code(it['code']))]
            if cut: chased.append((ROOMS[code], w['title'], cut))
        index.setdefault(code, [])
        for it in items:
            if it['st'] != 'same': cards.append(card(it, code)); owner.append(code); ccode.append(it['code'])
    places = layout(cards); cutidx = {}
    for code, (m, x, y) in zip(owner, places):
        if m not in cutidx.setdefault(code, []): cutidx[code].append(m)
    m = max((p[0] for p in places), default=0)
    if again:
        bad = again - set(ccode) - {'first', 'wiring'} - {f'wall-{s[3]}' for s in sheets}
        if bad: sys.exit('--again: no cut-out or page for ' + ', '.join(sorted(bad)))
        sel = [c for c, k in zip(cards, ccode) if k in again]; nw = sum(s[3] and f'wall-{s[3]}' in again for s in sheets)
        with PdfPages(path, metadata={'Title': 'Hrnetička flat: pages to print again', 'CreationDate': None, 'ModDate': None, 'Creator': None, 'Producer': None}) as pdf:
            wir = wiring_sheets(pdf)
            if 'first' in again: cover(pdf, index, cutidx, chased, m, len(wir))
            for s in sheets:
                if f'wall-{s[3]}' in again: wall_sheet(pdf, *s)
            cut_sheets(pdf, sel, layout(sel), head='Changed cut-outs', note='print again: each replaces the old cut-out with the same number · cut along the dashed lines')
            for f in wir:
                if 'wiring' in again: pdf.savefig(f)
                plt.close(f)
        print(f"{int('first' in again)} first page + {nw} wall sheets + {max((p[0] for p in layout(sel)), default=0)} sheets with {len(sel)} changed cut-outs + {len(wir) if 'wiring' in again else 0} wiring pages -> {os.path.relpath(path, D.ROOT)}")
        return
    with PdfPages(path, metadata={'Title': 'Hrnetička flat: wall sheets and cut-outs', 'CreationDate': None, 'ModDate': None, 'Creator': None, 'Producer': None}) as pdf:
        wir = wiring_sheets(pdf); tab = wiring_sheets(pdf, 'table')
        cover(pdf, index, cutidx, chased, m, len(wir))
        for f in tab: pdf.savefig(f); plt.close(f)
        for s in sheets: wall_sheet(pdf, *s)
        cut_sheets(pdf, cards, places)
        for f in wir: pdf.savefig(f); plt.close(f)
    Wr.write()
    print(f'1 first page + {len(tab)} module pages + {n} wall sheets + {m} cut-out sheets ({len(cards)} cut-outs) + {len(wir)} wiring pages -> {os.path.relpath(path, D.ROOT)}')

if __name__ == '__main__':
    if sys.argv[1:2] == ['--again']: write(again={t.strip() for t in ','.join(sys.argv[2:]).split(',') if t.strip()})
    else: write(sys.argv[1:] or None)
