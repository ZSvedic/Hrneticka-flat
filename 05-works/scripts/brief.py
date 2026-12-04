#!/usr/bin/env python3
# One-time file, converts the model (.sh3d) and smart-home-brief.md into the switch plan PNG and the brief PDF for the smart-home consultants, last modified by Opus 5.5 on 2026-12-04 12:30
"""Smart-home brief for the consultants (English).
Reads switch, button and display positions from the model by code (never from markdown), draws a plan with one numbered marker per
switch place, rewrites the numbered switch list between the markers <!-- switch-list --> and <!-- /switch-list --> in
05-works/smart-home-brief.md, and prints the brief with the plan to 05-works/smart-home-brief.pdf (headless Chrome), followed by the
front view of every box (05-works/scripts/boxes.py, English).
Usage (repo root): <venv>/bin/python 05-works/scripts/brief.py 04-model/Hrneticka.sh3d"""
import sys, os, re, math, html, subprocess, zipfile, xml.etree.ElementTree as ET
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib import patheffects

SRC = sys.argv[1]
DOC = '05-works/smart-home-brief'
WK = os.path.abspath('render/brief'); os.makedirs(WK, exist_ok=True)
root = ET.fromstring(zipfile.ZipFile(SRC).read('Home.xml')) if SRC.endswith('.sh3d') else ET.parse(SRC).getroot()

# ---- switch places, in the order of the list. kind: scene, master, display, bed, shutter. Text: what the front does.
SW = [
    ('hall-switch-2', 'Hall', 'master', 'By the front door (handle side): "ALL OFF" button (Shelly Wall Switch 1) + living group up/down (Wall Switch 2)'),
    ('hall-switch-1', 'Hall', 'scene', 'Living group up/down (by the Master bedroom door)'),
    ('hall-switch-3', 'Hall', 'scene', 'Guest bathroom up/down + fan button (outside its door): Shelly Wall Switch 4'),
    ('living-switch-1', 'Living room', 'scene', 'Living group up/down (by the Hall door)'),
    ('living-display-1', 'Living room', 'display', 'NEW box: Shelly Wall Display X2i, next to living-switch-1'),
    ('living-switch-2', 'Living room', 'shutter', 'East and west shutter of the terrace door, each with its own up/down (Wall Switch 4) + Terrace up/down (Wall Switch 2)'),
    ('living-switch-3', 'Living room', 'shutter', 'Shutter up/down'),
    ('living-switch-4', 'Living room', 'shutter', 'Shutter up/down'),
    ('masbed-switch-2', 'Master bedroom', 'scene', 'Master bedroom up/down (by the door)'),
    ('masbed-button-1', 'Master bedroom', 'bed', 'Bed up/down pair (VIMAR 09066 push-buttons), north side, in the existing box with the Schuko'),
    ('masbed-button-2', 'Master bedroom', 'bed', 'Bed up/down pair (VIMAR 09066 push-buttons), south side, in the existing box; the Schuko becomes a narrow socket'),
    ('masbed-switch-1', 'Master bedroom', 'shutter', 'Window shutters up/down + Balcony up/down (by the balcony door)'),
    ('masbed-switch-3', 'Master bedroom', 'scene', 'Master bathroom up/down + fan button (outside its door): Shelly Wall Switch 4'),
    ('tech-switch-1', 'Technical room', 'scene', 'Technical room up/down (by the door)'),
    ('kid-switch-1', 'Kid room', 'scene', 'Kid room up/down (by the door)'),
    ('kid-switch-2', 'Kid room', 'shutter', 'East terrace door: shutter up/down + Terrace up/down (Shelly Wall Switch 4)'),
    ('kid-switch-3', 'Kid room', 'shutter', 'Terrace-door shutter up/down'),
    ('guest-switch-2', 'Guest room', 'scene', 'Guest room up/down (by the door)'),
    ('guest-switch-1', 'Guest room', 'shutter', 'Window shutter up/down (west of the window)'),
    ('tech-switch-2', 'Technical room', 'shutter', 'Terrace-door shutter up/down (south wall, by the door)'),
    ('tech-hub-1', 'Technical room', 'hub', 'Home Assistant Green with power and network socket (exact spot to be confirmed)'),
    ('living-presence-1', 'Living room', 'presence', 'NEW USB-C box (VIMAR 09292.C) with a Shelly Presence Gen4 just above it, on a 45° wedge turned to the sofa; at 200, above the living-switch-1 column'),
    ('hall-presence-1', 'Hall', 'presence', 'NEW USB-C box (VIMAR 09292.C) with a Shelly Presence Gen4 just above it, looking down the Corridor (Hall and Corridor share it); at 200, east of hall-socket-1'),
    ('masbed-presence-1', 'Master bedroom', 'presence', 'NEW USB-C box (VIMAR 09292.C) with a Shelly Presence Gen4 just above it; at 200, above masbed-switch-2'),
    ('masbath-presence-1', 'Master bathroom', 'presence', 'NEW USB-C box (VIMAR 09292.C) with a Shelly Presence Gen4 just above it; beside the hair-dryer socket masbath-socket-1, at its height (or in its box)'),
    ('guesbath-presence-1', 'Guest bathroom', 'presence', 'NEW USB-C box (VIMAR 09292.C) with a Shelly Presence Gen4 just above it; beside the hair-dryer socket guesbath-socket-1, at its height (or in its box)'),
    ('tech-presence-1', 'Technical room', 'presence', 'NEW USB-C box (VIMAR 09292.C) with a Shelly Presence Gen4 just above it; at 200, above tech-switch-1'),
    ('kid-presence-1', 'Kid room', 'presence', 'NEW USB-C box (VIMAR 09292.C) with a Shelly Presence Gen4 just above it; at 200, above kid-switch-1'),
    ('guest-presence-1', 'Guest room', 'presence', 'NEW USB-C box (VIMAR 09292.C) with a Shelly Presence Gen4 just above it; at 200, above guest-switch-2'),
]
STYLE = {'master': ('s', '#c62828', 'master "all off" + scenes'), 'scene': ('s', '#1565c0', 'room-group up/down'),
         'display': ('*', '#6a1b9a', 'wall display'), 'bed': ('o', '#2e7d32', 'bed switch'),
         'hub': ('P', '#00838f', 'hub (Home Assistant Green)'), 'presence': ('D', '#558b2f', 'presence sensor (USB-C box)'),
         'shutter': ('^', '#ef6c00', 'shutter (+ Terrace / Balcony pair where noted)')}

POS = {}
for e in root.iter('pieceOfFurniture'):
    n = e.get('name', ''); m = re.match(r'([a-z]+(?:-[a-z]+)*-\d+)(: outlet| – as built)', n)
    if m and (m.group(2) == ': outlet' or m.group(1) not in POS):
        POS[m.group(1)] = (float(e.get('x')), float(e.get('y')))
missing = [c for c, *_ in SW if c not in POS]
if missing: sys.exit(f'not in the model: {missing}')

# ---- plan: rooms, walls, openings, numbered markers
def f(e, k): return float(e.get(k) or 0)
fig, ax = plt.subplots(figsize=(11, 12)); ax.set_aspect('equal'); ax.invert_yaxis(); ax.axis('off')
GROUPCOL = {'Living room': '#e3ecf7', 'Hall': '#e3ecf7', 'Terrace': '#f1f1ee', 'Balcony': '#f1f1ee'}
for rm in root.iter('room'):
    pts = [(f(p, 'x'), f(p, 'y')) for p in rm.iter('point')]
    ax.add_patch(Polygon(pts, closed=True, fc=GROUPCOL.get(rm.get('name'), '#f6f4ef'), ec='none', zorder=0))
    cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
    if rm.get('name') == 'Hall': cx, cy = 150, 700   # centre of the Hall's entrance part (the outline's centroid falls in the Guest bathroom)
    name = {'Hall': 'Hall + Corridor', 'Master bedroom': 'Master\nbedroom', 'Master bathroom': 'Master\nbathroom', 'Guest bathroom': 'Guest\nbathroom', 'Technical room': 'Technical\nroom'}.get(rm.get('name'), rm.get('name'))
    ax.text(cx, cy, name, ha='center', va='center', fontsize=9, color='#666', style='italic', zorder=2,
            path_effects=[patheffects.withStroke(linewidth=3, foreground='white')])
for w in root.iter('wall'):
    x1, y1, x2, y2, t = f(w, 'xStart'), f(w, 'yStart'), f(w, 'xEnd'), f(w, 'yEnd'), f(w, 'thickness')
    L = math.hypot(x2 - x1, y2 - y1); a = math.atan2(y2 - y1, x2 - x1); c, s = math.cos(a), math.sin(a)
    hw, ht = L / 2, t / 2; mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    ax.add_patch(Polygon([(mx + u * c - v * s, my + u * s + v * c) for u, v in ((-hw, -ht), (hw, -ht), (hw, ht), (-hw, ht))],
                         closed=True, fc='#555', ec='none', zorder=3))
for d in root.iter('doorOrWindow'):
    x, y, w, dp = f(d, 'x'), f(d, 'y'), f(d, 'width'), f(d, 'depth'); a = f(d, 'angle'); c, s = math.cos(a), math.sin(a)
    if 'balustrade' in d.get('name', '') or 'Shower' in d.get('name', ''): continue
    hw, hd = w / 2, dp / 2 + 1
    ax.add_patch(Polygon([(x + u * c - v * s, y + u * s + v * c) for u, v in ((-hw, -hd), (hw, -hd), (hw, hd), (-hw, hd))],
                         closed=True, fc='white', ec='#999', lw=0.5, zorder=4))
MOVE = {'hall-switch-1': (-4, 14), 'masbed-switch-2': (4, -10), 'living-display-1': (10, 0), 'living-presence-1': (-18, 0), 'masbed-presence-1': (-16, -6),
        'kid-presence-1': (0, 18), 'guest-presence-1': (-18, 0), 'tech-presence-1': (0, -18)}  # drawing only (cm): pulls apart markers that touch
OFF = {'hall-switch-1': (-18, -5), 'masbed-switch-2': (4, 9), 'living-switch-1': (-4, 9), 'tech-hub-1': (-18, -14), 'living-display-1': (9, -12),
       'guest-presence-1': (-24, -9), 'tech-presence-1': (9, 3)}  # label offsets (points) where two places touch
for i, (code, room, kind, text) in enumerate(SW, 1):
    x, y = POS[code]; dx, dy = MOVE.get(code, (0, 0)); x, y = x + dx, y + dy; mk, col, _ = STYLE[kind]
    ax.plot(x, y, mk, ms=15 if mk == '*' else 8 if mk == 'D' else 11, color=col, mec='white', mew=1.2, zorder=6)
    ax.annotate(str(i), (x, y), xytext=OFF.get(code, (9, -9)), textcoords='offset points', fontsize=9, weight='bold', color=col, zorder=7,
                path_effects=[patheffects.withStroke(linewidth=3, foreground='white')])
for kind, (mk, col, lab) in STYLE.items():
    ax.plot([], [], mk, color=col, ms=9, label=lab)
ax.legend(loc='lower left', fontsize=8, frameon=False, bbox_to_anchor=(0, -0.04))
x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim()
ax.annotate('N', xy=(x1 - 20, y1 + 40), xytext=(x1 - 20, y1 + 110), ha='center', fontsize=11, weight='bold',
            arrowprops=dict(arrowstyle='->', lw=1.5))
ax.plot([x0 + 10, x0 + 110], [y1 + 40, y1 + 40], color='#333', lw=2); ax.text(x0 + 60, y1 + 30, '1 m', ha='center', fontsize=8)
ax.set_title('Hrnetička flat: switch and sensor places (numbers = list in the brief)', fontsize=12)
fig.savefig(f'{DOC}-plan.png', dpi=130, bbox_inches='tight'); plt.close(fig)

# ---- the numbered list inside the markdown
rows = ['| # | Code | Room | Front and purpose |', '|---|---|---|---|']
rows += [f'| {i} | {c} | {r} | {t} |' for i, (c, r, k, t) in enumerate(SW, 1)]
md = open(f'{DOC}.md').read()
md = re.sub(r'(<!-- switch-list -->\n).*?(<!-- /switch-list -->)', lambda m: m.group(1) + '\n'.join(rows) + '\n' + m.group(2), md, flags=re.S)
assert rows[2] in md, 'switch list not written'
open(f'{DOC}.md', 'w').write(md)

# ---- PDF: markdown → simple HTML → headless Chrome
REPO = 'https://github.com/ZSvedic/Hrneticka-flat/blob/main/'   # relative links in the PDF point to the public repo
def inline(s):
    s = html.escape(s)
    s = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', lambda m: f'<img src="{os.path.abspath("05-works/" + m.group(2))}" alt="{m.group(1)}">', s)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{m.group(2) if m.group(2).startswith("http") else REPO + os.path.normpath("05-works/" + m.group(2))}">{m.group(1)}</a>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s); s = re.sub(r'`(.+?)`', r'<code>\1</code>', s)
    return s
out, table, lst = [], False, None
for l in md.split('\n'):
    if l.startswith('<!--'): continue
    if l.startswith('|---'): continue
    if l.startswith('|'):
        cells = [c.strip() for c in l.strip('|').split('|')]
        if not table: out.append('<table><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in cells) + '</tr>'); table = True
        else: out.append('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in cells) + '</tr>')
        continue
    if table: out.append('</table>'); table = False
    m = re.match(r'(- |\d+\. )(.*)', l)
    if m:
        tag = 'ul' if m.group(1) == '- ' else 'ol'
        if lst != tag:
            if lst: out.append(f'</{lst}>')
            out.append(f'<{tag}>'); lst = tag
        out.append(f'<li>{inline(m.group(2))}</li>'); continue
    if lst and not l.startswith('  '): out.append(f'</{lst}>'); lst = None
    if l.startswith('# '): out.append(f'<h1>{inline(l[2:])}</h1>')
    elif l.startswith('## '): out.append(f'<h2>{inline(l[3:])}</h2>')
    elif l.startswith('### '): out.append(f'<h3>{inline(l[4:])}</h3>')
    elif l.strip(): out.append(f'<p>{inline(l)}</p>')
if table: out.append('</table>')
if lst: out.append(f'</{lst}>')
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Hrnetička smart-home brief</title><style>
@page{{size:A4;margin:14mm}} body{{font:10pt/1.4 system-ui,-apple-system,"Segoe UI",sans-serif;color:#111}}
h1{{font-size:17pt;margin:0 0 6px}} h2{{font-size:13pt;margin:16px 0 5px;break-after:avoid;border-bottom:1px solid #ccc}}
h3{{font-size:11pt;margin:12px 0 4px;break-after:avoid}} p,li{{margin:3px 0}} img{{width:100%;break-inside:avoid}}
table{{border-collapse:collapse;width:100%;font-size:8.6pt;margin:4px 0 8px}} th,td{{border:1px solid #aaa;padding:3px 5px;vertical-align:top;text-align:left}}
th{{background:#eee}} tr{{break-inside:avoid}} tr:first-child,tr:nth-child(2){{break-after:avoid}} code{{font-size:8.6pt}} a{{color:#1565c0}}
</style></head><body>{''.join(out)}</body></html>'''
open(f'{WK}/brief.html', 'w').write(page)
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless=new', '--no-pdf-header-footer',
                f'--print-to-pdf={WK}/brief-text.pdf', f'file://{WK}/brief.html'], check=True, capture_output=True)
VTXT = re.search(r'\*\*Version:\*\* (v\d+ \([\d-]+\))', md).group(1)
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'boxes.py'), SRC, 'en', f'{WK}/boxes-en.pdf', VTXT], check=True, stdout=subprocess.DEVNULL)
subprocess.run(['pdfunite', f'{WK}/brief-text.pdf', f'{WK}/boxes-en.pdf', f'{DOC}.pdf'], check=True)
print(f'written: {DOC}.md (switch list), {DOC}-plan.png, {DOC}.pdf; {len(SW)} switch places')
