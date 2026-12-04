#!/usr/bin/env python3
# One-time file, converts an edited Home.xml into a .sh3d (models and textures taken from an existing .sh3d), last modified by Opus 5.5 on 2026-11-30 22:10
"""Packs a new Home.xml into a .sh3d, taking all models and textures from an existing .sh3d.
Drops the binary `Home` and `ContentDigests` entries so SH3D reads Home.xml.
Extra files (new models) can be added as <entry name>=<path>.
<out.sh3d> may be the same file as <existing.sh3d>: it is written to a temp file first.
Usage: make_sh3d.py <existing.sh3d> <new Home.xml> <out.sh3d> [entry=path ...]"""
import zipfile, sys, os
src, xml, dst = sys.argv[1:4]
tmp = dst + '.tmp'
with zipfile.ZipFile(src) as zi, zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zo:
    zo.writestr('Home.xml', open(xml, 'rb').read())
    for i in zi.infolist():
        if i.filename in ('Home', 'Home.xml', 'ContentDigests'): continue
        zo.writestr(i, zi.read(i.filename))
    for a in sys.argv[4:]:
        n, p = a.split('=', 1); zo.writestr(n, open(p, 'rb').read())
os.replace(tmp, dst)
