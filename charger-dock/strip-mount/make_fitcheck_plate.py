"""Lays both fit-check pieces flat on one print plate and writes a single 3MF for Bambu Studio."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build123d import *
import settings as s, build as B

part = B.build()
cup = part & B.box(-50, 50, -10, 22, -1, 80)
ears = part & B.box(-50, 50, s.EAR_Y0 - 8, 200, -1, 80)

def to_plate(shape, y_offset):
    bb = shape.bounding_box()
    return Pos(-(bb.min.X + bb.max.X) / 2, y_offset - bb.min.Y, -bb.min.Z) * shape

cup_p = to_plate(cup, -40)        # back plate is already on Z = 0, i.e. flat on the bed
ears_p = to_plate(ears, 5)
for name, p in (("cup", cup_p), ("ears", ears_p)):
    bb = p.bounding_box()
    print(f"{name}: X {bb.min.X:.1f}..{bb.max.X:.1f}  Y {bb.min.Y:.1f}..{bb.max.Y:.1f}  Z {bb.min.Z:.1f}..{bb.max.Z:.1f}  valid={p.is_valid}")
gap = ears_p.bounding_box().min.Y - cup_p.bounding_box().max.Y
print(f"gap between pieces: {gap:.1f} mm")

out = os.path.join(os.path.dirname(__file__), "out", "fitcheck_plate.3mf")
m = Mesher()
m.add_shape(cup_p, part_number="fitcheck_cup")
m.add_shape(ears_p, part_number="fitcheck_ears")
m.write(out)
print("wrote", out, os.path.getsize(out), "bytes")
