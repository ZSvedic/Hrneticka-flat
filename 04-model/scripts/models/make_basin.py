#!/usr/bin/env python3
"""Oval vessel basin for v25 (Claude): two OBJ files, the outer shell with rim and base (black) and the inner bowl (white).
Plan shape: superellipse |x/a|^n + |z/b|^n = 1, n 2.6 (rounded oval like Zel's picture); sides curve in to a smaller flat base.
Units: cm, Y up (SH3D scales each model to the piece's width x height x depth anyway).
Usage: make_basin.py <out dir>  ->  basin_out.obj (50 x 14 x 35 at size 1), basin_in.obj (48 x 12 x 33)"""
import sys, math
N, A, B, H, WALL, BASE = 2.6, 25.0, 17.5, 14.0, 1.0, 2.0
SEG, RINGS = 72, 10

def plan(t, a, b):
    c, s = math.cos(t), math.sin(t)
    return a * math.copysign(abs(c) ** (2 / N), c), b * math.copysign(abs(s) ** (2 / N), s)

def ring(scale_a, scale_b, y):
    return [(*plan(2 * math.pi * i / SEG, scale_a, scale_b), y) for i in range(SEG)]

def prof(u):                      # 0 = base, 1 = rim; plan scale of the side at height u
    return 0.74 + 0.26 * math.sqrt(1 - (1 - u) ** 2)

def write(path, rings, cap_bottom, flip):
    vs, fs = [], []
    for r in rings: vs += r
    for k in range(len(rings) - 1):
        for i in range(SEG):
            a, b = k * SEG + i, k * SEG + (i + 1) % SEG
            c, d = b + SEG, a + SEG
            fs.append((a, b, c, d) if not flip else (d, c, b, a))
    if cap_bottom is not None:     # base disc: centre vertex
        r0 = rings[cap_bottom]; y = r0[0][2]; vs.append((0.0, 0.0, y)); ci = len(vs) - 1; o = cap_bottom * SEG
        for i in range(SEG):
            f = (ci, o + (i + 1) % SEG, o + i)
            fs.append(f if not flip else f[::-1])
    with open(path, 'w') as f:
        f.write('# Hrneticka v25 vessel basin (make_basin.py)\ng basin\n')
        for x, z, y in vs: f.write(f'v {x:.3f} {y:.3f} {z:.3f}\n')
        for q in fs: f.write('f ' + ' '.join(str(i + 1) for i in q) + '\n')

out = sys.argv[1]
# outer shell: base (u=0) up to the rim, then the rim top across to the inner edge
outer = [ring(A * prof(k / RINGS), B * prof(k / RINGS), H * k / RINGS) for k in range(RINGS + 1)]
outer.append(ring(A - WALL, B - WALL, H))
write(f'{out}/basin_out.obj', outer, 0, True)
# inner bowl: from the inner base up to the rim, faces pointing into the bowl
inner = [ring((A - WALL) * prof(k / RINGS), (B - WALL) * prof(k / RINGS), BASE + (H - BASE) * k / RINGS) for k in range(RINGS + 1)]
write(f'{out}/basin_in.obj', inner, 0, False)
print('basin_out.obj, basin_in.obj written')
