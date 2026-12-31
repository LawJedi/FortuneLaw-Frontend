"""Exports the Gate 2 model for rendering.  Usage: gate2_export.py OUTDIR [NAME:ANGLE:DEVICES ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import dock as D, settings as s
out = sys.argv[1]
for j in (sys.argv[2:] or ["g2_0:0:1"]):
    name, ang, dev = j.split(":")
    a = D.assemble(float(ang), dev == "1")
    D.export_scene(a, os.path.join(out, name + ("_1" if s.MIRROR else "_0")), s.MIRROR, float(ang))
    print("exported", name)
