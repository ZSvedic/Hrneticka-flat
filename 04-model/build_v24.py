#!/usr/bin/env python3
"""Hrneticka v23 -> v24 Home.xml (Zel, 2026-11-29): the desk lights go back to an earlier version.
 a  Sara: one light over the desk centre (A16, v18-v23) -> two wall lights either side of the desk, as in v15-v17:
    A16 45 north of the desk centre (219 from the south wall), A17 45 south (129 from the south wall); east wall,
    centre 175, plain LEDARE GU10 36 deg down (AmbA down), no longer the 60 deg wide beam. The pinboard stays.
 b  Room 5: one light over the desk centre (A13 at y 1265, centre 200, 60 deg) -> only the north one of the old pair
    (v15-v21): A13 62 north of the desk centre (145 from the south wall), centre 175, LEDARE 36 deg. A14 (south) stays out.
Usage: build_v24.py <v23 Home.xml> <out Home.xml>"""
import sys, copy, uuid, xml.etree.ElementTree as ET
SRC, DST = sys.argv[1], sys.argv[2]
tree = ET.parse(SRC); root = tree.getroot()
PARENT = {c: p for p in root.iter() for c in p}
def F(v): return f'{v:.2f}'.rstrip('0').rstrip('.')
def one(prefix, tag=None):
    es = [e for e in root.iter() if (tag is None or e.tag == tag) and (e.get('name') or '').startswith(prefix)]
    assert len(es) == 1, (prefix, len(es)); return es[0]
def newid(e):
    for x in e.iter():
        if x.get('id'): x.set('id', x.get('id').split('-')[0] + '-' + str(uuid.uuid4()))
log = []

# ---- a  Sara: A16 over the desk centre -> A16 + A17 either side ------------------------------------------------------------
SOUTH = 1348.0                                                           # Sara south wall, inner face
DESK = 1173.74                                                           # Sara desk centre (y)
parts = [one('A16 wall light up/down', 'pieceOfFurniture'), one('A16 wall light bracket', 'pieceOfFurniture'),
         one('AmbA up: A16', 'light'), one('AmbW down: A16', 'light')]
def sara(e, no, y, side):
    where = f'Sara east wall, 45 {side} of the desk centre, {SOUTH - y:.0f} from the south wall'
    n = e.get('name')
    if n.startswith('A16 wall light up/down'): n = f'A{no} wall light up/down – {where} (centre 175 above floor) (v24: as in v17)'
    elif n.startswith('A16 wall light bracket'): n = f'A{no} wall light bracket – {where} (v24)'
    elif n.startswith('AmbA up'): n = f'AmbA up: A{no} {where} (v24)'
    else: n = f'AmbA down: A{no} {where} (v24: LEDARE 36 deg, as in v17)'  # AmbW (60 deg) -> AmbA (36 deg)
    e.set('name', n); e.set('y', F(y))
for e in parts:                                                          # copies for A17 first, then move A16
    c = copy.deepcopy(e); newid(c); p = PARENT[e]; p.insert(list(p).index(e) + 1, c); sara(c, 17, DESK + 45, 'south')
for e in parts: sara(e, 16, DESK - 45, 'north')
pin = one('Pinboard 100×60', 'pieceOfFurniture')
pin.set('name', 'Pinboard 100×60 – Sara east wall, centred over the desk, 91-151, between wall lights A16 and A17 (v24)')
log.append(f'A16: y {DESK - 45:.2f}, A17: y {DESK + 45:.2f} (Sara east wall, 175, LEDARE 36)')

# ---- b  Room 5: A13 over the desk centre (200, 60 deg) -> 62 north of the desk centre (175, 36 deg) ------------------------
Y13, DOWN = 1203.0, 25
WHERE = 'room 5 east wall, 62 north of the desk centre, 145 from the south wall'
for e in [e for e in root.iter() if (e.get('name') or '').startswith(('A13 ', 'AmbA up: A13', 'AmbW down: A13'))]:
    n = e.get('name'); e.set('y', F(Y13)); e.set('elevation', F(float(e.get('elevation')) - DOWN))
    if n.startswith('A13 wall light up/down'): e.set('name', f'A13 wall light up/down – {WHERE} (centre 175 above floor) (v24: as in v21)')
    elif n.startswith('A13 wall light bracket'): e.set('name', f'A13 wall light bracket – {WHERE} (v24)')
    elif n.startswith('AmbA up'): e.set('name', f'AmbA up: A13 {WHERE} (v24)')
    else: e.set('name', f'AmbA down: A13 {WHERE} (v24: LEDARE 36 deg, as in v21)')
log.append(f'A13: y {Y13}, centre 175, LEDARE 36 (room 5 east wall)')

root.set('name', 'Hrneticka-v24.sh3d')
tree.write(DST, encoding='UTF-8', xml_declaration=True)
print('\n'.join(log)); print('lights', len(list(root.iter('light'))), 'pieces', len(list(root.iter('pieceOfFurniture'))))
