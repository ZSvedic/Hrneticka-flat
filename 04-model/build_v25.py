#!/usr/bin/env python3
"""Hrneticka v24 -> v25 Home.xml (Zel, 2026-11-29).
 a  "room 5" -> "guest room" in every name.
 b  Guest room east light A13: y 1203 -> 1166, halfway between the open door leaf (south edge 1146.7) and the desk (north edge 1185); 175.
 c  Guest room west light (up/down over the sofa bed): y 1175.3 -> 1166, centre about 149 -> 175: straight across from A13.
 d  Bathrooms: the three catalogue washbasins and the two mirrors go. New, all floating, black (option A):
    ensuite   vanity 160x46x45 (top 78) on the north wall, two oval vessel basins 50x35x14 (black outside, white inside),
              two square mirrors 70x70 (135-205) over the basins; the west one covers the mirror-light outlet M1 (x 95, 200).
    bathroom  vanity 90x46x45 (top 78) on the east wall, y 845-935, one vessel basin 60x40x14, mirror 70x70 at y 860-930
              (135-205), clear of the switch at y 849.
    Mirror border lights: 12 strip sources per mirror (4 points each), 1,000 lm per mirror (Zel, 2026-11-27, row 5), 2700 K;
    name prefix "Mirror bar" -> light set "mirrorbar", which is now in the ambient group.
Usage: build_v25.py <v24 Home.xml> <out Home.xml>"""
import sys, re, copy, uuid, xml.etree.ElementTree as ET
SRC, DST = sys.argv[1], sys.argv[2]
tree = ET.parse(SRC); root = tree.getroot()
PARENT = {c: p for p in root.iter() for c in p}
def F(v): return f'{v:.2f}'.rstrip('0').rstrip('.')
def uid(kind): return f'{kind}-{uuid.uuid4()}'
def named(prefix, tag=None):
    return [e for e in root.iter() if (tag is None or e.tag == tag) and (e.get('name') or '').startswith(prefix)]
def one(prefix, tag=None):
    es = named(prefix, tag); assert len(es) == 1, (prefix, len(es)); return es[0]
def remove(e): PARENT[e].remove(e)
log = []

# ---- a  room 5 -> guest room ----------------------------------------------------------------------------------------------
n = 0
for e in root.iter():
    nm = e.get('name')
    if nm and re.search(r'[Rr]oom 5', nm):
        e.set('name', re.sub(r'Room 5', 'Guest room', re.sub(r'room 5', 'guest room', nm))); n += 1
log.append(f'renamed room 5 -> guest room in {n} names')

# ---- b  A13 -> y 1166 -------------------------------------------------------------------------------------------------------
Y = 1166.0
WHERE = 'guest room east wall, halfway between the open door leaf and the desk, 182 from the south wall'
for e in [e for e in root.iter() if (e.get('name') or '').startswith(('A13 ', 'AmbA up: A13', 'AmbA down: A13'))]:
    nm = e.get('name'); e.set('y', F(Y))
    if nm.startswith('A13 wall light up/down'): e.set('name', f'A13 wall light up/down – {WHERE} (centre 175 above floor) (v25)')
    elif nm.startswith('A13 wall light bracket'): e.set('name', f'A13 wall light bracket – {WHERE} (v25)')
    elif nm.startswith('AmbA up'): e.set('name', f'AmbA up: A13 {WHERE} (v25)')
    else: e.set('name', f'AmbA down: A13 {WHERE} (v25: LEDARE 36 deg)')
log.append('A13: y 1166 (175)')

# ---- c  west light (A12) straight across -----------------------------------------------------------------------------------
fix = [e for e in named('Wall light - up/down - 3dwarehouse', 'pieceOfFurniture') if abs(float(e.get('y')) - 1175.34) < 1 and float(e.get('x')) < 300]
assert len(fix) == 1; fix = fix[0]
dz = 175 - (float(fix.get('elevation')) + float(fix.get('height')) / 2)
for e in [fix] + [l for l in named('White light source', 'light') if abs(float(l.get('y')) - 1175.34) < 1 and float(l.get('x')) < 300]:
    e.set('y', F(Y)); e.set('elevation', F(float(e.get('elevation')) + dz))
fix.set('name', 'A12 wall light up/down (shielded) – guest room west wall, over the sofa bed, straight across from A13 (centre 175) (v25)')
log.append(f'A12 (west): y 1166, raised {dz:.1f} to centre 175')

# ---- d  bathrooms -----------------------------------------------------------------------------------------------------------
for e in named('Washbasin', 'pieceOfFurniture'): remove(e)
mirror_tpl = one('Mirror 140×95', 'pieceOfFurniture'); remove(mirror_tpl); remove(one('Mirror 55×95', 'pieceOfFurniture'))
bars = named('Mirror bar', 'light'); bar_tpl = bars[0]
for e in bars: remove(e)
box_tpl = one('Desk 160×75 without drawer', 'pieceOfFurniture')
beanbag = one('Beanbag', 'pieceOfFurniture')
anchor = beanbag; parent = PARENT[beanbag]
def add(e):
    global anchor
    parent.insert(list(parent).index(anchor) + 1, e); anchor = e

def box(name, x, y, z, w, d, h, color, angle=None):
    e = copy.deepcopy(box_tpl); e.set('id', uid('pieceOfFurniture')); e.set('name', name)
    for k, v in dict(x=x, y=y, elevation=z, width=w, depth=d, height=h).items(): e.set(k, F(v))
    e.set('color', color)
    if angle is not None: e.set('angle', angle)
    add(e)

BLACK, BASIN_IN, CHROME = 'FF242424', 'FFF2F2F0', 'FFA8ADB2'
def basin(label, x, y, w, d, angle=None):
    for part, mdl, ww, dd, hh, z, col in (('outside', 'v25/basin_out.obj', w, d, 14, 78, 'FF1C1C1C'),
                                          ('inside', 'v25/basin_in.obj', w * 48 / 50, d * 33 / 35, 12, 80, BASIN_IN)):
        e = copy.deepcopy(beanbag); e.set('id', uid('pieceOfFurniture'))
        e.set('name', f'Vessel basin {w:.0f}×{d:.0f}, oval, black outside, white inside – {label} ({part}) (v25)')
        e.set('model', mdl); e.set('modelSize', '60000'); e.set('color', col)
        for k, v in dict(x=x, y=y, elevation=z, width=ww, depth=dd, height=hh).items(): e.set(k, F(v))
        if angle is not None: e.set('angle', angle)
        add(e)

def mirror(label, x, y, angle, axis):
    """70x70 mirror, 135-205, with 12 border-light sources in front of its edges; axis = wall direction ('x' or 'y')."""
    e = copy.deepcopy(mirror_tpl); e.set('id', uid('pieceOfFurniture'))
    e.set('name', f'Mirror 70×70 with LED border light (ambient) – {label}, 135-205 (v25)')
    for k, v in dict(x=x, y=y, elevation=135, width=70, depth=2, height=70).items(): e.set(k, F(v))
    if angle is not None: e.set('angle', angle)
    else: e.attrib.pop('angle', None)
    add(e)
    # source points 2.5 in front of the glass; aimed 100 cm straight out from the wall
    out = (0, 2.5) if axis == 'x' else (-2.5, 0)
    k = 0
    def light(kind, u, z):
        nonlocal k; k += 1
        px = x + (u if axis == 'x' else 0) + out[0]; py = y + (u if axis == 'y' else 0) + out[1]
        tx = px + (0 if axis == 'x' else -100); ty = py + (100 if axis == 'x' else 0)
        l = copy.deepcopy(bar_tpl); l.set('id', uid('light'))
        l.set('name', f'Mirror bar {kind}: {label} mirror border light {k:02d} {{lm=20.83 beam=120 k=2700 r=1}} -> {F(tx)},{F(ty)},{F(z)}')
        l.set('x', F(px)); l.set('y', F(py)); l.set('elevation', F(z)); add(l)
    for z in (137.5, 202.5):
        for u in (-20, 0, 20): light(axis, u, z)
    for u in (-32.5, 32.5):
        for z in (148.75, 170, 191.25): light('z', u, z)

# ensuite: north wall face y 306.5; vanity x 52-212
WY, VD = 306.5, 46
box('Floating vanity 160×46×45, black – ensuite north wall, top 78 (v25)', 132, WY + VD / 2, 33, 160, VD, 45, BLACK)
box('Vanity handle groove – ensuite (v25)', 132, WY + VD + 0.3, 70, 120, 0.6, 1.2, 'FF111111')
for bx in (92, 172):
    basin('ensuite', bx, WY + 26, 50, 35)
    box('Basin mixer, tall – ensuite (v25)', bx, WY + 4, 78, 3.5, 3.5, 28, CHROME)
    box('Basin mixer spout – ensuite (v25)', bx, WY + 9, 102, 3, 11, 2.5, CHROME)
    mirror('ensuite' + (' west' if bx < 132 else ' east'), bx, 308.51, None, 'x')
# guest bathroom: east wall face x 424.3; vanity y 845-935
WX = 424.3
box('Floating vanity 90×46×45, black – guest bathroom east wall, top 78 (v25)', WX - VD / 2, 890, 33, VD, 90, 45, BLACK)
box('Vanity handle groove – guest bathroom (v25)', WX - VD - 0.3, 890, 70, 0.6, 70, 1.2, 'FF111111')
basin('guest bathroom', WX - 26, 890, 60, 40, '1.5707964')
box('Basin mixer, tall – guest bathroom (v25)', WX - 4, 890, 78, 3.5, 3.5, 28, CHROME)
box('Basin mixer spout – guest bathroom (v25)', WX - 9, 890, 102, 11, 3, 2.5, CHROME)
mirror('guest bathroom', 424, 895, '1.57', 'y')
log.append('bathrooms: 3 washbasins and 2 mirrors out; 2 vanities, 3 vessel basins, 3 mirrors 70×70 with 36 border sources in')

root.set('name', 'Hrneticka-v25.sh3d')
tree.write(DST, encoding='UTF-8', xml_declaration=True)
print('\n'.join(log)); print('lights', len(list(root.iter('light'))), 'pieces', len(list(root.iter('pieceOfFurniture'))))
