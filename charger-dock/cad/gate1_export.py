"""Exports each concept as coloured parts for rendering.  Usage: gate1_export.py OUTDIR [KEY:ANGLE:MIRROR ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import concepts as C
out = sys.argv[1]
jobs = sys.argv[2:] or ["A:0:0", "B:0:0", "C:0:0"]
for j in jobs:
    key, ang, mir = j.split(":")
    c = C.assemble(key, float(ang), mir == "1")
    name = f"{key}_{ang}_{mir}"
    C.export_scene(c, os.path.join(out, name))
    print("exported", name, len(c["all"]), "parts")
