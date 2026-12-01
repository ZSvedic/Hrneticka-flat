#!/usr/bin/env python3
# Converts Home.xml to lights.json for Blender (light set and role from the item code), last modified by Opus 5.5 on 2026-12-01 19:25
"""Home.xml -> lights.json for Blender: position, direction, light group ("set") and lamp role of every light source.
Lamp data (lumens, beam, colour) is NOT here: it is in groups.json.  Usage: make_lights.py Home.xml lights.json
Light names are "<code>: <part>" (codes: AGENTS.md). The code decides set and role (RULES); the part says "up" (shines up,
else down), "bar x|y|z" (a strip), "IP44", lamp data {lm= beam= k= r=}, and "-> x,y,z" (aimed at that model point).
Bars and strips: each SH3D source stands for 20 cm of LED strip and becomes 4 sources 5 cm apart along the named axis."""
import sys, json, math, re, xml.etree.ElementTree as ET
RULES = [  # code pattern (regex, full match) -> set, role. First match wins: special lamps first, then by type.
    (r'(guest-wall-light-1|kid-wall-light-1)', 'wall', 'shield'),                                  # shielded up/down reading lights
    (r'laundry-wall-light-\d+', 'laundrywall', 'gu10'),                                             # laundry wall light on its own switch
    (r'terrace-wall-light-\d+', 'other', 'terrace'), (r'.*-wall-light-\d+', 'wall', 'gu10'),
    (r'living-picture-light-1', 'artD', 'piclight'), (r'living-picture-light-2', 'artE', 'piclight'),
    (r'living-picture-light-3', 'artS', 'piclight'), (r'hall-picture-light-1', 'artH', 'piclight'),
    (r'living-shelf-light-\d+', 'tv', 'puck'), (r'living-led-strip-1', 'tvshelf', 'shelfup'), (r'living-led-strip-2', 'kitchen', 'bar'),
    (r'hall-led-strip-1', 'hallbench', 'hbar'), (r'corridor-led-strip-1', 'niche', 'profile'), (r'(bedroom|kid)-led-strip-\d+', 'wardtop', 'topup'),
    (r'.*-pendant-\d+', 'pendant', 'pbar'), (r'.*-floor-lamp-\d+', 'low', 'lowbar'), (r'living-table-lamp-1', 'low', 'tablelamp'),
    (r'.*-table-lamp-\d+', 'other', 'desk'), (r'.*-mirror-light-\d+', 'mirrorbar', 'mirrorbar'),
    (r'laundry-spot-\d+', 'ceiling', 'gu10'), (r'hall-spot-\d+', 'hallspots', 'spot'), (r'corridor-spot-\d+', 'corrspots', 'spot'),
    (r'.*-ceiling-light-\d+', 'ceiling', 'ceiling')]
OFFSET = [  # code pattern -> cm to move an "up" source up and the others down, out of the fixture body (the SH3D source sits inside it)
    (r'(guest-wall-light-1|kid-wall-light-1)', 6, -7),                  # shielded reading lights
    (r'bedroom-wall-light-[23]', 4.5, -5)]                              # Philips Wyatt heads (5.5 x 5.5 x 9.5): past the head end plus the GU10 radius
def classify(name):
    """(set, role) of a light name "<code>: <part>", or None."""
    code = name.split(':')[0].strip()
    return next(((s, r) for p, s, r in RULES if re.fullmatch(p, code)), None)
out = []
for l in (ET.parse(sys.argv[1]).getroot().iter('light') if __name__ == '__main__' else []):
    a = l.attrib; name = a.get('name', '')
    hit = classify(name)
    if hit is None: print('unclassified light:', name); continue
    st, role = hit
    part = name.split(':', 1)[1] if ':' in name else ''
    if role == 'ceiling' and 'IP44' in part: role = 'bath'
    lampdata = None
    if role == 'custom' or re.search(r'\{[^}]*lm=', name):              # lamp data in the name overrides the role (XA:/XC:, mirror bars)
        kv = dict(re.findall(r'(\w+)=([\d.]+)', re.search(r'\{([^}]*)\}', name).group(1)))
        lampdata = dict(lumens=float(kv['lm']), kelvin=float(kv.get('k', 2700)), beam=float(kv['beam']) if 'beam' in kv else None, radius=float(kv.get('r', 2)), source='lamp data in the light name')
    x, y, el = float(a['x']), float(a['y']), float(a.get('elevation', 0))
    w, d, h, ang = float(a['width']), float(a['depth']), float(a['height']), float(a.get('angle', 0))
    aim = re.search(r'-> *([-\d.]+),([-\d.]+),([-\d.]+)$', name)
    words = re.sub(r'\{[^}]*\}|->.*$', '', part).split()
    for s in l.findall('lightSource'):
        dx, dy = (float(s.get('x')) - 0.5) * w, (float(s.get('y')) - 0.5) * d
        px, py, pz = x + dx * math.cos(ang) - dy * math.sin(ang), y + dx * math.sin(ang) + dy * math.cos(ang), el + float(s.get('z')) * h
        up = 'up' in words
        off = next(((u, dn) for p, u, dn in OFFSET if re.fullmatch(p, name.split(':')[0].strip())), None)
        if off: pz += off[0] if up else off[1]                             # move out of the fixture body
        if aim:
            t = [float(v) for v in aim.groups()]; v = [t[0] - px, t[1] - py, t[2] - pz]; n = math.sqrt(sum(c * c for c in v)); dr = [c / n for c in v]
        else: dr = [0, 0, 1 if up else -1]
        pts = [(px, py, pz)]
        if 'bar' in words and words.index('bar') + 1 < len(words) and words[words.index('bar') + 1] in ('x', 'y', 'z'):
            ax = 'xyz'.index(words[words.index('bar') + 1]); pts = []
            for o in (-7.5, -2.5, 2.5, 7.5):
                p = [px, py, pz]; p[ax] += o; pts.append(tuple(p))
        for p in pts:
            d = dict(name=name, set=st, role=role, x=round(p[0], 1), y=round(p[1], 1), z=round(p[2], 1), dir=[round(c, 4) for c in dr])
            if lampdata: d['lamp'] = lampdata
            out.append(d)
if __name__ == '__main__':
    json.dump(out, open(sys.argv[2], 'w'), indent=0, ensure_ascii=False)
    from collections import Counter; print(len(out), 'lights', dict(Counter((o['set'], o['role']) for o in out)))
