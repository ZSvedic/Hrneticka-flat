# One-time file, converts the model and the rows of lights.md and boxes.md to the print file (A4 wall sheets and real-size cut-outs), last modified by Fable 5.2 on 2026-12-04 17:55
"""The print file for the walk-through: 05-works/print.gen.pdf, all A4.
1. Wall sheets (landscape): one per wall that has something on it. The same drawing as on the room page, at a scale written on the sheet,
   and a table: number, what, height, distance along the wall, what to do.
2. Cut-out sheets (portrait), with a dashed cut border. Only boxes are at real size (Zel, 2026-12-04): switches, sockets, bed buttons,
   presence sensors, the display, 24 V box covers. A lamp gets a small card that marks its outlet.
   The number on a cut-out is the number of the dot on the wall sheet. The cross is the point the height and distance refer to.
Every page has a 100 mm bar: measure it after printing (print at 100 %, not "fit to page").
Sizes come from the model (the pieces "<code> – front: …").
Usage (repo root): <venv>/bin/python 05-works/scripts/sheets.py [room code …]     (needs matplotlib; no room = all rooms; run rooms.py first)"""
import sys, os, re, math, glob, datetime, textwrap
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle, Circle, Polygon
import data as D, rooms as R
from data import ROOMS, KIND, LIGHTS, BOXES

MM = 1 / 25.4; NATIVE = 10 / (0.0165 * 25.4)                 # the room pages draw a wall at about 1:23.9
_stamps = [m.group(1) for f in glob.glob(os.path.join(D.W5, 'rooms', '*.gen.md')) for m in [re.search(r'Generated on (\d{4}-\d\d-\d\d)', open(f, encoding='utf-8').read())] if m]
TODAY = max(_stamps) if _stamps else datetime.date.today().isoformat()      # the date of the newest room page: the file changes only when a room changes
WORK = {'new': 'NEW', 'wait': 'DO NOT DRILL YET', 'change': 'existing, changes', 'same': 'stays as it is'}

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
    c = it['code']; L, B = LIGHTS.get(c), BOXES.get(c)
    if L: return L['Product'] + (f" × {L['Lamps']}" if L['Lamps'] != '1' else '')
    if B: return ' + '.join(D.parts(B['Front'])) or B['Box']
    return it['what'] or ''
def todo(it):
    c = it['code']; L, B = LIGHTS.get(c), BOXES.get(c); row = L or B or {}
    t = WORK[it['st']]
    if it['st'] in ('new', 'wait'): t += ' box' if B and 'box' in B['Work'] else ' outlet'
    if it['st'] == 'wait': t = 'DO NOT DRILL YET' + (f" (open decision {row['Waits']})" if not D.nothing(row.get('Waits', '–')) else '')
    return t

def wall_sheet(pdf, code, w, its, n):
    Wc, Hc, top = R.wall_size(w, its); rows = len(its)
    N = next(s for s in (20, 25, 30, 35, 40, 50, 60) if Wc * 10 / s <= 277 and Hc * 10 / s + rows * 4.6 + 12 <= 168)
    fig, ax, W, H = sheet(pdf, True)
    ax.text(10, 198, f"{ROOMS[code]} · {w['title']}", fontsize=15, fontweight='bold', va='center')
    ax.text(W - 10, 198, f'wall sheet {n} · Hrnetička flat · {TODAY}', fontsize=7, ha='right', va='center', color='#555')
    plain = re.sub(r'\s*\("[^"]*"\)', '', w['behind'])
    ax.text(10, 191.5, f"{plain} · {round(w['L'])} cm long · seen from inside the room · scale 1:{N} (1 cm on paper = {N} cm on the wall)", fontsize=8, va='center', color='#333')
    wd, hd = Wc * 10 / N, Hc * 10 / N
    R.draw_wall(fig.add_axes([10 / W, (187 - hd) / H, wd / W, hd / H]), code, w, its, k=NATIVE / N)
    y = 187 - hd - 5; cols = (10, 19, 62, 118, 136, 190)
    for x, t in zip(cols, ('No.', 'What', 'Code', 'Height', 'Along the wall', 'Do')): ax.text(x, y, t, fontsize=7.5, fontweight='bold', va='center')
    ax.plot([10, W - 10], [y - 2.4, y - 2.4], color='#888', lw=0.5)
    for it in its:
        y -= 4.6; fc, ec, tc = R.COL[it['st']]
        ax.add_patch(Circle((13, y), 1.9, fc=fc, ec=ec, lw=0.8)); ax.text(13, y - 0.1, str(it['num']), fontsize=6, fontweight='bold', color=tc, ha='center', va='center')
        t = f"{KIND.get(it['kind'], it['kind'])}: {what(it)}"
        for x, s in zip(cols[1:], (t[:30] + ('…' if len(t) > 30 else ''), it['code'], f"{it['h']} cm", R.reference(w, R.along(w, it)), todo(it))):
            ax.text(x, y, s, fontsize=7.5, va='center', color='#a01810' if it['st'] == 'wait' and x == cols[-1] else '#111')
    ax.text(10, 13.5, 'Blue dot = new · blue ring = existing, changes · grey = stays · red = do not drill yet · dashed line = the new cable (a proposal) · heights to the centre', fontsize=6, va='center', color='#444')
    pdf.savefig(fig); plt.close(fig)

def shape(it):
    """Real-size outline of an item, in mm around its reference point: the pieces from the model, (width, height, pieces, note). None = too big or not in the model."""
    c = it['code']; ps = D.SHAPES.get(c, []); ps = [p for p in ps if p['front']] or ps
    if c in LIGHTS: return None                                                                # a lamp: only its outlet is marked
    w = it.get('wall'); out = []
    for p in ps:
        ex = abs(p['w'] * math.cos(p['ang'])) + abs(p['d'] * math.sin(p['ang'])); ey = abs(p['w'] * math.sin(p['ang'])) + abs(p['d'] * math.cos(p['ang']))
        hor = not w or w['ax'] == 'h'; ext = ex if hor else ey
        du = (R.u(w, R.along(w, p)) - R.u(w, R.along(w, it))) if w else p['x'] - it['x']
        out.append(((du - ext / 2) * 10, (p['el'] - it['h']) * 10, ext * 10, p['h'] * 10))
    if not out and it['kind'] == 'button': out = [(-60, -40, 120, 80)]                      # VIMAR 3-module plate (the bed boxes have no front in the model)
    if not out: return None
    x0, y0 = min(o[0] for o in out), min(o[1] for o in out); x1, y1 = max(o[0] + o[2] for o in out), max(o[1] + o[3] for o in out)
    if x1 - x0 > 180 or y1 - y0 > 250 or (x1 - x0 < 30 and y1 - y0 < 30): return None
    return x0, y0, x1, y1, out

def card(it, code):
    """(width, height, draw(ax, x, y)) of one cut-out in mm; x, y = its bottom left corner on the sheet."""
    sh = shape(it); c = it['code']; fc, ec, tc = R.COL[it['st']]
    if sh: x0, y0, x1, y1, pieces = sh
    else: x0, y0, x1, y1, pieces = -40, -30, 40, 30, []                                         # an outlet card: the cross marks where the cable comes out
    x0, x1 = min(x0, -27), max(x1, 27)                                                          # room for the text
    W, H = x1 - x0, y1 - y0
    where = f"{it['h']} cm high" + (f" · {R.reference(it['wall'], R.along(it['wall'], it))}" if it.get('wall') else '')
    place = it['place'].split(',')[0].lower() if it.get('wall') else it['place']
    lines = [(f"{ROOMS[code]} · {place}", 6.5, 'bold'), (c, 6.5, 'bold'), (f"{KIND.get(it['kind'], it['kind'])}: {what(it)}", 6, 'normal'),
             ('cross = ' + ('centre' if sh else 'the outlet') + f': {where}', 6, 'normal'), (todo(it), 6.5, 'bold')]
    def draw(ax, X, Y):
        ox, oy = X - x0, Y - y0                                                                  # the reference point on the sheet
        for px, py, pw, ph in pieces: ax.add_patch(Rectangle((ox + px, oy + py), pw, ph, fc='none', ec='#bbb', lw=0.6))
        ax.add_patch(Rectangle((X, Y), W, H, fc='none', ec='#111', lw=0.9, ls=(0, (4, 2.5)), zorder=7))                 # the cut line, on top
        k = R.front_kind(c)
        if k and k.startswith('ws') and sh:
            ws = k.split('+')
            for cx, f in zip(([-35.5, 35.5] if len(ws) > 1 else [0]), ws):
                ax.add_patch(Rectangle((ox + cx - 35, oy - 35), 70, 70, fc='none', ec='#aaa', lw=0.6))
                for dx in ((-17.5, 17.5) if f == 'ws4' else (0,)):
                    if f == 'ws1': ax.add_patch(Circle((ox + cx, oy - 22), 3, fc='#bbb', ec='none')); continue
                    for sgn in (1, -1): ax.add_patch(Polygon([(ox + cx + dx - 4, oy + 9 * sgn), (ox + cx + dx + 4, oy + 9 * sgn), (ox + cx + dx, oy + 15 * sgn)], closed=True, fc='#bbb', ec='none'))
        ax.plot([ox - 6, ox + 6], [oy, oy], color='#d12a1f', lw=0.5); ax.plot([ox, ox], [oy - 6, oy + 6], color='#d12a1f', lw=0.5)
        ax.add_patch(Circle((X + 7.5, Y + H - 7.5), 5, fc=fc, ec=ec, lw=1)); ax.text(X + 7.5, Y + H - 7.6, str(it['num']), fontsize=10, fontweight='bold', color=tc, ha='center', va='center')
        ty = Y + H - 5.2
        for t, fs, wt in lines:
            for ln in textwrap.wrap(t, max(12, int((W - 17) / (fs * 0.21)))):
                if ty < Y + 2.5: break
                ax.text(X + 15, ty, ln, fontsize=fs, fontweight=wt, va='center', color='#a01810' if t.startswith('DO NOT') else '#111', zorder=6,
                        bbox=dict(boxstyle='square,pad=0.08', fc='white', ec='none', alpha=0.85)); ty -= fs * 0.44
            ty -= 0.5
    return W, H, draw

def cut_sheets(pdf, cards):
    """Cards in the order given, in rows from the top; a new sheet when one is full."""
    n = 0; fig = ax = None
    def new():
        nonlocal fig, ax, n; n += 1
        fig, ax, W, H = sheet(pdf, False)
        ax.text(10, 289, f'Cut-outs · sheet {n}', fontsize=11, fontweight='bold', va='center')
        ax.text(200, 289, f'real size · cut along the dashed lines · the number is the dot on the wall sheet · {TODAY}', fontsize=6.5, ha='right', va='center', color='#444')
        return 10, 283, 0
    x, y, rowh = 0, 0, 0
    for W, H, draw in cards:
        if fig is None: x, y, rowh = new()
        if x + W > 200: x, y, rowh = 10, y - rowh - 5, 0
        if y - H < 14:
            pdf.savefig(fig); plt.close(fig); x, y, rowh = new()
        draw(ax, x, y - H); x += W + 5; rowh = max(rowh, H)
    if fig is not None: pdf.savefig(fig); plt.close(fig)
    return n

def write(codes=None, path=None):
    path = path or os.path.join(D.W5, 'print.gen.pdf'); n = 0; cards = []
    with PdfPages(path, metadata={'Title': 'Hrnetička flat: wall sheets and cut-outs', 'CreationDate': None, 'ModDate': None, 'Creator': None, 'Producer': None}) as pdf:
        for code in (codes or list(ROOMS)):
            walls, real, items = R.room_items(code)
            for w in real:
                its = [it for it in items if it['place'] == w['title']]
                if its: n += 1; wall_sheet(pdf, code, w, its, n)
            cards += [card(it, code) for it in items if it['st'] != 'same']
        m = cut_sheets(pdf, cards)
    print(f'{n} wall sheets + {m} cut-out sheets ({len(cards)} cut-outs) -> {os.path.relpath(path, D.ROOT)}')

if __name__ == '__main__': write(sys.argv[1:] or None)
