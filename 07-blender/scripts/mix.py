#!/usr/bin/env python3
# One-time file, converts Blender renders into lux maps, lux table and mixer data, last modified by Fable 5.2 on 2026-12-04 16:35
"""Builds everything Zel looks at from the per-group renders of s15_blender.py (light adds up, so a mix = a sum):
 08-renders/luxmaps.gen.png, lux-table.gen.md and mixer-data.gen.js (the pictures for the light mixer). Fixed names (Zel, 2026-12-04):
 git keeps the history. Each view carries a stamp "v28 (2026-12-04 14:05)": the render set and the time of its newest
 raw render; the stamps live in 08-renders/render-state.gen.json.
Usage (repo root): <venv>/bin/python 07-blender/scripts/mix.py [raw dir = render/blender/out] [result dir = 08-renders]
The mixer app 09-mixer/light-mixer.html always loads ../08-renders/mixer-data.gen.js."""
import sys, os, json, io, base64, time, numpy as np, cv2, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); from tm import WB, EV
B7 = os.path.dirname(HERE); ROOT = os.path.dirname(B7)   # B7 = 07-blender (groups.json), ROOT = the repo
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'render', 'blender', 'out')
RES = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, '08-renders')
os.makedirs(RES, exist_ok=True)
cfg = json.load(open(os.path.join(B7, 'groups.json'))); GID = [g['id'] for g in cfg['groups']]; GL = {g['id']: g['label'] for g in cfg['groups']}
DAYG = next((g['id'] for g in cfg['groups'] if g.get('day')), None)
lum = json.load(open(os.path.join(OUT, 'lumens.json')))
safe = lambda v: v.replace(':', '_').replace(',', '_')
def raw(g, v, suffix=''): return os.path.join(OUT, g, safe(v) + suffix + '.npy')
def load(g, v, suffix=''):
    p = raw(g, v, suffix); return np.load(p).astype('float32') if os.path.exists(p) else None

# ---- version stamps per view ------------------------------------------------------------------------------------------
# render/blender/out/state.json (rerender.py) holds the number of the last render set; 08-renders/render-state.gen.json keeps per
# view the set and the time of its newest raw file. A view whose raw files are newer than its stamp gets the current set.
SP = os.path.join(RES, 'render-state.gen.json'); RS = json.load(open(SP)) if os.path.exists(SP) else {'version': 0, 'views': {}}
_st = os.path.join(OUT, 'state.json')
CUR = json.load(open(_st)).get('version', RS['version']) if os.path.exists(_st) else RS['version']
top = cfg['top']
for v in list(cfg['views']) + [top]:
    fs = [raw(g, v, s) for g in GID for s in (('', '_lux') if v == top else ('',)) if os.path.exists(raw(g, v, s))]
    if not fs: continue
    t = time.strftime('%Y-%m-%d %H:%M', time.localtime(max(os.path.getmtime(f) for f in fs)))
    if RS['views'].get(v, {}).get('t') != t: RS['views'][v] = {'v': CUR, 't': t}
RS['version'] = max(RS['version'], CUR)
open(SP, 'w').write('{"version": %d, "views": {\n' % RS['version'] + ',\n'.join(' %s: %s' % (json.dumps(k), json.dumps(v)) for k, v in RS['views'].items()) + '\n}}\n')   # one line per view
def stamp(v): s = RS['views'].get(v); return 'v%d (%s)' % (s['v'], s['t']) if s else ''
TITLE = 'Hrnetička lighting – v%d' % RS['version']
print(TITLE, '| top view', stamp(top))

# day pictures: neutral white balance (the lamp white balance would turn daylight blue) and one shorter exposure, the same for
# all views and all versions, so day pictures compare between versions (the eye adapts; lux values stay real).
# v22: fixed at the v21 value (it was computed per version: median over views of night/day 90th percentile x 0.7).
DAYK = 0.0234
DAYWB = np.array([1.05, 1.0, 0.9], 'float32') / WB           # neutral, a touch warm: sun 5500 K plus blue sky light
def prep(g, a): return a * DAYK * DAYWB if g == DAYG else a

# ---- lux maps and table ----------------------------------------------------------------------------------------------
x0, y0, x1, y1 = [float(t) for t in top[4:].split(',')]
ROOMS = {'Living room (all)': (613, 1465, 306, 774), 'Kitchen worktop N (front edge)': (680, 870, 347, 368), 'Dining table': (780, 960, 535, 635), 'Sofa area': (1150, 1450, 520, 750),
         'Desk (living)': (1085, 1158, 310, 450), 'Master bedroom': (233, 603, 306, 650), 'Hall entrance part': (41, 435, 660, 766), 'Corridor to the rooms': (435, 537, 766, 1061),
         'Kid room': (547, 822, 962, 1348), 'Kid room desk': (772, 822, 1114, 1234), 'Guest room': (225, 537, 1071, 1348), 'Guest room desk': (462, 537, 1185, 1345), 'Technical room': (547, 822, 784, 950),
         'Master bathroom vanity': (52, 212, 307, 352), 'Guest bathroom vanity': (378, 424, 845, 935)}
levels = [0, 5, 10, 20, 30, 50, 75, 100, 150, 200, 300, 500, 1000, 2000, 5000]
luxg = {}
for g in GID:
    a = load(g, top, '_lux')
    if a is not None: luxg[g] = cv2.blur(cv2.medianBlur(a, 5), (9, 9))
if len(luxg) == len(GID):
    sy, sx = next(iter(luxg.values())).shape[0] / (y1 - y0), next(iter(luxg.values())).shape[1] / (x1 - x0); rows = []
    P = cfg['presets']; fig, ax = plt.subplots(2, 3, figsize=(24, 12.5)); ax = ax.ravel()
    for i, p in enumerate(P):
        lux = sum(luxg[g] for g in p['on']) * p.get('w', 100) / 100
        im = ax[i].imshow(lux, extent=(x0, x1, y1, y0), cmap='turbo', norm=BoundaryNorm(levels, 256)); ax[i].set_title(p['id'] + '  ' + p['label'], fontsize=12); ax[i].set_xticks([]); ax[i].set_yticks([])
        rows.append([p['id']] + [float(np.median(lux[int((c - y0) * sy):int((d - y0) * sy), int((a - x0) * sx):int((b - x0) * sx)])) for a, b, c, d in ROOMS.values()])
    for j in range(len(P), 6): ax[j].axis('off')
    fig.colorbar(im, ax=ax[-1], ticks=levels, fraction=0.5, label='lux on floors and furniture tops'); plt.tight_layout()
    fig.text(0.5, 0.02, 'Top view rendered: ' + stamp(top), ha='center', va='bottom', fontsize=16, color='0.25')
    plt.savefig(os.path.join(RES, 'luxmaps.gen.png'), dpi=75); plt.close()
    with open(os.path.join(RES, 'lux-table.gen.md'), 'w') as fo:
        fo.write('Top view (lux map) rendered: %s\n\n' % stamp(top) + '\n'.join('- **%s**: %s' % (p['id'], p['label']) for p in P) + '\n\n| Median lux | ' + ' | '.join(r[0] for r in rows) + ' |\n|---|' + '---|' * len(rows) + '\n')
        for k, n in enumerate(ROOMS): fo.write('| ' + n + ' | ' + ' | '.join('%.0f' % r[k + 1] for r in rows) + ' |\n')
    print(open(os.path.join(RES, 'lux-table.gen.md')).read())

# ---- HTML mixer -------------------------------------------------------------------------------------------------------
GAMMA = 2.4
def enc_rgb(lin):
    x = np.maximum(lin * WB, 0); M = float(min(x.max(), max(np.percentile(x, 99.9), 4.0 / EV))) or 1e-6
    b = (np.clip(x / M, 0, 1) ** (1 / GAMMA) * 255 + 0.5).astype('uint8'); buf = io.BytesIO(); Image.fromarray(b).save(buf, 'JPEG', quality=82, optimize=True)
    return {'m': round(M, 6), 'src': 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()}
def enc_lux(a):
    M = float(a.max()) or 1e-6; b = (np.clip(a / M, 0, 1) ** (1 / GAMMA) * 255 + 0.5).astype('uint8'); buf = io.BytesIO(); Image.fromarray(b).save(buf, 'PNG', optimize=True)
    return {'m': round(M, 3), 'src': 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()}
views = []
for view, vc in cfg['views'].items():
    imgs = {g: load(g, view) for g in GID}
    if any(v is None for v in imgs.values()): continue
    views.append({'id': view, 'label': view[3:].replace('-', ' '), 'area': vc['area'], 'kind': 'photo', 'stamp': stamp(view), 'g': {g: enc_rgb(prep(g, a)) for g, a in imgs.items()}})
tops = {g: load(g, top) for g in GID}
if all(v is not None for v in tops.values()) and len(luxg) == len(GID):
    views.append({'id': 'top', 'label': 'top view (ceiling removed)', 'area': 'Whole flat', 'kind': 'photo', 'stamp': stamp(top), 'g': {g: enc_rgb(prep(g, a)) for g, a in tops.items()}})
    views.append({'id': 'lux', 'label': 'lux map', 'area': 'Whole flat', 'kind': 'lux', 'stamp': stamp(top), 'g': {g: enc_lux(a) for g, a in luxg.items()}})
cm = plt.get_cmap('turbo'); pal = [[int(c * 255) for c in cm(i / (len(levels) - 1))[:3]] for i in range(len(levels))]
data = {'title': TITLE, 'version': RS['version'], 'groups': [{'id': g['id'], 'label': g['label'], 'lm': lum.get(g['id'], 0), 'day': bool(g.get('day'))} for g in cfg['groups']], 'dayk': DAYK, 'presets': cfg['presets'], 'views': views,
        'wb': [float(v) for v in WB], 'ev': EV, 'gamma': GAMMA, 'levels': levels, 'pal': pal, 'rect': [x0, y0, x1, y1], 'zones': {k: list(v) for k, v in ROOMS.items()},
        'lamp': cfg['lamps']['gu10']['source']}
js = 'window.MIXER_DATA = ' + json.dumps(data) + ';\n'
open(os.path.join(RES, 'mixer-data.gen.js'), 'w').write(js); print('mixer-data.gen.js', round(len(js) / 1e6, 1), 'MB,', len(views), 'views')
