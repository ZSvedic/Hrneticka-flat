#!/usr/bin/env python3
# One-time file, converts a model change (last rendered vs new .sh3d) into deleted stale raw renders, last modified by Fable 5.2 on 2026-12-04 16:35
"""Incremental renders: finds which views a model change makes stale and DELETES their raw renders (fixed names, no version
tags: render/blender/out/<group>/<view>.npy), so s15_blender.py (which skips existing files) renders only the missing ones.
Staleness is per view AND per light group: a changed light makes only its own group stale (ambient or ceiling; lights
never touch the day group); a changed piece, door, window or room makes all groups stale,
except a piece of 20 cm or less (lamp body, bracket) in a room where lights changed too: it adds no group of its own (the
other groups may show it at its old place until the next --full run). A view is stale when an item (piece, light, door or window) changed, appeared or vanished in a room the view sees (groups.json
'views' -> 'rooms'; 'rooms' holds the room boxes), when its camera line changed, or when it is new. The top view (lux map) is
stale after any change. A changed room (floor, ceiling) counts for that room. Walls, the compass, changed day/top settings -> everything is stale.
Changed lamp data of a role, or a lamp set moved to another group -> the groups and rooms that hold those lamps. New lamp roles and new lamp sets
do not make anything stale (no earlier render used them).
Limit: light that leaks through an open door into a room no stale view lists is not updated; use --full before a final version.
Usage: rerender.py <last-rendered.sh3d> <new.sh3d> <new set number, e.g. 29> <render out dir> [--full] [--keep-day] [--dry]
env VIEWS=a,b: only these views are made stale (all their groups); every other raw render stays, stale or not (the next set then needs --full).
Writes <out>/state.json (set number, cameras, lamp-data hash), which the next run compares against; mix.py reads the set number."""
import sys, os, json, zipfile, hashlib, xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.abspath(__file__)); B7 = os.path.dirname(HERE)   # B7 = 07-blender (groups.json, cams.txt)
a = [x for x in sys.argv[1:] if not x.startswith('--')]; FULL = '--full' in sys.argv; DRY = '--dry' in sys.argv; KEEPDAY = '--keep-day' in sys.argv   # lights-only change: day renders stay valid
PREV, NEW, NT, OUT = a; NT = int(NT.lstrip('v'))
ONLY = [v for v in os.environ.get('VIEWS', '').split(',') if v]
cfg = json.load(open(os.path.join(B7, 'groups.json'))); GID = [g['id'] for g in cfg['groups']]
cams = {l.split()[0]: ' '.join(l.split()[1:]) for l in open(os.path.join(B7, 'cams.txt')) if l.strip() and not l.startswith('#')}
set2g = {m: g['id'] for g in cfg['groups'] for m in g.get('members', [])}
other = hashlib.sha1(json.dumps([GID, cfg.get('day'), cfg['top'], cfg.get('mirrors')], sort_keys=True).encode()).hexdigest()
state = {'cams': {v: cams[v] for v in cfg['views']}, 'lamps': cfg['lamps'], 'set2g': set2g, 'other': other}
state['version'] = NT
ps = os.path.join(OUT, 'state.json'); prev = json.load(open(ps)) if os.path.exists(ps) else None
def home(p): return ET.fromstring(zipfile.ZipFile(p).read('Home.xml'))
LEAF = ('pieceOfFurniture', 'light', 'doorOrWindow')
def items(r):
    out, other = {}, []
    for e in r.iter():
        if e.tag in LEAF: out[e.get('id')] = e
        elif e.tag == 'room': out[e.get('id')] = e
        elif e.tag in ('wall', 'compass', 'level'): other.append(ET.tostring(e))
    return out, other
def sig(e):
    at = {k: v for k, v in e.attrib.items() if k not in ('description',) and not (k == 'name' and e.tag != 'light')}
    return json.dumps(at, sort_keys=True) + ''.join(ET.tostring(c, 'unicode') for c in e)
M = 8                                                                    # room boxes grown by 8 cm: a door in a wall counts for both rooms, a lamp on a
                                                                         # wall face only for its own room (walls are 10 cm or more)
def rooms_of(e):
    if e.tag == 'room':
        P = [(float(p.get('x')), float(p.get('y'))) for p in e.iter('point')]
        xs, ys = [p[0] for p in P], [p[1] for p in P]; x, y = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2; h = min(max(xs) - min(xs), max(ys) - min(ys)) / 2 - 25
    else:
        x, y, w, d = (float(e.get(k, 0)) for k in ('x', 'y', 'width', 'depth')); h = max(w, d) / 2
    hit = []
    for n, (x0, y0, x1, y1) in cfg['rooms'].items():
        if x + h > x0 - M and x - h < x1 + M and y + h > y0 - M and y - h < y1 + M: hit.append(n)
    inside = any(x0 <= x <= x1 and y0 <= y <= y1 for x0, y0, x1, y1 in cfg['rooms'].values())
    return hit + ([] if inside else ['outside'])
why = []
if FULL: why.append('--full')
if not os.path.exists(PREV): why.append('no ' + os.path.basename(PREV)); PREV = NEW
if prev is None: why.append('no state.json')
elif not isinstance(prev.get('lamps'), dict): why.append('state.json has the old format')
elif prev['other'] != other: why.append('groups, day or top-view settings changed')
A, oa = items(home(PREV)); B, ob = items(home(NEW))
if oa != ob: why.append('walls, rooms or compass changed')
SMALL = 20                                                               # a piece no bigger than this (lamp body, bracket, hook) that moves together with
                                                                         # its lights adds no group of its own: the other groups may show it at its old
                                                                         # place until a --full run; alone, it makes all groups stale
ALL = set(GID); DAY = {g['id'] for g in cfg['groups'] if g.get('day')}
sys.path.insert(0, HERE); from make_lights import classify
pset2g = prev['set2g'] if not why else set2g
def light_groups(e, s2g):
    """The group a light renders in (a light never touches the day group); None for an unclassified light."""
    c = classify(e.get('name') or ''); return {s2g[c[0]]} if c and c[0] in s2g else set()
def role_of(e):
    c = classify(e.get('name') or ''); return None if c is None else ('bath' if c[1] == 'ceiling' and 'IP44' in e.get('name', '') else c[1])
changed = {}                                                             # room -> groups to re-render there
def mark(e, gs):
    for r in rooms_of(e): changed.setdefault(r, set()).update(gs)
if not why:
    ch = {r for r in prev['lamps'] if prev['lamps'][r] != cfg['lamps'].get(r)}
    mv = {m for m in prev['set2g'] if prev['set2g'][m] != set2g.get(m)}
    if ch: print('lamp data changed:', ', '.join(sorted(ch)), '-> the groups and rooms of those lamps')
    if mv: print('lamp sets moved to another group:', ', '.join(sorted(mv)), '-> the old and new group, in the rooms of those lamps')
    for src, s2g in ((A, pset2g), (B, set2g)):
        for e in src.values():
            if e.tag != 'light': continue
            c = classify(e.get('name') or '')
            if c and (c[0] in mv or role_of(e) in ch): mark(e, {x for x in (pset2g.get(c[0]), set2g.get(c[0])) if x})
small = []
for i in set(A) | set(B):
    if i not in A or i not in B or sig(A[i]) != sig(B[i]):
        for e, s2g in ((A.get(i), pset2g), (B.get(i), set2g)):
            if e is None: continue
            if e.tag == 'light': gs = light_groups(e, s2g)                # a light: its own group
            elif e.tag == 'pieceOfFurniture' and max(float(e.get(k) or 0) for k in ('width', 'depth', 'height')) <= SMALL: small.append(e); continue
            else: gs = ALL                                               # a piece, door or room: all groups
            mark(e, gs)
for e in small:                                                          # a small piece only counts where no light changed with it
    for r in rooms_of(e):
        if not changed.get(r): changed[r] = set(ALL)
stale = {}                                                               # view -> groups to render
for v, vc in cfg['views'].items():
    gs = set(ALL) if (why or prev is None or prev['cams'].get(v) != cams[v]) else set().union(*[changed.get(r, set()) for r in vc['rooms']])
    if gs: stale[v] = gs
tg = set(ALL) if why else set().union(*changed.values()) if changed else set()
if tg: stale[cfg['top']] = tg
if KEEPDAY:
    for v in stale: stale[v] -= DAY
if ONLY:                                                                 # VIEWS=…: only the named views, all their groups
    stale = {v: set(ALL) for v in list(cfg['views']) + [cfg['top']] if v in ONLY or (v.startswith('TOP') and 'TOP' in ONLY)}
print('changed rooms:', ', '.join('%s (%s)' % (r, '+'.join(g for g in GID if g in changed[r])) for r in sorted(changed)) or '-', '| full render because:', '; '.join(why) or '-')
print('stale views (%d of %d):' % (len([v for v in stale if v != cfg['top']]), len(cfg['views'])), ', '.join('%s [%s]' % (v, '+'.join(g for g in GID if g in stale[v])) for v in sorted(stale)) or '-')
deleted = 0
for v, gs in stale.items():
    sv = v.replace(':', '_').replace(',', '_')
    for g in gs:
        for suf in ('', '_lux'):
            f = os.path.join(OUT, g, '%s%s.npy' % (sv, suf))
            if os.path.exists(f):
                if not DRY: os.remove(f)
                deleted += 1
n = sum(len(g) for g in stale.values())
print('deleted %d stale raw renders; about %d to render' % (deleted, n) + (' (dry run)' if DRY else ''))
if not DRY: json.dump(state, open(os.path.join(OUT, 'state.json'), 'w'), indent=1)
