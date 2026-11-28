#!/usr/bin/env python3
"""Hrneticka v22 -> v23 Home.xml (Zel, 2026-11-28).
 a  bedroom light 1 (A01) moves from the north wall (concrete) to the west wall (drywall to the ensuite), north of the
    ensuite door: y 343 (centre of the free wall between the NW corner, 306, and the door frame, 380), same height (205).
 b  room 5 desk light 13 (A13): it already matched Sara 16 (centre 175, wide-beam 60 deg down lamp). The room 5 desk is
    160 x 75 (Sara's 120 x 50), so the lamp goes up to centre 200: the 60 deg beam then spans about 150 cm on the desk.
 c  (groups.json) the laundry wall light 10 renders in the ambient group; in the flat it keeps its own switch.
Usage: build_v23.py <v22 Home.xml> <out Home.xml>"""
import sys, xml.etree.ElementTree as ET
SRC, DST = sys.argv[1], sys.argv[2]
tree = ET.parse(SRC); root = tree.getroot()
def F(v): return f'{v:.2f}'.rstrip('0').rstrip('.')
def one(prefix, tag=None):
    es = [e for e in root.iter() if (tag is None or e.tag == tag) and (e.get('name') or '').startswith(prefix)]
    assert len(es) == 1, (prefix, len(es)); return es[0]
def setf(e, **kv):
    for k, v in kv.items(): e.set(k, F(v))
log = []

# ---- a  A01: north wall -> west wall (drywall), north of the ensuite door ---------------------------------------------------
WALL, Y = 232.93, 343                                                    # bedroom west face (as-built switch at 233.68, 1.5 deep)
WHERE = 'bedroom west wall (drywall to the ensuite), north of the ensuite door, 37 from the NW corner'
lamp = one('A01 wall light up/down', 'pieceOfFurniture'); br = one('A01 wall light bracket', 'pieceOfFurniture')
setf(br, x=WALL + 1.5, y=Y, width=3, depth=4)                            # bracket 3 x 4, as on the east-wall lights
setf(lamp, x=WALL + 6.5, y=Y)
lamp.set('name', f'A01 wall light up/down – {WHERE} (centre 205 above floor) (v23: moved from the north concrete wall)')
br.set('name', f'A01 wall light bracket – {WHERE} (v23)')
for pre in ('AmbA up: A01', 'AmbA down: A01'):
    l = one(pre); setf(l, x=WALL + 6.5, y=Y); l.set('name', f'{pre} {WHERE} (v23)')
log.append(f'A01: x {WALL + 6.5:.2f} y {Y} (was 265, 312.38)')

# ---- b  A13: centre 175 -> 200 ------------------------------------------------------------------------------------------------
UP = 25
for e in [e for e in root.iter('pieceOfFurniture') if (e.get('name') or '').startswith('A13')]:
    setf(e, elevation=float(e.get('elevation')) + UP); e.set('name', e.get('name').replace('centre 175', 'centre 200').replace('(v22)', '(v23: 25 higher)'))
for pre in ('AmbA up: A13', 'AmbW down: A13'):
    l = one(pre); setf(l, elevation=float(l.get('elevation')) + UP); l.set('name', l.get('name').replace('(v22)', '(v23: centre 200)'))
log.append('A13: 25 higher, centre 200')

root.set('name', 'Hrneticka-v23.sh3d')
tree.write(DST, encoding='UTF-8', xml_declaration=True)
print('\n'.join(log)); print('lights', len(list(root.iter('light'))), 'pieces', len(list(root.iter('pieceOfFurniture'))))
