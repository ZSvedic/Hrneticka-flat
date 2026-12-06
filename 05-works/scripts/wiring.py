# One-time file, converts the tables of 05-works/wiring.md to one wiring drawing per Shelly module, last modified by Fable 5.2 on 2026-12-06 17:00
"""Wiring drawings for the electrician: one per section of 05-works/wiring.md that has a table "Terminal | Wire | Goes to".
A drawing is the module with its screws, and from each screw one line to what it is joined to. The colour of a wire is also written
on its line, so the drawing reads on a black-and-white print.
Writes 05-works/img/wiring-<section>.gen.svg (shown in wiring.md). sheets.py puts the same drawings on the last pages of the print file.
Usage (repo root): <venv>/bin/python 05-works/scripts/wiring.py     (needs matplotlib)"""
import os, re, textwrap
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import data as D

plt.rcParams.update({'svg.fonttype': 'none', 'svg.hashsalt': 'hrneticka'})
PATH = os.path.join(D.W5, 'wiring.md'); IMG = os.path.join(D.W5, 'img'); MM = 1 / 25.4
FONT = ['DejaVu Sans', 'Helvetica', 'Arial', 'sans-serif']      # the first has ▲ ▼ ⊥; the others are for a browser without it
INTRO = {}
SECTIONS = [(t, INTRO.get(t, ''), rows) for t, rows in D.tables(PATH, strict=False, intro=INTRO).items() if rows and 'Terminal' in rows[0]]
_rules = re.search(r'^## Rules\n(.*?)(?=^## )', open(PATH, encoding='utf-8').read(), re.S | re.M)
RULES = [re.sub(r'\[([^\]]*)\]\([^)]*\)|[`*]', lambda m: m.group(1) or '', l[2:]) for l in (_rules.group(1).splitlines() if _rules else []) if l.startswith('- ')]
WIRECOL = {'brown': '#7a4a1e', 'blue': '#1f6fd1', 'black': '#111', 'grey': '#888', 'red': '#d12a1f'}
PITCH, BOX, LINE, WRAP = 8.5, 40, 86, 62                       # mm per screw, width of the module, where a line ends, characters per line of "Goes to"

def plain(t): return re.sub(r'\[([^\]]*)\]\([^)]*\)|[`*]', lambda m: m.group(1) or '', t)
def size(sec):
    """Width and height of a drawing in mm."""
    return 190, len(sec[2]) * PITCH + 9
def draw(ax, sec, x, y, k=1.0):
    """One drawing with its top left corner at x, y, on an axes in mm. k = text size factor."""
    title, intro, rows = sec; n = len(rows); top = y - 7
    ax.text(x, y - 2.5, title.split(': ')[-1], fontsize=8 * k, fontweight='bold', va='center', fontfamily=FONT)
    ax.add_patch(Rectangle((x, top - n * PITCH), BOX, n * PITCH, fc='#f2f2f2', ec='#222', lw=1.1))
    for i, r in enumerate(rows):
        cy = top - (i + 0.5) * PITCH; wire = plain(r['Wire']); free = D.nothing(wire)
        ax.add_patch(Rectangle((x + BOX - 23, cy - 3), 23, 6, fc='white', ec='#222', lw=0.8))
        ax.text(x + BOX - 11.5, cy, plain(r['Terminal']), fontsize=6.6 * k, fontweight='bold', ha='center', va='center', fontfamily=FONT)
        if not free:
            col = next((c for w, c in WIRECOL.items() if re.search(rf'\b{w}\b', wire)), '#555')
            ax.plot([x + BOX, x + LINE], [cy, cy], color=col, lw=2.2 if 'front' not in wire and 'thin' not in wire else 1.2, solid_capstyle='butt',
                    ls=(0, (4, 1.5)) if 'front' in wire or 'thin' in wire else '-')      # the thin wires of a front or a 24 V cable: dashed
            ax.text(x + (BOX + LINE) / 2, cy + 2.4, wire, fontsize=6 * k, ha='center', va='center', color='#222', fontfamily=FONT)
        lines = textwrap.wrap(plain(r['Goes to']), WRAP)
        for j, ln in enumerate(lines):
            ax.text(x + (LINE + 2.5 if not free else BOX + 4), cy + (len(lines) - 1) * 1.5 - j * 3, ln, fontsize=7 * k, va='center', color='#111' if not free else '#777', fontfamily=FONT)

def write():
    os.makedirs(IMG, exist_ok=True)
    for sec in SECTIONS:
        W, H = size(sec); fig = plt.figure(figsize=(W * MM, H * MM), facecolor='white'); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')
        draw(ax, sec, 2, H - 1)
        fig.savefig(os.path.join(IMG, f'wiring-{D.aid(sec[0])}.gen.svg'), format='svg', metadata={'Date': None, 'Creator': None}); plt.close(fig)
    print(f'{len(SECTIONS)} wiring drawings -> 05-works/img/')

if __name__ == '__main__': write()
